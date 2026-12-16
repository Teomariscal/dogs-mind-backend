import logging
import time
from collections import defaultdict, deque
from fastapi import APIRouter, Request, Header, Depends, HTTPException
from app.core.qdrant_client import get_qdrant_client
from app.config import get_settings
from app.database import get_db

router = APIRouter(tags=["health"])
_log = logging.getLogger("frontend.errors")


# ── CERRADO EL 16-dic-2026 ────────────────────────────────────────────────
# Founder: "cierra todo y deja impenetrable el backend y especialmente que
# nadie pueda saber cuantos usuarios tenemos ni sus mails".
#
# /health contaba el armazon a cualquiera que pasara: entorno, que modelos de
# IA usamos y si Qdrant estaba conectado. No son datos de usuarios, pero es
# justo el mapa que necesita alguien de fuera para saber por donde empujar.
# Ahora solo dice que el servidor responde. El detalle sigue existiendo para
# quien tenga sesion de admin, en /health/detalle.
@router.get("/health")
def health_check():
    return {"status": "ok"}


@router.get("/health/detalle")
def health_detail(authorization: str = Header(None), db=Depends(get_db)):
    """El /health de antes, pero solo para admin. Y si no eres admin responde
    404, no 403: un 403 confirmaria que la ruta existe."""
    user = None
    try:
        if authorization and authorization.startswith("Bearer "):
            from app.api.routes.auth import decode_token
            from app.models.user import User
            uid = decode_token(authorization.split(" ", 1)[1])
            user = db.query(User).filter(User.id == uid).first()
    except Exception:
        user = None
    if not user or user.deleted_at is not None or (getattr(user, "role", None) or "user") != "admin":
        raise HTTPException(status_code=404, detail="Not Found")

    settings = get_settings()
    qdrant_ok = False
    try:
        get_qdrant_client().get_collections()
        qdrant_ok = True
    except Exception:
        pass
    return {
        "status": "ok",
        "env": settings.app_env,
        "clinical_model": settings.clinical_model,
        "avatar_model": settings.avatar_model,
        "embedding_model": settings.embedding_model,
        "qdrant": "connected" if qdrant_ok else "unreachable",
    }


# El buzon de errores del frontend tiene que seguir abierto: un fallo de JS
# puede ocurrir ANTES de que el usuario inicie sesion, y si exigiera cuenta
# dejariamos de ver justo los fallos de la pantalla de entrada. Lo que no
# puede es ser un grifo libre para llenar el registro: limite por IP.
_FE_HITS: dict = defaultdict(lambda: deque(maxlen=40))
FE_MAX = 30          # por ventana
FE_VENTANA = 600     # segundos


def _fe_pasa(ip: str) -> bool:
    ahora = time.time()
    cola = _FE_HITS[ip]
    while cola and cola[0] < ahora - FE_VENTANA:
        cola.popleft()
    if len(cola) >= FE_MAX:
        return False
    cola.append(ahora)
    return True


@router.post("/health/log-error")
async def log_frontend_error(request: Request):
    """Receive and log JS errors from the frontend."""
    ip = (request.client.host if request.client else "?") or "?"
    xff = request.headers.get("x-forwarded-for")
    if xff:
        ip = xff.split(",")[0].strip()
    if not _fe_pasa(ip):
        return {"ok": True}          # se descarta en silencio, sin pistas
    try:
        body = await request.json()
        _log.error(
            "[FE-ERROR] type=%s msg=%s file=%s line=%s ua=%s ts=%s",
            body.get("type", "?"),
            body.get("msg", "?")[:200],
            body.get("file", "?"),
            body.get("line", "?"),
            body.get("ua", "?")[:80],
            body.get("ts", "?"),
        )
    except Exception:
        pass
    return {"ok": True}
