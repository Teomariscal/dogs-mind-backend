import os
import secrets
import string
import hashlib
import httpx
from datetime import datetime, timedelta
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import jwt
from pydantic import BaseModel, EmailStr

from app.database import get_db
from app.core.invite_code import normalizar as normalizar_codigo
from app.core.smoke import es_smoke, purgar_antiguas as purgar_smoke_antiguas
from app.models.user import User
from app.models.delegation import Delegation
from app.models.invite import Invite
from app.models.usage_log import UsageLog

router = APIRouter(prefix="/auth", tags=["auth"])

# ── Config ────────────────────────────────────────────────────────────────────
# JWT_SECRET es OBLIGATORIO en producción. Antes había fallback hardcoded
# "dev-secret-change-in-production" que permitía forjar JWTs si la env var se
# perdía en Railway. Audit 2026-05-17: ahora si la var no está o es el default
# conocido, abortamos el arranque (App Store + security).
_JWT_INSECURE_DEFAULT = "dev-secret-change-in-production"
JWT_SECRET    = os.environ.get("JWT_SECRET", "").strip()
if not JWT_SECRET or JWT_SECRET == _JWT_INSECURE_DEFAULT:
    raise RuntimeError(
        "[FATAL] JWT_SECRET no configurada (o es el default inseguro). "
        "Define una env var JWT_SECRET con un valor aleatorio fuerte antes de arrancar. "
        "Genera uno con: python -c 'import secrets; print(secrets.token_urlsafe(48))'"
    )
JWT_ALGORITHM = "HS256"
# Founder 2026-07-31: la sesión pasa de 30 días a un AÑO. Con 30 días, a todo
# usuario que no volviera a entrar en un mes se le caducaba la sesión en
# silencio: la app seguía mostrándole su cuenta (solo mira si hay token
# guardado) y el fallo aparecía al tocar el servidor — típicamente en mitad de
# un análisis. Caso real jpcarmid@gmail.com y 569 usuarios en la misma
# situación. Ver también la recuperación por enlace más abajo.
JWT_EXPIRE_DAYS = 365

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ── Schemas ───────────────────────────────────────────────────────────────────
AMBASSADOR_CODE    = os.environ.get("AMBASSADOR_CODE", "").strip()
AMBASSADOR_TOKENS  = 8
DEFAULT_TOKENS     = 5   # NO subir esto para pagar la consulta guiada: el extra se GANA
                         # haciendo la visita guiada, no se regala por registrarse
                         # (founder 2026-08-17). Ver bono guiado en build 28.

# ── Bono de la visita guiada (founder 2026-08-17) ────────────────────────────
# Tokens EXTRA por arrancar la visita guiada de primera consulta. No es una
# devolución: son tokens que el usuario no tenía, y solo los recibe si arranca
# la visita. Se dan al empezarla, así que da igual si luego guarda el caso o
# lo abandona a medias.
#
# 3,2 = el camino guiado más caro (análisis 3,00 + plan 0,20). Quien elija
# cachorros o entrenamiento (1,50) se queda con algo de sobra: preferimos un
# número único a tres que nadie recuerde.
#
# Una sola vez por usuario. El "ya cobrado" NO se guarda con una columna nueva
# en users porque este proyecto no tiene migraciones (el esquema se crea con
# create_all y una columna añadida no llegaría a la tabla de producción). Se
# apunta en usage_log, que ya existe, es de solo inserción y además deja el
# rastro contable de cada bono entregado.
GUIDED_BONUS_TOKENS   = 3.2
GUIDED_BONUS_ENDPOINT = "/auth/guided-bonus"

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str
    phone: Optional[str] = None        # PII — opcional, GDPR/CCPA scope
    invite_code: str = ""              # optional ambassador code

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class AuthResponse(BaseModel):
    token: str
    user_id: str
    email: str
    tokens: float
    role: str = "user"
    account_type: str = "particular"
    # Si el registro vino con código de delegación, devolvemos el nombre para
    # que el frontend pueda pintar un toast personalizado ("Bienvenido por
    # cortesía de Bocalán México"). NULL si no hay atribución.
    delegation_name: Optional[str] = None


class ValidateInviteRequest(BaseModel):
    invite_code: str


class ValidateInviteResponse(BaseModel):
    """
    Respuesta de pre-validación de invite_code (sin crear cuenta).
    Si `valid` es False, los demás campos son None y el cliente debe mostrar
    un mensaje neutro (no enumeramos qué tipo de código sería).
    """
    valid: bool
    type: Optional[str] = None       # 'delegation' | 'ambassador' | None
    label: Optional[str] = None      # nombre legible ("Bocalán Chile", "Embajador")
    # 19-sep-2026: era `int` y reventaba con un 500. Los tokens del sistema son
    # FRACCIONARIOS (1 tk = 100 creditos), asi que el plan Medio da 2160 cr =
    # 21,6 tk, y 5 + 21,6 = 26,6 — que Pydantic rechaza contra un `int`. El
    # formulario de registro se quedaba mudo al teclear PROINV-A04748: el 5xx
    # cae en la rama que no pinta nada. Tipo correcto: float, como la columna.
    tokens: Optional[float] = None   # total welcome tokens si valid


# ── Helpers ───────────────────────────────────────────────────────────────────
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def create_token(user_id: str) -> str:
    expire = datetime.utcnow() + timedelta(days=JWT_EXPIRE_DAYS)
    return jwt.encode({"sub": user_id, "exp": expire}, JWT_SECRET, algorithm=JWT_ALGORITHM)

def decode_token(token: str) -> str:
    """Returns user_id or raises HTTPException."""
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
        return payload["sub"]
    except Exception:
        raise HTTPException(status_code=401, detail="Token inválido o expirado")


# ── Dependency ────────────────────────────────────────────────────────────────
from fastapi import Header
from typing import Optional

async def get_current_user(
    authorization: Optional[str] = Header(None),
    db: Session = Depends(get_db)
) -> User:
    if not authorization or not authorization.startswith("Bearer "):
        # 15-sep-2026: esto ponia "Token requerido" y se le ensenaba TAL CUAL al
        # usuario en la caja de canjear codigo de la pantalla de Planes. Ese
        # "token" era el de sesion, jerga nuestra — pero en este producto
        # "token" es la MONEDA, asi que la gente lo leia como "te faltan
        # creditos". Florencia Dzisko, del grupo IAA, escribio literalmente:
        # "dice token requerido, ya estaria activado?". No podia entrar, y el
        # mensaje la mandaba a mirar su saldo en vez de a iniciar sesion.
        raise HTTPException(status_code=401, detail="Inicia sesión para continuar.")
    token = authorization.split(" ", 1)[1]
    user_id = decode_token(token)
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")
    if user.deleted_at is not None:
        raise HTTPException(status_code=401, detail="Cuenta eliminada")
    # Sello de "ha estado aquí". Este es el único sitio por el que pasa toda
    # petición autenticada, así que es el único que distingue de verdad "entró"
    # de "consultó": usage_log solo registra llamadas facturables y deja fuera a
    # quien abre la app a mirar su plan o a releer un caso. Escribe como mucho
    # una vez cada cuarto de hora y nunca lanza — ver app/core/push.py.
    from app.core.push import marcar_visto
    marcar_visto(db, user)
    return user


# ── Endpoints ─────────────────────────────────────────────────────────────────
from collections import defaultdict as _defaultdict_inv
from datetime import datetime as _dt_inv, timedelta as _td_inv
from fastapi import Request as _Request_inv

# ── ENUMERACION DE CORREOS (cerrado el 16-dic-2026) ───────────────────────
# Founder: "que nadie pueda saber cuantos usuarios tenemos ni sus mails".
# /register respondia "Email ya registrado", asi que cualquiera podia ir
# probando direcciones y averiguar cuales son clientes nuestros, una a una y
# sin freno. El mensaje se queda —quitarlo deja al usuario legitimo sin saber
# por que no puede registrarse—, pero cada acierto cuenta como intento y a los
# 5 en media hora esa IP deja de recibir respuesta util. Un alta de verdad son
# uno o dos intentos; un barrido son miles.
_REG_CHOQUES: dict = _defaultdict_inv(list)
REG_MAX_CHOQUES = 5
REG_VENTANA_MIN = 30


def _reg_bloqueado(ip: str) -> int:
    now = _dt_inv.utcnow()
    corte = now - _td_inv(minutes=REG_VENTANA_MIN)
    hits = [t for t in _REG_CHOQUES.get(ip, []) if t > corte]
    _REG_CHOQUES[ip] = hits
    if len(hits) >= REG_MAX_CHOQUES:
        return max(int((hits[0] + _td_inv(minutes=REG_VENTANA_MIN) - now).total_seconds()), 60)
    return 0


@router.post("/register", response_model=AuthResponse)
def register(req: RegisterRequest, request: _Request_inv, db: Session = Depends(get_db)):
    # Normalizar email para evitar bugs case-sensitive (autocomplete navegador
    # puede mandar emails con mayúsculas que rompen logins posteriores).
    from sqlalchemy import func
    email_norm = str(req.email).strip().lower()
    _ip_reg = _invite_client_ip(request)
    _espera_reg = _reg_bloqueado(_ip_reg)
    if _espera_reg:
        raise HTTPException(
            status_code=429,
            detail="Demasiados intentos. Prueba otra vez en unos minutos.",
            headers={"Retry-After": str(_espera_reg)},
        )
    if db.query(User).filter(func.lower(User.email) == email_norm).first():
        _REG_CHOQUES[_ip_reg].append(_dt_inv.utcnow())
        raise HTTPException(status_code=400, detail="Email ya registrado")
    if len(req.password) < 6:
        raise HTTPException(status_code=400, detail="La contraseña debe tener al menos 6 caracteres")

    # ── Resolución de invite_code ────────────────────────────────────────────
    # Orden de prioridad (más específico primero):
    #   1. ¿Coincide con una Delegation activa? → role=user, tokens=5+bonus, atribuido
    #   2. ¿Coincide con AMBASSADOR_CODE env? → role=ambassador, tokens=AMBASSADOR_TOKENS
    #   3. Sin match → role=user, tokens=DEFAULT_TOKENS
    #
    # case-sensitive a propósito para evitar colisiones accidentales.
    # La limpieza (espacios, punto final, comillas al pegar) vive en
    # app/core/invite_code: un punto de mas dejaba fuera a un usuario con el
    # codigo bueno (founder, 24-sep-2026).
    invite_clean = normalizar_codigo(req.invite_code)
    delegation_obj: Optional[Delegation] = None
    role = "user"
    tokens = DEFAULT_TOKENS
    account_type = "particular"

    if invite_clean:
        # Resolución 1: delegation
        delegation_obj = db.query(Delegation).filter(
            Delegation.code == invite_clean,
            Delegation.active == True,
        ).first()
        if delegation_obj:
            tokens = DEFAULT_TOKENS + int(delegation_obj.welcome_bonus_tokens or 0)
            # role queda 'user' — la delegación NO confiere role especial.
            # Pero si el código es de socios (grants_professional), se otorga
            # account_type='professional' GRATIS (sin pago de membresía Pro).
            if getattr(delegation_obj, "grants_professional", False):
                account_type = "professional"
        # Resolución 2: ambassador (solo si no fue delegation)
        elif AMBASSADOR_CODE and invite_clean == AMBASSADOR_CODE:
            role = "ambassador"
            tokens = AMBASSADOR_TOKENS

    # Sanitize phone: trim + None si vacío
    phone_clean = (req.phone or "").strip() or None

    user = User(
        email=email_norm,
        password_hash=hash_password(req.password),
        phone=phone_clean,
        tokens=tokens,
        role=role,
        account_type=account_type,
        delegation_id=(delegation_obj.id if delegation_obj else None),
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    # ── Códigos de INVITACIÓN, ya con la cuenta creada ───────────────────────
    # Viven en otra tabla (`invites`) y hasta el 13-sep-2026 el registro NO los
    # miraba: solo se canjeaban desde dentro de la app, con sesión abierta. Pero
    # el campo del formulario se llama "Código de invitación Profesional", así
    # que todo el mundo los mete AQUÍ. Una clienta de Odette se quedó fuera por
    # esto. Va después del commit porque el canje necesita una cuenta viva a la
    # que abonarle el plan, y falla en silencio a propósito: si el código está
    # gastado o caducado, la cuenta se crea igual y el usuario ya lo reintenta
    # desde dentro. Registrarse nunca se rompe por un código.
    if invite_clean and delegation_obj is None:
        try:
            from app.api.routes.invites import canjear_codigo
            if canjear_codigo(invite_clean, user, db) is not None:
                db.refresh(user)
        except Exception:
            db.rollback()
            db.refresh(user)

    # ── Autolimpieza de cuentas de smoke test ────────────────────────────────
    # El smoke test da de alta cuentas de verdad contra producción cada 6 h (4
    # por pasada) y se quedaban en la tabla: 1.646 filas de 2.088 el 10-oct-2026,
    # el 79 % del panel de usuarios. Cada alta de smoke se lleva por delante las
    # de pasadas anteriores, así que la tabla nunca guarda más que la pasada en
    # curso. Solo se dispara desde el propio dominio de smoke: un registro de
    # usuario real no pasa por aquí. Ver app/core/smoke.py.
    if es_smoke(email_norm):
        purgar_smoke_antiguas(db)
        db.refresh(user)

    return AuthResponse(
        token=create_token(str(user.id)),
        user_id=str(user.id),
        email=user.email,
        tokens=float(user.tokens),
        role=user.role,
        account_type=user.account_type,
        delegation_name=(delegation_obj.name if delegation_obj else None),
    )


# ── Rate limit pre-validación de invite_code ─────────────────────────────────
# Sliding window in-memory por IP (mismo patrón que payments.pro-activate-cortesia
# pero con tope más alto porque la UI llama on-blur del input — usuarios pueden
# corregir varias veces). Se limpia al reiniciar Railway (aceptable para 1 worker).

_INVITE_VALIDATE_FAILS: dict = _defaultdict_inv(list)
INVITE_VALIDATE_MAX_FAILS_PER_HOUR = 30


def _invite_client_ip(request: _Request_inv) -> str:
    xff = request.headers.get("x-forwarded-for", "")
    if xff:
        return xff.split(",")[0].strip()
    return request.client.host if request.client else "unknown"


def _invite_is_blocked(ip: str) -> tuple[bool, int]:
    now = _dt_inv.utcnow()
    cutoff = now - _td_inv(hours=1)
    fails = [t for t in _INVITE_VALIDATE_FAILS.get(ip, []) if t > cutoff]
    _INVITE_VALIDATE_FAILS[ip] = fails
    if len(fails) >= INVITE_VALIDATE_MAX_FAILS_PER_HOUR:
        oldest = fails[0]
        retry = int((oldest + _td_inv(hours=1) - now).total_seconds())
        return True, max(retry, 60)
    return False, 0


@router.post("/validate-invite", response_model=ValidateInviteResponse)
def validate_invite(
    req: ValidateInviteRequest,
    request: _Request_inv,
    db: Session = Depends(get_db),
):
    """
    Pre-validación de invite_code SIN crear cuenta.

    Diseñado para feedback inline en el formulario de registro (on-blur del
    input). Espeja exactamente la lógica de resolución que aplica `/register`:
      1. Delegation activa → type='delegation', tokens=5+bonus
      2. AMBASSADOR_CODE  → type='ambassador', tokens=8
      3. Sin match        → valid=False (sin enumerar nada)

    El endpoint NO escribe en DB. Rate-limit por IP anti brute-force.
    """
    ip = _invite_client_ip(request)
    blocked, retry_after = _invite_is_blocked(ip)
    if blocked:
        raise HTTPException(
            status_code=429,
            detail="Demasiados intentos. Espera unos minutos.",
            headers={"Retry-After": str(retry_after)},
        )

    code = normalizar_codigo(req.invite_code)
    if not code:
        return ValidateInviteResponse(valid=False)

    # Delegation primero (más específico)
    delegation = db.query(Delegation).filter(
        Delegation.code == code,
        Delegation.active == True,
    ).first()
    if delegation:
        return ValidateInviteResponse(
            valid=True,
            type="delegation",
            label=delegation.name or delegation.code,
            tokens=DEFAULT_TOKENS + int(delegation.welcome_bonus_tokens or 0),
        )

    # Codigos de INVITACION (tabla `invites`): los de equipo, los de invitado y
    # los profesionales. Hasta el 13-sep-2026 este endpoint NO los miraba, asi
    # que el formulario de registro decia "no valido" a un codigo perfectamente
    # vivo. Paso de verdad: una clienta de Odette metio ODETTEINV-FH928Z en el
    # registro —donde el campo se llama "Codigo de invitacion Profesional"— y se
    # quedo fuera. Se normaliza a mayusculas igual que en el canje.
    inv = db.query(Invite).filter(Invite.code == code.upper()).first()
    if inv is not None and getattr(inv, "activo", True):
        caducado = bool(inv.expires_at and datetime.utcnow() > inv.expires_at)
        gastado = bool((inv.tipo or "") != "abierto" and inv.used_by_id)
        if not caducado and not gastado:
            # 15-sep-2026: esto devolvia tokens=None y el formulario de registro
            # pintaba literalmente "Código aplicado · ? créditos de bienvenida".
            # Un interrogante donde va la cifra da la sensacion de que algo ha
            # fallado, justo en el momento en que el usuario esta decidiendo si
            # se fia. El dato existe: son los creditos del plan del codigo, mas
            # los de bienvenida, que es exactamente lo que va a recibir.
            _tk = None
            try:
                from app.core import subscriptions as _subs
                _plan = _subs.plan_by_id(inv.plan_id)
                if _plan:
                    _tk = DEFAULT_TOKENS + (
                        float(_plan["credits"]) / _subs.CREDITS_PER_TOKEN)
            except Exception:
                _tk = None          # sin cifra antes que con una cifra falsa
            return ValidateInviteResponse(
                valid=True,
                type="invite",
                label=(inv.note or inv.code),
                tokens=_tk,
            )

    # Ambassador después
    if AMBASSADOR_CODE and code == AMBASSADOR_CODE:
        return ValidateInviteResponse(
            valid=True,
            type="ambassador",
            label="Embajador",
            tokens=AMBASSADOR_TOKENS,
        )

    # Fallo: registramos para rate-limit (no devolvemos 4xx — el cliente
    # necesita la respuesta 200 con valid=False para pintar el mensaje).
    _INVITE_VALIDATE_FAILS[ip].append(_dt_inv.utcnow())
    return ValidateInviteResponse(valid=False)


# ── FUERZA BRUTA EN LA ENTRADA (15-dic-2026) ────────────────────────────────
# El mensaje de error ya era uniforme, asi que no se podia averiguar si un email
# existe; lo que no habia era limite de intentos: se podian probar contraseñas
# de una en una sin freno. Mismo patron que el limitador de invitaciones de
# arriba, pero por IP **y** por email, para que ni una IP pueda recorrer muchas
# cuentas ni muchas IPs machacar una sola.
_LOGIN_FAILS: dict = _defaultdict_inv(list)
LOGIN_MAX_FAILS = 10               # por ventana
LOGIN_WINDOW_MIN = 15              # minutos


def _login_bloqueado(clave: str) -> int:
    """Segundos que faltan, o 0 si puede intentarlo."""
    now = _dt_inv.utcnow()
    corte = now - _td_inv(minutes=LOGIN_WINDOW_MIN)
    fallos = [t for t in _LOGIN_FAILS.get(clave, []) if t > corte]
    _LOGIN_FAILS[clave] = fallos
    if len(fallos) >= LOGIN_MAX_FAILS:
        return max(int((fallos[0] + _td_inv(minutes=LOGIN_WINDOW_MIN) - now).total_seconds()), 30)
    return 0


@router.post("/login", response_model=AuthResponse)
def login(req: LoginRequest, request: _Request_inv, db: Session = Depends(get_db)):
    # Email normalizado lowercase + búsqueda case-insensitive — fix para usuarios
    # que se registraron con email en mayúscula vía autocomplete del navegador.
    from sqlalchemy import func
    email_norm = (req.email or "").strip().lower()

    ip = _invite_client_ip(request)
    for clave in ("ip:" + ip, "em:" + email_norm):
        espera = _login_bloqueado(clave)
        if espera:
            raise HTTPException(
                status_code=429,
                detail="Demasiados intentos. Prueba otra vez en unos minutos.",
                headers={"Retry-After": str(espera)},
            )

    user = db.query(User).filter(func.lower(User.email) == email_norm).first()
    if not user or user.deleted_at is not None or not verify_password(req.password, user.password_hash):
        ahora = _dt_inv.utcnow()
        _LOGIN_FAILS["ip:" + ip].append(ahora)
        _LOGIN_FAILS["em:" + email_norm].append(ahora)
        # Mensaje uniforme aunque la cuenta esté eliminada (no leak de existencia/estado)
        raise HTTPException(status_code=401, detail="Email o contraseña incorrectos")

    # Entrada correcta: se limpia el contador de esa cuenta.
    _LOGIN_FAILS.pop("em:" + email_norm, None)

    return AuthResponse(
        token=create_token(str(user.id)),
        user_id=str(user.id),
        email=user.email,
        tokens=float(user.tokens),
        role=user.role,
        account_type=user.account_type,
    )


@router.post("/guided-bonus")
def guided_bonus(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """Entrega los tokens extra de la visita guiada. Idempotente.

    La app la llama UNA vez, al arrancar la visita guiada. Si el usuario ya la
    cobró antes, no vuelve a dar nada y responde `already: true` para que la
    pantalla no prometa un bono que no va a llegar.
    """
    # Bloqueo de la fila del usuario: sin esto, dos llamadas simultáneas (doble
    # toque, reintento de red) pasarían las dos el chequeo y cobrarían el bono
    # dos veces. Con el lock, la segunda espera y ve el apunte de la primera.
    user = (
        db.query(User)
        .filter(User.id == current_user.id)
        .with_for_update()
        .first()
    )
    if user is None:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")

    ya_cobrado = (
        db.query(UsageLog)
        .filter(
            UsageLog.user_id == user.id,
            UsageLog.endpoint == GUIDED_BONUS_ENDPOINT,
        )
        .first()
    )
    if ya_cobrado is not None:
        db.rollback()
        return {
            "granted": 0.0,
            "tokens": float(user.tokens),
            "already": True,
        }

    user.tokens = float(user.tokens) + GUIDED_BONUS_TOKENS
    # tokens_charged en negativo = entrega, no cobro. Así el bono resta en
    # cualquier suma de ingresos por usuario en vez de inflarla.
    db.add(UsageLog(
        user_id=user.id,
        endpoint=GUIDED_BONUS_ENDPOINT,
        model="bono-guiado",
        tokens_charged=-GUIDED_BONUS_TOKENS,
        success="ok",
        notes="bono visita guiada primera consulta",
    ))
    db.commit()
    return {
        "granted": GUIDED_BONUS_TOKENS,
        "tokens": float(user.tokens),
        "already": False,
    }


@router.get("/me")
def me(current_user: User = Depends(get_current_user)):
    return {
        "user_id":      str(current_user.id),
        "email":        current_user.email,
        "phone":        current_user.phone,
        "tokens":       float(current_user.tokens),
        "role":         current_user.role,
        "account_type": current_user.account_type,
    }


# ── GDPR/CCPA: Data export (DSAR) ─────────────────────────────────────────────
@router.get("/me/data-export")
def data_export(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Devuelve TODOS los datos personales del usuario en JSON portable.
    Cumple con: GDPR Art. 15 (right of access) + Art. 20 (data portability),
    CCPA "right to know".
    Nota: los datos del PERRO no son PII y no entran aquí.
    """
    from app.models.payment import Payment
    payments = db.query(Payment).filter(Payment.user_id == current_user.id).all()
    return {
        "exported_at": datetime.utcnow().isoformat() + "Z",
        "format_version": "1.0",
        "data_controller": "The Dogs Mind — Teodoro Mariscal Diaz",
        "user": {
            "id":           str(current_user.id),
            "email":        current_user.email,
            "phone":        current_user.phone,
            "tokens":       float(current_user.tokens),
            "role":         current_user.role,
            "account_type": current_user.account_type,
            "created_at":   current_user.created_at.isoformat() + "Z" if current_user.created_at else None,
            "deleted_at":   current_user.deleted_at.isoformat() + "Z" if current_user.deleted_at else None,
        },
        "company": {
            "name":                  current_user.company_name,
            "web":                   current_user.company_web,
            "cif":                   current_user.company_cif,
            "clients_per_year":      current_user.company_clients_per_year,
            "city":                  current_user.company_city,
            "country":               current_user.company_country,
            "billing_email":         current_user.company_billing_email,
            "collaborate_interest":  current_user.company_collaborate_interest,
            "has_logo":              bool(current_user.company_logo_base64),
        } if current_user.company_name else None,
        "payments": [
            {
                "id":                str(p.id),
                "stripe_session_id": p.stripe_session_id,
                "tokens":            p.tokens,
                "amount_eur":        p.amount_cents / 100.0,
                "status":            p.status,
                "created_at":        p.created_at.isoformat() + "Z" if p.created_at else None,
            }
            for p in payments
        ],
        "subprocessors": [
            {"name": "Anthropic",   "purpose": "AI inference (clinical analysis + avatars)", "region": "USA"},
            {"name": "Voyage AI",   "purpose": "Embeddings for RAG",                          "region": "USA"},
            {"name": "Qdrant Cloud","purpose": "Vector storage (knowledge base, no PII)",    "region": "EU"},
            {"name": "Railway",     "purpose": "Backend hosting",                             "region": "EU"},
            {"name": "Netlify",     "purpose": "Frontend hosting",                            "region": "USA/global CDN"},
            {"name": "Resend",      "purpose": "Transactional email (password recovery)",     "region": "USA"},
            {"name": "Plausible",   "purpose": "Analytics (privacy-friendly, no cookies)",    "region": "EU"},
            {"name": "Stripe",      "purpose": "Web payments processing",                     "region": "USA/EU"},
            {"name": "Apple",       "purpose": "App Store In-App Purchases (when applicable)","region": "USA/EU"},
        ],
        "notes": (
            "Este export incluye toda la información personal (PII) del usuario "
            "almacenada en nuestros sistemas. Datos del perro (raza, edad, conducta, "
            "análisis funcional, plan de intervención) no se consideran datos personales "
            "y por tanto quedan fuera del alcance de GDPR/CCPA respecto al usuario."
        ),
    }


# ── GDPR/CCPA: Account deletion ──────────────────────────────────────────────
class DeleteAccountRequest(BaseModel):
    password: str
    confirm:  str  # debe ser exactamente "DELETE" o "ELIMINAR"


@router.delete("/me")
def delete_account(
    req: DeleteAccountRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Elimina la cuenta del usuario con scrub PII (soft-delete).
    Cumple con: GDPR Art. 17 (right to erasure) + CCPA "right to delete".
    Requiere Apple App Store Guideline 5.1.1(v) (account deletion in-app).

    Mantiene la fila User para preservar integridad referencial con payments
    (necesario para registros fiscales). PII (email, password_hash, phone) se
    anonimiza. user_id de payments se mantiene asociado a la fila scrubeada.
    """
    # Re-verificar password (defensa contra session hijack)
    if not verify_password(req.password, current_user.password_hash):
        raise HTTPException(status_code=401, detail="Contraseña incorrecta")

    # Confirmación textual obligatoria
    # ELIMINA es la palabra que pide la etiqueta italiana ("Scrivi ELIMINA per
    # confermare"). Faltaba aquí: un italiano escribía exactamente lo que la app
    # le mandaba escribir y se llevaba un 400. Apple rechazo la 1.0.32 por no
    # encontrar el borrado de cuenta (5.1.1(v)), asi que la puerta tiene que
    # abrirse en los tres idiomas.
    if req.confirm.strip().upper() not in ("DELETE", "ELIMINAR", "ELIMINA"):
        raise HTTPException(
            status_code=400,
            detail="Confirmación inválida. Escribe 'DELETE', 'ELIMINAR' o 'ELIMINA' para continuar.",
        )

    if current_user.deleted_at is not None:
        # Idempotente: si ya está borrada, no hacemos nada
        return {"status": "already_deleted", "deleted_at": current_user.deleted_at.isoformat() + "Z"}

    # Scrub PII manteniendo fila para integridad fiscal
    deletion_ts = datetime.utcnow()
    current_user.email         = f"deleted-{current_user.id}@thedogsmind.deleted"
    current_user.password_hash = "deleted"
    current_user.phone         = None
    current_user.tokens        = 0
    current_user.role          = "deleted"
    current_user.deleted_at    = deletion_ts
    # Scrub PII de empresa (también es PII profesional bajo GDPR)
    current_user.company_name                 = None
    current_user.company_web                  = None
    current_user.company_cif                  = None
    current_user.company_clients_per_year     = None
    current_user.company_city                 = None
    current_user.company_country              = None
    current_user.company_billing_email        = None
    current_user.company_collaborate_interest = None
    current_user.company_logo_base64          = None
    db.commit()

    return {
        "status":     "deleted",
        "deleted_at": deletion_ts.isoformat() + "Z",
        "message":    (
            "Tu cuenta y todos tus datos personales han sido eliminados. "
            "Los registros de pago se conservan anonimizados durante 4 años "
            "por requisito legal fiscal (España). Puedes solicitar el borrado "
            "completo de los pagos contactando con privacy@thedogsmind.net."
        ),
    }


# ── Password recovery ─────────────────────────────────────────────────────────
RESEND_API_KEY = os.environ.get("RESEND_API_KEY", "").strip()
RESEND_FROM    = os.environ.get("RESEND_FROM", "Dogs Mind <onboarding@resend.dev>")
APP_URL        = os.environ.get("APP_URL", "https://thedogsmindbeta.netlify.app")


class ForgotPasswordRequest(BaseModel):
    email: EmailStr


def _generate_temp_password(length: int = 10) -> str:
    """Random readable password (no ambiguous chars). Legacy — ya no se usa
    en /forgot-password (ahora se manda un enlace), se conserva por si algún
    flujo interno lo necesita."""
    alphabet = (string.ascii_letters + string.digits).translate(
        str.maketrans("", "", "lI1O0o")
    )
    return "".join(secrets.choice(alphabet) for _ in range(length))


# ── Recuperación por ENLACE (founder 2026-07-31) ─────────────────────────────
# Antes se enviaba una contraseña generada que el usuario tenía que teclear a
# mano, y CADA nueva solicitud invalidaba la anterior. Como los correos son
# idénticos y sin hora, el usuario que reintentaba se dejaba fuera él solo
# (caso real jpcarmid@gmail.com). Ahora se envía un enlace firmado:
#   · No hay nada que teclear ni que copiar mal.
#   · Pedir varios enlaces NO rompe nada: todos siguen siendo válidos hasta
#     que se use uno; al cambiar la contraseña, la huella deja de coincidir y
#     todos los enlaces mueren a la vez (un solo uso efectivo).
#   · Sin tabla nueva ni migración: el estado va firmado dentro del token.
RESET_TOKEN_HOURS = 2


def _reset_fingerprint(password_hash: str) -> str:
    """Huella del hash actual: si la contraseña cambia, los enlaces caducan."""
    return hashlib.sha256((password_hash or "").encode()).hexdigest()[:16]


def create_reset_token(user) -> str:
    payload = {
        "sub": str(user.id),
        "typ": "pwreset",
        "pw":  _reset_fingerprint(user.password_hash),
        "exp": datetime.utcnow() + timedelta(hours=RESET_TOKEN_HOURS),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)


def _send_reset_link_email(to_email: str, link: str) -> None:
    """Envía el enlace de restablecimiento vía Resend."""
    if not RESEND_API_KEY:
        raise HTTPException(status_code=500, detail="RESEND_API_KEY no configurada en el servidor.")

    subject = "Restablece tu contraseña — The Dogs' Mind"
    html = f"""
    <div style="font-family: -apple-system, system-ui, sans-serif; max-width: 480px; margin: 0 auto; padding: 32px 24px; color: #1a1f17;">
      <div style="font-family: Georgia, serif; font-size: 24px; font-weight: 600; color: #4a6741; margin-bottom: 8px;">The Dogs' Mind</div>
      <div style="font-style: italic; color: #6a6a55; margin-bottom: 24px;">by Teo Mariscal</div>
      <p style="font-size: 16px; line-height: 1.6; margin-bottom: 24px;">Has pedido restablecer tu contraseña. Pulsa el botón y elige una nueva:</p>
      <p style="text-align:center; margin: 0 0 24px;">
        <a href="{link}" style="display:inline-block; background:#4a6741; color:#fff; text-decoration:none; font-size:16px; font-weight:700; padding:14px 28px; border-radius:100px;">Elegir mi contraseña</a>
      </p>
      <p style="font-size: 14px; line-height: 1.6; color:#555; margin-bottom: 16px;">El enlace caduca en {RESET_TOKEN_HOURS} horas. Si has pedido varios correos, <strong>cualquiera de ellos sirve</strong>: en cuanto uses uno, los demás dejan de funcionar.</p>
      <p style="font-size: 12px; line-height:1.5; color:#999; margin-top: 28px; border-top: 1px solid #eee; padding-top: 16px;">Si el botón no funciona, copia esta dirección en tu navegador:<br><span style="word-break:break-all;">{link}</span></p>
      <p style="font-size: 12px; color: #999; margin-top: 16px;">Si no has pedido este cambio, ignora este correo: tu contraseña actual sigue siendo válida. Ante cualquier duda escríbenos a <a href="mailto:privacy@thedogsmind.net" style="color:#999;">privacy@thedogsmind.net</a>.</p>
    </div>
    """
    try:
        with httpx.Client(timeout=10.0) as client:
            r = client.post(
                "https://api.resend.com/emails",
                headers={"Authorization": f"Bearer {RESEND_API_KEY}", "Content-Type": "application/json"},
                json={"from": RESEND_FROM, "to": [to_email], "subject": subject, "html": html},
            )
            if r.status_code >= 400:
                raise HTTPException(status_code=502, detail=f"Error enviando email: {r.text[:200]}")
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"Error de red enviando email: {e}")


def _send_password_email(to_email: str, temp_password: str) -> None:
    """POST email via Resend. Raises HTTPException on failure."""
    if not RESEND_API_KEY:
        raise HTTPException(
            status_code=500,
            detail="RESEND_API_KEY no configurada en el servidor.",
        )

    subject = "Tu nueva contraseña — Dogs Mind"
    html = f"""
    <div style="font-family: -apple-system, system-ui, sans-serif; max-width: 480px; margin: 0 auto; padding: 32px 24px; color: #1a1f17;">
      <div style="font-family: Georgia, serif; font-size: 24px; font-weight: 600; color: #4a6741; margin-bottom: 8px;">The Dogs Mind</div>
      <div style="font-style: italic; color: #6a6a55; margin-bottom: 24px;">by Teo Mariscal</div>
      <p style="font-size: 16px; line-height: 1.6; margin-bottom: 16px;">Has solicitado recuperar tu contraseña. Aquí tienes una nueva, generada al azar:</p>
      <div style="background: #f7f5ee; border: 1.5px solid rgba(184,146,42,0.45); border-radius: 12px; padding: 18px; text-align: center; font-size: 22px; font-weight: 700; letter-spacing: 2px; color: #1a1f17; font-family: 'Courier New', monospace; margin: 16px 0 24px;">{temp_password}</div>
      <div style="background: #fff8e6; border: 1.5px solid #e8c46c; border-radius: 10px; padding: 14px 16px; margin: 0 0 20px; font-size: 14px; line-height: 1.6; color: #6a4f10;">
        <strong>Importante:</strong> escribe esta contraseña <strong>a mano</strong> al iniciar sesión.<br>
        Si la copias y pegas, algunos clientes de email añaden caracteres invisibles (espacios o saltos de línea) que impiden el inicio de sesión y dan el mensaje &quot;Email o contraseña incorrectos&quot;.
      </div>
      <p style="font-size: 14px; line-height: 1.6; color: #555; margin-bottom: 8px;">Una vez dentro, te recomendamos cambiarla por una contraseña tuya en <em>Mis Tokens → Cambiar contraseña</em>.</p>
      <p style="font-size: 14px; line-height: 1.6; margin-top: 24px;"><a href="{APP_URL}" style="color: #4a6741; text-decoration: underline;">Iniciar sesión en Dogs Mind →</a></p>
      <p style="font-size: 12px; color: #999; margin-top: 32px; border-top: 1px solid #eee; padding-top: 16px;">Si no solicitaste este cambio, contacta con nosotros lo antes posible en <a href="mailto:privacy@thedogsmind.net" style="color: #999;">privacy@thedogsmind.net</a>.</p>
    </div>
    """

    try:
        with httpx.Client(timeout=10.0) as client:
            r = client.post(
                "https://api.resend.com/emails",
                headers={
                    "Authorization": f"Bearer {RESEND_API_KEY}",
                    "Content-Type": "application/json",
                },
                json={
                    "from":    RESEND_FROM,
                    "to":      [to_email],
                    "subject": subject,
                    "html":    html,
                },
            )
            if r.status_code >= 400:
                raise HTTPException(
                    status_code=502,
                    detail=f"Error enviando email: {r.text[:200]}",
                )
    except httpx.HTTPError as e:
        raise HTTPException(status_code=502, detail=f"Error de red al enviar email: {e}")


@router.post("/forgot-password")
def forgot_password(req: ForgotPasswordRequest, db: Session = Depends(get_db)):
    """
    Generate a new password, store its hash, and email it to the user.
    Returns 200 even if email doesn't exist (no enumeration leakage).
    Email is normalized to lowercase to avoid case-mismatch bugs.
    """
    # Fix audit 2026-05-17: usar case-insensitive match (func.lower) igual que
    # register/login. Antes el filter exacto fallaba en silencio para usuarios
    # cuyo email se persistió con mayúsculas pre-normalización → nunca recibían
    # email de recuperación pero la respuesta era "ok" (zero feedback).
    from sqlalchemy import func
    email_norm = (req.email or "").strip().lower()
    user = db.query(User).filter(func.lower(User.email) == email_norm).first()
    if user and user.deleted_at is None:
        # NO se toca la contraseña actual: sigue siendo válida hasta que el
        # usuario elija una nueva desde el enlace. Así, pedir el correo varias
        # veces (o pedirlo por error) nunca deja a nadie fuera.
        token = create_reset_token(user)
        link = f"{APP_URL.rstrip('/')}/reset.html?t={token}"
        _send_reset_link_email(user.email, link)
    # Always return same response regardless of email existence
    return {"ok": True, "message": "Si el email existe, recibirás un enlace en unos segundos."}


class ResetPasswordRequest(BaseModel):
    token: str
    new_password: str


@router.post("/reset-password")
def reset_password(req: ResetPasswordRequest, db: Session = Depends(get_db)):
    """Fija la contraseña elegida por el usuario desde el enlace del correo.

    El enlace lleva firmada la huella del hash actual: al cambiar la
    contraseña, esa huella deja de coincidir y TODOS los enlaces emitidos
    quedan invalidados de golpe (un solo uso efectivo, sin tabla extra).
    """
    if len(req.new_password or "") < 6:
        raise HTTPException(status_code=400, detail="La contraseña debe tener al menos 6 caracteres")
    try:
        payload = jwt.decode(req.token, JWT_SECRET, algorithms=[JWT_ALGORITHM])
    except Exception:
        raise HTTPException(status_code=400, detail="El enlace ha caducado o no es válido. Pide uno nuevo.")
    if payload.get("typ") != "pwreset":
        raise HTTPException(status_code=400, detail="Enlace no válido.")
    user = db.query(User).filter(User.id == payload.get("sub")).first()
    if not user or user.deleted_at is not None:
        raise HTTPException(status_code=400, detail="Enlace no válido.")
    if payload.get("pw") != _reset_fingerprint(user.password_hash):
        raise HTTPException(status_code=400, detail="Este enlace ya se ha usado. Pide uno nuevo si lo necesitas.")

    user.password_hash = hash_password(req.new_password)
    db.commit()
    # Sesión lista: el usuario entra directo, sin volver a escribir nada.
    return {
        "ok": True,
        "token": create_token(str(user.id)),
        "email": user.email,
        "account_type": user.account_type,
    }


# ── Change password (logged in) ──────────────────────────────────────────────
class ChangePasswordRequest(BaseModel):
    current_password: str
    new_password: str


@router.post("/change-password")
def change_password(
    req: ChangePasswordRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    """
    Cambia la contraseña del usuario autenticado.
    Requiere reautenticación con la contraseña actual (defensa session hijack).
    """
    if not verify_password(req.current_password, current_user.password_hash):
        raise HTTPException(status_code=401, detail="Contraseña actual incorrecta")
    new_pw = (req.new_password or "")
    if len(new_pw) < 6:
        raise HTTPException(status_code=400, detail="La contraseña nueva debe tener al menos 6 caracteres")
    if new_pw == req.current_password:
        raise HTTPException(status_code=400, detail="La nueva contraseña debe ser distinta de la actual")
    current_user.password_hash = hash_password(new_pw)
    db.commit()
    return {"ok": True, "message": "Contraseña actualizada correctamente"}
