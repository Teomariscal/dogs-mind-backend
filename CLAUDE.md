# The Dogs' Mind — contexto obligatorio

## ⛔⛔ PUERTA DURA — **NUNCA LA WEB. SIEMPRE LA APP.**

**Palabras del founder, 16-dic-2026, repitiendolo por enesima vez:**

> *"yo nunca, jamas, y en resaltado, jamas en la vida, nunca hablo de la web si no
> digo especificamente la web. Si no, me refiero todo el rato a la app, porque la web
> no me importa nada. Nadie usa la web... Ahora mismo los usuarios solamente usan la
> app de App Store o de Google Play. Por lo tanto, no pierdas el tiempo. Nunca voy a
> hablar de la web, a menos que te diga, hablamos de la web... Las apps van por su
> cuenta y todas las compilaciones son para ellas, excepto cuando te diga, haz algo
> en la web."*

**LA PUERTA, y no es interpretable:**

1. Cualquier frase suya —un fallo, una queja, una mejora, "entra y mira", "esto esta
   mal"— es **LA APP**: el binario de App Store o de Google Play. Por defecto, iPhone.
2. **La web solo entra si el escribe la palabra "web"** (o "landing", o nombra el
   dominio) **en ESE mensaje.** No se hereda de un mensaje anterior ni de un trabajo
   abierto: cada peticion se lee sola.
3. **No se mide en el navegador y se cuenta como si fuera la app.** Si pruebo en el
   navegador por rapidez, el navegador va a **375 px** y el dato se da diciendo
   "medido en el navegador a ancho de app"; el dato que vale se lee **dentro del IPA
   y del AAB**, o en el simulador con la app instalada.
4. **Un hallazgo que solo existe en la web NO se le cuenta.** Va aparte, o no va.
   Pasó el 16-dic: le di la portada `dmw-*` en castellano como si fuera un fallo del
   italiano de la app, y solo sale a 1440 px, en la web. Le hice perder el tiempo.
5. **Ninguna compilacion, ningun deploy y ninguna comprobacion de la web** se hace
   porque yo lo deduzca. Las compilaciones son de las apps.

**LA WEB NO ES EL REFLEJO DE LA APP: SON DOS PRODUCTOS DISTINTOS.** Palabras del
founder, 16-dic, corrigiendome: *"la web puede llevar botones diferentes, funciones
diferentes, actividades diferentes, imagenes diferentes, el diseno diferente. La web no
es nunca el reflejo de la app. Nunca. Puede ser que sea igual o puede ser que sea
completamente diferente. O puede ser que en la web vendamos bolas de Navidad, mientras
en la app seguimos con conducta... la funcion de perreras no va a estar en la app en
mucho tiempo, pero la queremos desarrollar en la web. Son dos cosas diferentes."*

**Y QUE ES LA WEB, con sus ejemplos (16-dic):** *"La web tendra un blog, tendra fotos, tendra informacion,
tendra noticias, tendra botones diferentes, tendra posiblemente una zona de chat, tendra 1000 cosas que no
tienen que ver. La app y la web no son lo mismo."* → La web es un SITIO con vida propia: blog, fotos,
informacion, noticias, chat, lo que el decida. No es un escaparate de la app ni su copia.

6. **No hay "pasar lo de la app a la web" por defecto.** Una novedad de la app NO se
   lleva a la web por iniciativa mia, y un cambio de la web NO toca la app. Cada una
   tiene sus botones, sus funciones, sus imagenes y su diseno. Pueden coincidir o no.
7. **PERRERAS (canili) ES DE LA WEB.** No va a estar en la app en mucho tiempo, y se
   desarrolla en la web. Lo que se haga ahi no entra en los binarios.
8. La web nunca es la prueba de nada de la app: si algo se ve bien en la web no esta
   comprobado, y si se ve mal en la web no es un fallo de la app que contarle.
9. **Lo que corrige esto:** el 16-dic escribi aqui que la web era "un eco" y "reflejo
   posterior" de la app. Es FALSO y el me lo corrigio. Esa linea queda anulada.

**LOS BUILDS LOS LANZO YO.** Palabras del founder, 16-dic: *"El build lo lanzas tu, no lo lanzo yo, lo
lanzas tu."* `scripts/compilar-apps.sh <version>` lo corro YO, no se le pide que lo pegue en su terminal.
Lo que sigue siendo suyo y no se toca: **el OK para ENVIAR o PUBLICAR** en App Store y en Google Play
(decision del 1-sep). Si el entorno me bloquea la ejecucion, se lo digo en ese momento con esas palabras,
no se convierte en una regla de que lo lance el.
**Y ANTES DE LANZARLO, SE COMPRUEBA.** Sus palabras: *"Vas en automatico, por lo tanto lo lanzas tu, pero
antes lo compruebas."* El orden es: arreglar en la fuente → **comprobarlo en la app (simulador) y medirlo**
→ compilar → **abrir el index DENTRO del IPA y del AAB y medir que el arreglo esta** → `listo-para-enviar.sh
comprobar` → pedirle el OK → subir. Automatico no significa a ciegas: cada paso se mide antes del siguiente.

**EXCEPCION VIVA (la abrio el, el 16-dic, con esas palabras):** el trabajo de pasar
la beta a `thedogsmind.net` —portada, perfiles, botonera, perreras— **ES web, y es la
unica web abierta**. Eso no autoriza ninguna otra cosa en la web.

---

## REGLA DURA — RUTA ÚNICA

**Todo lo de este proyecto vive en este repositorio. Punto.** Decisiones, estado,
pendientes, contexto. Nada en memoria, nada solo en el chat, nada en dos sitios.

1. El founder decide algo → **se escribe aquí ANTES de empezar el trabajo.**
2. Antes de tocar un subsistema → **se lee este fichero.** Si lo que voy a hacer
   contradice una línea, me paro y pregunto.
3. Una decisión cambia → **se corrige la línea vieja en la misma respuesta.**

Este fichero se carga solo al trabajar aquí. La memoria se sirve a ratos y la
conversación se resume: lo que solo vive en el chat desaparece. Por eso una
sola ruta, y es ésta.

---

## ⛔ DECISIONES VIGENTES

Si algo que voy a hacer contradice una de estas líneas, me paro y pregunto.

| desde | decisión |
|---|---|
| 16-dic-2026 | **EL HOME DE thedogsmind.net PASA A SER LA BETA.** Palabras del founder: *"vamos a pasar la Beta a thedogsmind.net incluyendo las features actuales mas el diseno de la beta con lso animes y el nuevo palette y la version perrreras"* · *"sin que falte nada de la actual pero integrandola en la beta"* · *"el home va a ser la beta"*. O sea: **la portada de produccion es la landing de BeVirtual** (hoy en la raiz de `beta.thedogsmind.net`, replicada en `web-landing/`), y la app entera cuelga de ahi. **NO SE PIERDE NI UNA FUNCION DE LA DE HOY**: la beta consigue su aspecto APAGANDO la app —en `beta.html` la clase `zona-prot` se queda puesta siempre y deja mudas `.dmw-nav`, `.dmw-saldo`, `.dmw-bar2` y `.bottom-nav` en TODAS las pantallas (decision del 13-dic (4), *"esta Beta solo tiene las funciones de Bevirtual + Canile"*)—; **eso se cae**: el diseno se queda y la barra, los creditos y el resto de pantallas vuelven. Entra tambien el modulo de perreras como una seccion mas, la paleta de BeVirtual, las fuentes Lora/Inter y los Aigents con alfa abajo. **PUERTA DE PUBLICACION:** inventario de pantallas y botones de thedogsmind.net HOY contra el inventario de la version nueva; no se publica con una sola diferencia que el founder no haya pedido. **LA NAVEGACION:** desde esa portada se elige **Pet Owner o Profesional**. Palabras del founder: *"pet owner mejor que particular"*. **"Pet Owner" se queda en INGLES en los tres idiomas**, como ya esta hoy el rotulo de esa tarjeta (sale "PET OWNER" encima de "Privato" en la version italiana) y como "International Hub", "Welcome" y "AI for Canine Behavior": es marca, no un olvido de traduccion. Deja de llamarse "Particular"/"Privato"/"Private" en la portada, y esa eleccion mete al usuario en **su seccion, con una BOTONERA ARRIBA con las features**, pintada con la paleta de BeVirtual. Palabras del founder: *"y cuando elihan profesional o particular entran en la seccion que tiene botonera arriba con features pero en el mismo palette que bevirtual"*. O sea: la barra de la app de hoy (`.dmw-nav`) no vuelve tal cual —vuelve convertida en esa botonera, arriba, con el aspecto de BeVirtual—, y hay DOS: la del profesional y la del particular. **LA CARA NUEVA ES SOLO DE LA WEB: NO ENTRA EN APP STORE NI EN GOOGLE PLAY.** Palabras del founder: *"no entra en appstore ni google play"*. Como `frontend/index.html` es la misma fuente para los tres sitios, el aspecto nuevo se ACOTA —igual que hoy se acota el modulo de perreras con `[data-zona="protectoras"]` y `body.zona-prot`— de modo que dentro del binario (Capacitor: `window.Capacitor.getPlatform()` devuelve 'ios' o 'android') la app siga siendo EXACTAMENTE la de hoy. **COMPROBACION OBLIGATORIA antes de compilar: abrir el index DENTRO del IPA y del AAB y medir que no llevan la cara nueva**, no basta con mirar el repositorio. **SON TRES VERSIONES, NO UNA.** Palabras del founder: *"hay 3 versiones"*. La portada nueva, la eleccion de perfil y la botonera van en **castellano, ingles e italiano**: cada texto nuevo entra en los TRES diccionarios de `TRANSLATIONS` y la landing ya tiene sus tres caminos (`/particulares` y `/profesionales`, `/en/...`, `/it/famiglie` y `/it/professionisti`). **La puerta del inventario se pasa en los tres idiomas**, no solo en castellano. **LA BOTONERA ES LA MISMA EN LOS DOS PERFILES, MENOS UNA COSA.** Palabras del founder: *"pet owner no lleva inspiracion profesional y profesional si"* · *"todo igual de botoneras menos eso"*. O sea: Pet Owner y Profesional ven las MISMAS features, y la unica diferencia es **Inspiracion Profesional** (tarjeta `#home-insp-btn` + pantalla `s-training`, clave `insp_t1`), que va SOLO en la botonera del profesional. Eso es lo que ya hace la app hoy —la tarjeta solo se pinta con `account_type='professional'`—, asi que la botonera hereda esa regla y no se inventa ninguna otra diferencia. **PERRERAS SE QUEDA ABIERTO Y SE ENTRA POR DOS VIAS.** Palabras del founder: *"bloque de perreras se queda abierto y se enrtra por dos vias : una tal como esta en beta bajando el scroll y otra con botonera superior"*. O sea: SIN codigo de canile, cualquiera entra; (1) bajando el scroll desde la portada, tal como esta hoy en la beta, y (2) desde la botonera de arriba. Las dos llevan al mismo sitio. **OJO CON EL VALOR `particular` (medido el 16-dic):** lo que decide que el informe salga en version Pet Owner o en version profesional es `account_type`, y sus dos unicos valores validos son `particular` y `professional` (`app/models/user.py:9`); se parte en `clinical_ai.py:129` y `intervention_ai.py:35` (`is_petowner = account_type == 'particular'`) y manda prompts distintos (`app/core/prompts/petowner_clinical.py`, `petowner_intervention.py`, `petowner_training_overlay.py`), ademas de quitar el logo y el nombre de empresa del PDF (`pdf_export.py:435`). **Al renombrar la tarjeta a "Pet Owner" se cambia SOLO EL ROTULO: el valor que viaja al servidor sigue siendo `particular`**, o esas cuentas recibirian el informe profesional sin que nadie se entere. |
| 15-dic-2026 (3) | **"AI for Canine Behavior" ES MARCA Y NO SE TOCA, EN NINGUN IDIOMA.** Palabras del founder: *"AI for Canine Behavior es una parte de la marca. Eso no se toca."* Va en ingles en los TRES diccionarios (`splash_title`) y quemado dentro del video del splash (`intro-splash.mp4`), y asi se queda: **no es un olvido de traduccion**, igual que "Welcome", "Skip intro" y "Don't show me again" (6-sep). Surgio al auditar el italiano el 15-dic: lo encontre, lo reporte y NO lo toque. Si vuelve a aparecer en una auditoria de idioma, se deja igual. |
| 15-dic-2026 (2) | **LA APP NO DIAGNOSTICA, NO MEDICA Y NO LLEVA HISTORIALES CLINICOS: ESE ES EL MARCO LEGAL.** Palabras del founder: *"no son casos clinicos, sino es un modelo estamos aconsejando, dando opinion, no tenemos ningun diagnostico, damos solamente un plan de intervencion, igual que haria un adiestrador o un profesional del mundo del perro"* · *"No hay medicacion, es un proceso muy diferente. Es igual que una clase de yoga."* · y sobre la privacidad: *"la privacidad en perros no existe"*, *"los usuarios no dejan sus datos de contacto ni exponen cosas personales de ellos"*, *"creo que esto estamos exagerando"*. **CONSECUENCIA: los datos que trata la app se refieren al ANIMAL, no a la salud del usuario, y NO son categorias especiales del articulo 9 del RGPD.** Eso es lo que queda escrito en la politica, en los tres idiomas. **Lo unico que faltaba de verdad** —medido el 15-dic leyendo `frontend/privacy.html`, que ya traia responsable, bases legales, plazos, derechos, autoridad de control y CCPA— **eran las TRANSFERENCIAS FUERA DE LA UNION EUROPEA**: la politica nombraba a Anthropic, Voyage AI, Netlify, Resend y Stripe con su pais, pero no decia con que garantia salen los datos (articulo 13.1.f del RGPD). Se anade **4c** (Clausulas Contractuales Tipo + EU-U.S. Data Privacy Framework, y que al motor de IA NO se le manda nombre, email, telefono ni pago) y **5b** (que son y que no son los datos del perro: no historial clinico, no diagnostico, no medicacion, no venta de datos, no perfiles, y que no se metan datos de terceros en los textos libres). Va en `privacy.html` Y en la pantalla `s-privacy` de la app, con **9 claves nuevas en los TRES diccionarios**. **EL TEXTO LO ESCRIBI YO, A PETICION SUYA** (*"quiero que lo crees tu, que lo prepares tu con todo tu conocimiento y luego yo se lo pregunto a mi asesor... porque si le pido que lo haga va a tardar muchisimo tiempo"*): **esta PUESTO y PENDIENTE del repaso de su asesor**, no validado por un abogado. La app ya paso App Store y Google Play con la politica anterior. Medido en la beta servida: 4c y 5b en es/en/it, 14 bloques con sintaxis correcta, 9 claves x 3 diccionarios, 0 comentarios internos. `CACHE_NAME` a v344. **Produccion la lanza el founder.** |
| 15-dic-2026 | **LO QUE SE PUBLICA SALE SIN COMENTARIOS. EL REPOSITORIO LOS CONSERVA.** Lo descubrio un ingeniero informatico italiano al que el founder dio un codigo: *"tiene acceso a ver hasta las conversaciones que tenemos entre nosotros durante el montaje de la app"*. **MEDIDO ese dia en `https://thedogsmind.net/index.html` SERVIDO: 157 comentarios citandole, 105 KB, y 32 citas suyas literales entrecomilladas** (`founder 2026-08-17: "no puedo volver atras"`), legibles con "ver codigo fuente". En `beta.html`, 192. Los `.md` del repositorio NO estaban expuestos (404). **La causa es mia:** la regla del repositorio dice que toda decision se escribe, y yo las escribi dentro de `frontend/index.html`, que es a la vez la fuente y lo que se sirve. **El arreglo NO es borrarlas** —son la memoria del proyecto—: `scripts/preparar-web.sh` hace una copia limpia y `publicar.sh` publica ESA; `compilar-apps.sh` limpia tambien las dos copias que `cap sync` mete en los binarios, porque la app instalada las llevaba igual. No es un buscar-y-reemplazar: usa el analizador de terser (`tools/publicacion/`), porque un reemplazo rompe expresiones regulares y URLs. **Comprobado comparando los arboles de sintaxis de los 14 bloques: identicos salvo comillas y claves tipo `'Authorization'` → `Authorization`, que es lo mismo en JavaScript.** Ambos scripts se niegan a publicar si queda una sola cita. Tambien se dejan fuera las copias `index.ANTES-*` que habia sueltas en `frontend/`. Beta ya publicada limpia (0 restos, medido); **la web de produccion NO: el despliegue lo tiene que lanzar el founder.** |
| 13-dic-2026 | **LA BETA DE PROTECTORAS LLEVA EL DISENO DE BEVIRTUAL Y TIENE QUE PARECER UNA SECCION DE ESA PAGINA, NO OTRA PAGINA.** Palabras del founder: *"que todo quede con este diseno"* · *"Fuentes, palette, pantone todo deberias ser igual al diseno que te he mamndado"* · *"No puede parecer una pagina aparte, tiene que parecer una seccion de la propia pagina de bevirtual"*. La maqueta de la agencia (`https://staging-thedogsmind.devbevirtual.com/`) esta replicada en `web-landing/` y se publica en la raiz de `https://beta.thedogsmind.net`; la app entera va en `/beta.html`. **La paleta** (leida de su CSS): `#012527` papel · `#16393b` y `#2c4e50` superficies · `#f8fbfc` / `#ccd6d7` / `#9aaaaa` texto · `#3c585a` lineas · `#06b6d4` y `#06d6f0` cian. **Las fuentes:** Lora para los titulares (-1,5 px de tracking) e Inter para todo lo demas; **Jost no entra en el modulo**. **Y no basta con el color:** dentro de `[data-zona="protectoras"]` van tambien la escala (titular hasta 48 px, cuerpo 17 px, rotulos 12 px con 0,14em), las columnas de 672 px, el fondo PLANO —sin el campo de estrellas de `body::before`, sin la rejilla de `.phone::before` y sin el brillo verde de `.ct-card::before`— y **la cabecera de la portada**, que se construye en `ponerHome()` y sustituye a la barra de la app. Medido el 13-dic sobre las 11 pantallas, 1.689 elementos: **0 fuentes fuera** y **15 valores fuera de paleta de 3.378**. **EL SISTEMA ESCRITO ESTA EN `SISTEMA_PROTECTORAS_BEVIRTUAL.md`**: cuatro superficies SOLIDAS (N0 #012527 · N1 #16393b · N2 #2c4e50 · acento #06b6d4), **ninguna transparencia**, y el color del texto lo manda la superficie. Contrastes medidos: blanco sobre cian **2,43**, muted sobre N2 **3,76**, #6b7f80 sobre N1 **2,96** → esas tres combinaciones estan PROHIBIDAS; sobre el acento solo va #012527 (6,68). Hay una red de seguridad en `normalizarPaleta()`, que al activar cada pantalla lleva al nivel que toca cualquier relleno translucido o color fuera de paleta, inline incluido. Medido el 13-dic en las 11 pantallas y 1.107 textos: **0 valores fuera de paleta, 0 fuentes fuera de Inter/Lora y 0 fallos de contraste**. Copia de la version anterior: `frontend/index.ANTES-PALETA-BEVIRTUAL-13dic.html`. Esto vale SOLO para la beta de protectoras: lo acota `[data-zona="protectoras"]` y `body.zona-prot`, y el resto de la app no se toca. |
| 13-dic-2026 | **LOS AIGENTS DEL MODULO VAN ABAJO, CON FONDO TRANSPARENTE, Y MARIO NO ENTRA.** Palabras del founder: *"Ale esta tapada debajo de unos cuadros, habra que ponerla abajo para que no la tape a nadie"* · *"quita a Mario en la presentacion, pero Cecilia es importante que te de tiempo. Deja fondo transparente"*. **El fondo del modulo es la BANDA (#16393b / lab(21.5099%…)) y las TARJETAS son el PAPEL (#012527)**, igual que en la web de BeVirtual (`bg-paper` sobre `bg-surface`); lo tenia al reves y por eso se veia como el fondo antiguo. **Y los colores van en `lab()`, no en hexadecimal**: su CSS los declara asi y en una pantalla P3 el hex sRGB tira a verde. Valores exactos leidos de su hoja: papel `lab(12.2266% -12.5176 -5.13913)` · banda `lab(21.5099% -12.5623 -5.17998)` · nivel 2 `lab(30.7918% -12.5869 -5.20641)` · ink `lab(98.5269% -1.10841 -.46587)` · body `lab(85.0296% -3.48163 -1.46074)` · muted `lab(68.2691% -5.37729 -2.25143)` · linea `lab(35.3746% -10.7166 -4.447)`; el cian sigue en hex. `normalizarPaleta()` traduce ademas los gemelos sRGB que queden sueltos. Medido el 13-dic en las 11 pantallas, 1.698 elementos: **0 valores fuera**. **Los aigents** van `position:fixed; bottom:0; right:12px; width:190px; z-index:40; pointer-events:none` y se esconden por debajo de 1180 px: antes iban en z-index 0 y las tarjetas los tapaban. **Mario sale del modulo** (su `.webp` no tiene canal alfa: se veia un rectangulo opaco) y **Cecilia se recorto** con Vision (`VNGenerateForegroundInstanceMaskRequest`, script en el scratchpad) a `aig-cecilia-alfa.webp`, 388x700 con alfa, usado SOLO en el modulo; `aig-cecilia-heygen.webp` sigue intacto para el resto de la app. Ale, Niaz y Katja ya tenian alfa. **PENDIENTE, es produccion:** la estructura de BeVirtual son VIDEOS con alfa (`.mov` HEVC + `.webm`, poster `.webp`, 408x600, `object-contain object-bottom`, `motion-reduce:hidden`); los nuestros son imagenes fijas. |
| 12-dic-2026 | **CADA CANILE TIENE SU PERFIL —LOGO Y DATOS— Y DECENAS DE PERROS.** Palabras del founder: *"cada canile va a tener su perfil y metera su logo y datos"* · *"y tendra decenas de perros registrados"*. **MEDIDO el 12-dic, y hay dos agujeros:** (1) **no existe ningun perfil de protectora**: hoy solo hay un nombre que puse yo en `localStorage['rf_protectora']` con 'Canile Mozzarella' por defecto; "perfil del refugio" y "email del refugio" salen **0 veces** en el codigo, y las 317 apariciones de "logo" son el logo de la APP, no el del canile. (2) **la lista de perros no aguanta decenas**: medida la pantalla entera, tiene **0 buscadores, 0 filtros, 0 ordenaciones y 2 botones**; con cuarenta perros es un listado plano por el que hay que bajar a ojo. **Lo que SI aguanta es el tamano:** un perro ocupa **1.475 bytes**, asi que 50 perros son **72 KB** contra los **12.800 KB** que admite el navegador. **Lo que NO cabe son las fotos:** una foto de movil son 2-5 MB, y 50 fotos son 100-250 MB contra 12,8 MB. **CONSECUENCIA DURA: la foto del perro no puede vivir en `localStorage`.** O va al servidor, o el modulo deja de caber el dia que se suban fotos. PENDIENTE, no construido. |
| 12-dic-2026 | **LA FICHA DE ENTRADA SE SEPARA DE LA ANAMNESIS DE CONDUCTA.** Palabras del founder: *"partimos de separar la ficha de entrada con datos basicos de la anamnesis de conducta"*. Hecho y comprobado en la beta el 12-dic. **Arriba (`s-ficha-refugio`)** los datos que se ponen UNA vez: identificacion, estancia, de donde viene, lo que cuenta quien lo entrega y ficha sanitaria. **Abajo (`s-refugio-pruebas`)** lo que SE REPITE: las veinte pruebas y el perfil de match, que es justo lo que su frase pedia (*"la ficha debe ser recurrente... obviamente el nombre no varia ni el chip pero si sus respuestas a estimulos"*). Las dos pantallas comparten los mismos campos por id, asi que los 12 lectores de `situaciones` no se tocaron. **Y sobre esa separacion se montaron LAS RONDAS**, que antes no existian: al cerrar un test se guarda una copia con fecha e indice en `p.rondas[]` y `situaciones`/`match` siguen siendo la ronda viva. Probado de punta a punta: test 1 = 0 %, test 2 = 86 %, y el primero NO se borra. |
| 12-dic-2026 | **EL INDICE DE ADOPTABILIDAD ES UNA SERIE, NO UN NUMERO. EL PERRO REPITE EL TEST.** Palabras del founder: *"un perro al entrar tendra un Indice de adoptabilidad y despues de un tiempo volvera a pasar el test para ver si ha mejorado"* · *"gracias al apoyo de la aplicacion"* · *"los indices van variando en funcion de sucesivos test"* · *"es muy importante eso"*. **ESTO ES LA PRUEBA DE QUE LA APP SIRVE**: el indice de entrada y el de dentro de unos meses son el antes y el despues. **LO QUE HAY HOY NO LO PERMITE, comprobado el 12-dic leyendo el codigo:** cada prueba se guarda en `_perroActivo.situaciones[String(n)]` con UN SOLO VALOR y la linea que escribe lo sobrescribe; **la palabra "ronda" no aparece ni una vez en el modulo**, y hay **12 sitios** que leen `situaciones`. O sea: el segundo test BORRA el primero y la mejora se pierde sin dejar rastro. **CONSTRUIDO Y COMPROBADO EL 12-DIC.** El arreglo no toco ese sitio, precisamente por los 12 lectores: `situaciones` y `match` siguen siendo LA RONDA VIVA, y al pulsar "Cerrar este test" se guarda una copia con fecha e indice en `p.rondas[]`. Las respuestas se quedan puestas a proposito, porque el perro repite el test y solo se cambia lo que haya cambiado. Probado de punta a punta en la beta: test 1 = 0 %, test 2 = 86 %, el primero NO se borra, y el grafico pinta los dos puntos. El indice es el IDAP (prevalencia de respuestas adaptativas, 0-100). |
| 12-dic-2026 | **PROTECTORAS SE DISENA PARA PORTATIL U ORDENADOR, NO PARA MOVIL.** Palabras del founder: *"este formato es para portatil u ordenador"*. El modulo lo usa el operario de la protectora sentado a un ordenador, no de pie con el telefono. **Consecuencia inmediata, medida el 12-dic a 1440 px:** la ficha del perro mide **20.084 px de alto (22,3 pantallas)** y el formulario ocupa **588 px de 1440, el 41 %** del ancho: mas de la mitad de la pantalla vacia, y eso DOBLA el scroll. En movil ese mismo formulario ocupa el 94 %, asi que el diseno de hoy es el de movil estirado. Tambien medido: **7 secciones numeradas, 0 botones para saltar a una, 0 elementos fijos** (ni guardar, ni progreso, ni indice) y el unico boton de guardar esta en el pixel **20.071 de 20.084**. La ficha SI se guarda sola en cada tecla, pero nada en pantalla lo dice. **Esto NO cambia la regla general de la app**, que sigue siendo el movil (`feedback_por_defecto_es_la_app`): es una excepcion de este modulo. |
| 11-dic-2026 | **PROTECTORAS: EL QUE SE PUNTUA ES EL CANDIDATO, DE 0 A 10, Y HAY CUATRO PUERTAS DURAS.** Palabras del founder: *"lo que tenemos que decidir es cual es el que recibe la calificacion, el perro o el candidato"* y la escala que dio: **9-10 cualquier perro · 7-8 la mayoria · 5-6 faciles con algun pequeno detalle · 3-4 solo faciles · 0-2 no valido**. **PUERTAS (no se compran con puntos):** *"atarlo aunque sea 5 minutos es excluyente"*, *"en cualquier caso"* → nota 0 · *"si es 0 paseos al dia, le daria un 0 tambien, no puede adoptar"* → nota 0 · *"economia nula es practicamente no puede ser adoptante"* → techo 2 · un perro en la casa con conductas agresivas en el ultimo mes → techo 2, porque *"es no valido POR LO DEL PERRO, no por lo demas"*. **PERRO DE CAZA = GRUPOS 7 y 8 DE LA FCI** (*"no es correcta tu clasificacion"* · *"me refiero a los grupos 7 y 8 FCI"*): su agresion sube la dificultad al techo porque *"en un porcentaje alto de casos no es una agresion simple por proteccion de recursos, suele coincidir con casos mas complejos, mas dificiles de resolver y a veces con componente patologico"*. Esto ANULA las tres listas de razas que habia escrito yo (no existe el grupo "razas de las que no se espera agresion"; el labrador pesa por ser grupo 8, y el podenco es grupo 5 y no entra). **LOS CORTES DE LA ESCALA NO ESTAN VALIDADOS:** se ajustaron a 12 casos del 10-dic y al probarlos con 8 casos nuevos acertaron **2 de 7**. Criterios, casos y fallos medidos en `SPEC_PROTECTORAS.md`. |
| 18-nov-2026 | **PROTECTORAS: NO ES UNA ELEGIBILIDAD ÚNICA. Se parte por idioma, igual que el resto de la app.** Palabras del founder: *"en italiano llevará las dos opciones conductual y cognitivista"* · *"en español e inglés RAG conductual"*. **Español e inglés → una sola vía, conductual, RAG A.** **Italiano → el usuario elige ABA o Cognitivista**, como ya hace la pantalla de Ale (5-sep); la cognitivista tira de RAG B. **CORRIGE el punto 2 de `SPEC_PROTECTORAS_ANALISIS.md`**, que proponía una elegibilidad única mezclando los dos marcos con el vocabulario motivacional restringido al módulo. Ya no hay mezcla que restringir. **Y el vocabulario motivacional de Odette (sección 4.2: Possessiva, Predatoria, Epimeletica, Et-Epimeletica, Sillegica, Criptica…) DESAPARECE DE LA FICHA.** Palabras del founder: *"el vocabulario motivacional de Odette desaparece"* · *"en la respuesta cognitivista ok, pero en la ficha no"*. **Vive SOLO en la SALIDA de la vía italiana cognitivista; en la entrada, en ningún idioma.** La ficha recoge únicamente lo que el perro HACE —los predicados de acción visibles que Odette ya lista: PROTEGGERE, NASCONDERE, PRENDERE, PUNTARE, INSEGUIRE, AFFERRARE— sin la etiqueta del sistema. Consecuencia de arquitectura: **la ficha es UNA, igual en los tres idiomas**; la vía solo cambia el motor y el informe. Esto deja la regla del 4-sep intacta sin declarar un tercer canal: Protectoras hereda la estanqueidad que ya existe, y se audita con `scripts/sin-fugas.py` y `sin-fugas-vivo.js` como la relazione. |
| 25-oct-2026 | **UN EMAIL, UN CODIGO, UNA VEZ. PUERTA ABSOLUTA.** Palabras del founder: *"la persona con el mismo mail no lo puede utilizar dos veces. Pon una puerta absoluta porque si no nos arruina"* · *"cada mes vamos a cambiar todos los codigos, menos los codigos del equipo"*. **EL AGUJERO, simulado con el codigo real antes de taparlo:** el mismo email metia PRO15, gastaba los 2.160 creditos, y AL MES SIGUIENTE lo volvia a meter y recibia otros 2.160. Para siempre. Lo unico que lo contenia era un sello por mes natural. Un codigo repartido a diez personas eran diez suscripciones gratis indefinidas. **La causa:** `tipo='abierto'` lo copie del PROINV, que era abierto a proposito para repartirlo; pero *"lo puede canjear cualquiera"* y *"lo puede canjear la misma persona mil veces"* son dos cosas distintas y el codigo las trataba como una. **El cierre:** tabla `invite_redemptions` con `UNIQUE (invite_id, user_id)`. Se registra ANTES de conceder nada y decide Postgres: si ya hay fila, el INSERT revienta y no se concede. **Va en la base y no en un `if` porque un `if` se salta con una carrera de dos canjes a la vez; una UNIQUE no.** Probado contra produccion: 1.º canje concedido, 2.º rechazado, 3.º al mes siguiente rechazado. **HUECO CONOCIDO:** los canjes ANTERIORES al 25-oct no estan registrados —no hay forma de saber que codigo uso cada uno—, asi que quien ya canjeo podria hacerlo una vez mas. Lo cierra la rotacion mensual de codigos, que es de el. |
| 24-oct-2026 | **LO QUE CIERRA LA PUERTA ES QUEDARSE SIN CREDITOS. NADA MAS.** Palabras del founder: *"a todos los que no tenian suscripcion, que no les salte notificacion push ni la obligacion de suscribirse hasta que no se le acaben los tokens"* · *"olvidate de lo del 1 de septiembre que dijimos"* · *"en cuanto se le acaben los tokens, si, y asi se tiene que inscribir, a menos que yo le regale tokens nuevos"*. **SUSTITUYE Y ANULA la linea del 21-oct**, que cortaba por FECHA (plazo de la invitacion agotado) y ademas distinguia por el corte del 1-sep. Las dos cosas se van. **Regla unica: mientras tenga saldo, usa la app y no se le avisa de nada. Al llegar a cero: (a) notificacion push diciendo que contrate, y (b) deja de dar servicio hasta que contrate o hasta que el founder le regale creditos.** No importa cuando se registro, ni si su invitacion caduco, ni si alguna vez tuvo suscripcion. **EXCEPCION, los unicos: Cecilia, Odette, Michele Visone y Teo** (codigos `*-TEAM-*` y sus personales). Nota del 24-oct: los cuatro eslabones de push YA estan — la app registra el token, Firebase esta conectado (proyecto `the-dogs-mind`, APNs `WKNW6S8264`), las credenciales en Railway y la pasada corre cada hora. Lo que falta para que llegue a un movil es el build con el plugin dentro. |
| 13-oct-2026 | **ENTRADA POR VOZ: LAS DOS OPCIONES SIEMPRE, Y LA TRANSCRIPCIÓN NO SE LE ENSEÑA AL USUARIO.** Palabras del founder: *"el coste de respuesta no se refiere a dinero, se refiere al gasto conductual que implica cualquier acción"*. No es comodidad, es acceso: escribir obliga a ponerse gafas de cerca, y con esas gafas no se ve de lejos — *"en vez de hacerte cinco consultas, te hago una"*. Y el momento en que el problema de conducta ocurre (la calle, la correa en una mano) es justo cuando teclear es imposible. **Regla:** lo que pueda ser un botón grande se queda en botón —sirve sin gafas—; **todo lo que sea escribir lleva micrófono**, y micrófono y teclado conviven siempre: elige el usuario. **Y la transcripción NO se muestra para corregir** — una pantalla de "revisa que te hayamos entendido" devuelve el problema a releer con gafas; quien la lee es el motor, no la persona. Detalle, coste medido y lo que falta montar en `SPEC_VOZ.md`. |
| 13-oct-2026 | **EL PLAN DE INTERVENCIÓN PASA A SER UN PLAN VIVO, POR SEMANAS.** Palabras del founder: *"no te da un plan y adiós — es un plan vivo con el que estás interactuando de forma constante"*. 10-12 semanas en vez de FASE 1 / FASE 2; el particular ve una semana cada vez, el profesional sigue viendo el plan entero; el usuario da feedback al cerrar cada semana y ese feedback puede **reescribir la semana siguiente** si él lo acepta. La puerta cuenta **días anotados, no días seguidos**. Diseño completo en `SPEC_PLAN_VIVO.md`, con los números que lo justifican: el récord de días seguidos en toda la historia de la app es **8, de una sola persona**, mientras que **63 casos aparecieron en 2 o más semanas distintas** — la gente aguanta semanas, lo que no hace es venir cada día. |
| 13-oct-2026 | **REGLA DURA: TODO USO TIENE COSTE. Ninguna función puede cobrar 0 créditos, ni una.** Palabras del founder: *"todo uso tiene coste, regla dura a repo"*. Confirma y endurece la línea de ago-2026 que ya decía "ningún uso es gratis": lo que cambia es que deja de ser un principio y pasa a ser una comprobación — **si un endpoint pasa por `usage_log`, su `tokens_charged` tiene que ser > 0**. Si nos cuesta casi nada, se cobra un mínimo simbólico, pero se cobra. Nace de una auditoría del 13-oct sobre `usage_log`: **`/daily-followup/today` llevaba 315 llamadas de 54 personas cobrando 0, con 10,02 € de coste real absorbido**, y `/avatar/report` otras 2. Ninguna de las dos estaba escrita como excepción en ningún sitio: se habían quedado así sin que nadie lo decidiera. **El precio concreto de cada una lo pone el founder**; lo que no admite discusión es que no sea cero. Antes de dar por cerrada cualquier función nueva que llame a una IA, se comprueba que cobra. |
| 19-sep-2026 | **NINGÚN TEXTO GENERADO DERIVA A UN PROFESIONAL EXTERNO.** Palabras del founder: *"la sesión no debe decir que lo hagan con el profesional. Con el disclaimer es suficiente, porque si un profesional usa la app no tiene sentido que le mande a un profesional, y si un particular usa la app es para intentar mejorar por sí mismo; si no le sale bien ya contratará a un profesional"*. El disclaimer del producto, que ya está en pantalla y en el PDF, cubre las limitaciones clínicas — y no se toca. Lo que se quita es la derivación DENTRO del texto. Dos sitios la traían: la relazione cognitivista organizaba el plan en incontri *"guidato da un professionista"*, y Escuela de Cachorros tenía un CIERRE OBLIGATORIO que derivaba, en los tres idiomas. **Excepción que se queda: las prioridades MÉDICAS** (dolor, enfermedad orgánica, signos físicos de la lista de seguridad) siguen yendo al veterinario — eso es medicina, no una derivación comercial. Su frase de cierre, literal: *"En caso de duda habla con Cecilia. En todo caso la app no pretende sustituir el trabajo de un profesional, consulta con ellos en caso necesario."* |
| 19-sep-2026 | **Cecilia va en Escuela de Cachorros, en la consulta ABA y en Adiestramiento. En la vía cognitivista NO.** Palabras del founder: *"cecilia debe estar en cachorros y no en cognitivista"*, *"y en consulta ABA"*, *"y adiestramiento"*. Estaba solo en el flujo ABC y en el seguimiento. En la vía cognitivista no entra **por el canal estanco**: Cecilia explica en lenguaje conductual, así que ponerla ahí sería exactamente la fuga del 4-sep. Por eso su frase de cierre lleva su nombre en cachorros y no en la relazione. |
| 19-sep-2026 | **Un caso guardado se abre con lo que se guardó, nunca con lo que quedó en pantalla.** Palabras del founder: *"tiene que salir, tanto en cognitivista como en todos, estrictamente el plan de intervención diseñado y guardado para siempre"*. Nace de un fallo suyo de verdad: abrió la relazione de Olivia y se encontró el análisis ABA de **Choco**. `openRecord` deducía la postura mirando solo `analysis`, que en un caso cognitivista va vacío a propósito —el texto vive en `plan`—, caía en 'behavioral' y saltaba a la pantalla ABC; y como tampoco había nada con que repintarla, quedaba a la vista el caso anterior. **La postura se pregunta por este orden: `stance` guardado → `case_type` → léxico de `analysis` Y `plan`.** Y no se cae nunca en `s-abc` sin haberla repintado para ESE caso. |
| 15-sep-2026 | **REGLA DURA: nunca dar algo por SOLUCIONADO sin comprobar de verdad que lo está.** Palabras del founder: *"nunca dar una solución como definitiva ni tema solucionado sin comprobar realmente que se ha solucionado de verdad. Esto es un desprestigio para la app si damos soluciones que no lo son"*. Es hermana de la regla del 9-sep (no decir "publicado" sin medir), pero apunta a otra cosa: allí el riesgo era informar mal; aquí es **dar por cerrado un fallo que el usuario sigue sufriendo**, y eso llega al cliente. No basta con que el código sea correcto, ni con que el endpoint conteste bien: hay que **recorrer el camino del usuario que se quejó, tal cual, hasta el final**. Nace del código PROINV: el 14-sep diagnostiqué que el problema era registrarse teniendo ya cuenta, lo arreglé y lo di por resuelto. El problema real era otro — la caja de canjear de Planes se usa SIN sesión y devolvía un 401 con el texto "Token requerido" — y varios miembros del grupo IAA siguieron sin poder entrar un día entero. |
| 14-sep-2026 | **Al leer un saldo de la base de datos, `users.tokens` son TOKENS, no créditos.** Me equivoqué al informar del caso de `psicohuella@outlook.com`: dije "6,60 créditos" cuando 6,60 es la columna `tokens` y por tanto **660 créditos**. La conversión es 1 tk = 100 cr y al usuario solo se le habla de créditos (1-sep). Un análisis cuesta 3 tk = 300 cr. **Cualquier cifra sacada de `users.tokens` se multiplica por 100 antes de decirla en voz alta.** |
| 14-sep-2026 | **La vía cognitivista es para PARTICULARES Y PROFESIONALES.** Palabras del founder: *"la vía cognitivista es tanto particular como profesional"*. La puerta deja de tener cuatro condiciones y pasa a TRES: flag `IT_COGNITIVE` · `lang == 'it'` · `stance == 'cognitive'`. **Sale `account_type`.** Esto NO toca el aislamiento: lo que separa lo cognitivista de lo conductual es el idioma y la vía elegida, nunca el tipo de cuenta — el vocabulario CZ sigue existiendo solo en `it + cognitive`. `scripts/sin-fugas.py` comprobaba que hubiera 4 condiciones y 4 `return False`; ahora comprueba 3. |
| 14-sep-2026 | **REGLA DURA: el Markdown NUNCA puede salir a pantalla.** Palabras del founder: *"el markdown regla dura nunca puede salir"*. Ni `**`, ni `##`, ni `>`, ni `---`, ni tablas en tuberías. Todo texto generado por IA se pinta con `window._mdToHtml()`, nunca con `textContent`. Pasó en la relazione cognitivista: la pantalla nueva la pintaba en crudo y el veterinario italiano veía los asteriscos. **Antes de dar por buena una pantalla que enseñe texto de IA, se mira renderizada, no solo que llegue el texto.** |
| 11-sep-2026 | **Cecilia ENTRA en la quietud, y el reparto es 34 / 33 / 33.** Palabras del founder: *"34 % de las veces sale Cecilia, 33 % Niaz, 33 % Ale"*. Sustituye al 50/50 del 6-sep y al "un tercio cada una" del 8-sep. Su vídeo ya existe: `aigents-cecilia2.mp4`, renderizado en HeyGen el 11-sep tras desbloquearse el render, sin fusta y con el shih tzu. Su botón lleva a **Nueva consulta**, porque es lo que ella dice en voz alta al final. |
| 11-sep-2026 | **LA LISTA NEGRA VA AL REVÉS DE COMO LA TENÍA.** Palabras del founder: *"no hay palabras prohibidas en cognitivismo si no hay traducción a lenguaje cognitivista, y todas las palabras cognitivistas de la RAG B están prohibidas en el análisis ABA"*. Dos cambios: **(1)** en la vía cognitivista un término solo se prohíbe si EXISTE su equivalente CZ; si no lo hay, se usa el término llano antes que mutilar el informe o quedarse vago. Esto corrige la REGOLA ASSOLUTA de `PASADA_2_INFORME`, que vetaba en bloque. **(2)** el veto duro se traslada a la vía ABA: **ningún término cognitivista del corpus de la RAG B puede aparecer en el análisis conductual**, que es el lado del Ébola según la asimetría del 4-sep. |
| 11-sep-2026 | **Odette se cita como fuente en los informes cognitivistas.** La línea 52 de `cognitive_odette.py` prohibía citar CUALQUIER fuente —la puse yo para que no se colara Skinner tras la decisión del 2-sep de quitar los sellos académicos— y de paso silenciaba su propio corpus. Se parte en dos: **nunca** las fuentes del análisis de partida (RAG A, conductual), **sí** el corpus cognitivo que llega en `<retrieved_knowledge>` (RAG B). Dato comprobado: su nombre NO se pierde al indexar, viaja en el `filename` (`rag.py:46`), que es de donde sale la cita. |
| 9-sep-2026 | **Un dato sobre publicar/subir solo se da si se puede MEDIR al 99 %.** *"Nunca me des un dato como que has publicado sin poder medir al 99 % que es así"*. Regla dura; el cómo está abajo, en Reglas duras de trabajo. |
| 9-sep-2026 | **Ale sale ENTERA, con su perra.** Era la única de las cuatro pantallas de Aigent que seguía con el recorte compartido (`object-fit: cover` anclado arriba): su vídeo es 9:16 y por abajo se comía justo a la perra. Founder: *"retrásala más como hiciste con Niaz para que se vea la perra"*. Es la misma regla del 30-ago —los vídeos salen enteros—, que a Ale no se le había aplicado. Sus controles, al contrario que en Cecilia y Niaz, van a la esquina de la pantalla y no pegados al vídeo: la imagen es estrecha y ella está centrada, así que pegados le caen en la cara. |
| 9-sep-2026 | **El subtítulo de Ale se traduce.** `al_script` no existía en NINGÚN diccionario —ni en español—, así que el texto caía siempre al literal castellano de la función y el italiano y el inglés veían español bajo botones traducidos. Founder: *"Ale en la versión en italiano los subtítulos están en español"*. |
| 9-sep-2026 | **El inicio TAPADO no cuenta para la quietud.** El vídeo de bienvenida (`#intro-overlay`) es un fixed a pantalla completa por ENCIMA de todo; por debajo la app entraba sola al inicio y el vigilante contaba, así que Niaz 2 saltaba detrás del vídeo y el usuario se la encontraba de frente al quitarse el overlay. Founder: *"después del vídeo inicial sin pasar por splash aparece Niaz 2"*. Ahora `quietudTapada()` lo bloquea y la GRACIA de arranque se cuenta desde que el vídeo termina, no desde que carga la página. |
| 8-sep-2026 | **El silencio de la quietud CADUCA A LOS 5 DÍAS y el botón pasa de "no volver a mostrar" a "no mostrar".** Founder: *"tiene marcha atrás, y de todas maneras cada 5 días vuelve"*. Antes era definitivo y no había NINGÚN sitio en la app que borrara la llave: quien lo pulsaba no volvía a ver esa pantalla jamás en ese dispositivo. Ahora la llave guarda la FECHA, no un `1`. |
| 8-sep-2026 | **Quietud a TRES: Niaz 2, Ale y Cecilia, un tercio cada una.** Sustituye al 50/50 del 6-sep. Cecilia entra con un vídeo NUEVO: **sin fusta** y con el **shih tzu** que sale con ella en Los Aigents, en una mano. Su guion lo escribió el founder y va literal (ver `PENDIENTES.md`); termina en *"Entra en nueva consulta y compruébalo"*, así que su botón lleva a Nueva consulta. |
| 8-sep-2026 | **Cecilia no entra en el sorteo hasta que exista su vídeo.** Mismo criterio que se aplicó a Ale: nadie puede ver una pantalla en negro. Mientras no esté el fichero, el reparto se queda como está y Cecilia no se añade a la lista. |
| 7-sep-2026 | **RED PROFESIONAL — quién paga qué: el profesional paga una LICENCIA, cada cliente paga SU suscripción.** Palabras del founder: *"lo más sencillo es que el profesional pague una licencia y los usuarios una suscripción y se genere una estructura"*. **No hay bolsa de créditos común**: la licencia da la red y el centro de control, no créditos para terceros. Esto descarta reutilizar la bolsa de `Corporate` tal cual. Diseño en `SPEC_RED_PROFESIONAL.md`. |
| 7-sep-2026 | **La red profesional se monta sobre CONSENTIMIENTO del cliente, revocable.** El cliente mete el código del profesional y acepta compartir los datos de su perro. Sin ese registro no se abre ni un dato. Los 47 filtros por "el usuario que pregunta" NO se tocan: se añade una segunda vía explícita que solo abre lo consentido. |
| 7-sep-2026 | **`rinforzo` SÍ se puede usar en la vía cognitivista.** *"Los cognitivistas también hablan de rinforzo"* — no es vocabulario exclusivo del marco conductual. Sale de la lista negra y de los dos prompts. Estaba prohibida, sobrevivía a los tres intentos y obligaba a entregar el informe con un aviso de resto. |
| 6-sep-2026 | **La pasada 1 de la vía cognitivista SIGUE SIENDO EL ANÁLISIS ABA OCULTO.** Palabras del founder: *"la vía cognitivista tiene un análisis ABA oculto para no acabar hablando sin sentido. Luego de centrar el caso lo llevamos a la RAG B para optimizarlo de manera cognitiva"*. **Corrige la línea del 4-sep** que decía que la pasada 1 pasaba a ser una extracción de hechos sin vocabulario: no. El ABA es el piso clínico y se queda. Lo que cambia es lo de arriba: la estructura de Odette. |
| 6-sep-2026 | **PUERTA DE UNA SOLA VÍA.** No puede ENTRAR nada ABA al informe que ve el veterinario, y —*"más importante aún"*— no puede SALIR nada cognitivista hacia lo conductual. Lo primero lo audita la lista negra sobre la salida; lo segundo, `scripts/sin-fugas.py` (estático) y `scripts/sin-fugas-vivo.js` (los tres idiomas × las dos vías, leyendo solo texto visible). |
| 6-sep-2026 | **SE MONTA la anamnesis y el informe cognitivistas de Odette, en build.** Con *"extrema cautela, iteración y triple comprobación"* (palabras del founder) para que **nunca** haya fuga cognitivista hacia la parte conductual. Diseño elegido: **vía separada, no compartida** — pantalla propia, endpoint propio, esquema propio y prompts propios. La vía conductual (es · en · it) no se toca ni una línea. Detalle en `SPEC_ANAMNESIS_COGNITIVISTA.md`. |
| 6-sep-2026 | **La anamnesis cognitivista SUSTITUYE, no convive.** En `stance='cognitive'` se usa SOLO el formulario de Odette; el ABC no aparece. Es lo que pide el motor nuevo (pasada 1 = hechos observables, no ABC) y además es el aislamiento más fuerte: dos formularios que no comparten campos no pueden filtrarse el uno al otro. |
| 6-sep-2026 | **`Skip intro` y `Don't show me again` se quedan en INGLÉS en los tres idiomas.** Es deliberado, no un olvido de traducción: los diccionarios `es`, `en` e `it` llevan el mismo texto inglés a propósito (mismo criterio que el "Welcome" del saludo). **No traducirlos.** Salen así en Niaz 2 y en Ale. |
| 6-sep-2026 | **Quietud: 4 s SIEMPRE**, también a partir del segundo uso. Corrige la línea del 5-sep que ponía 8 s para los usos posteriores. |
| 6-sep-2026 | **Ale y Niaz 2 al 50 % cada uno, "de momento".** Provisional: sustituye al reparto 10/90 del 5-sep mientras se ve cómo funciona Ale. |
| 5-sep-2026 | ~~**Ale en la quietud del inicio, 10 % de las veces**~~ *(sustituido el 6-sep por el 50/50)* (Niaz 2 se queda con el 90 %). Sorteo aleatorio por tramos: puede tocar a la primera. Misma estructura que Niaz 2. Su pantalla lleva a dos botones: **"Buscar rutas con mi perro"** (paseos) y **"Problema de comportamiento"**, que va a la anamnesis; en italiano esa misma pantalla ya ofrece elegir ABA o Cognitivista. Textos en español, inglés e italiano. |
| 4-sep-2026 | **Vía cognitivista: análisis funcional INTERNO, nunca visible.** El informe sale con la estructura de Odette y por debajo va el análisis ABA, que nunca se enseña. Motivo del founder: *"con tanta prosa es peligrosa porque le falta estructura medible y método científico y está llena de constructos"*. **Solo en la parte italiana cognitivista.** *(La parte de esta línea que decía "extrae hechos observables sin una sola palabra funcional" queda corregida por la decisión del 6-sep: la pasada 1 es el análisis ABA, no una extracción de hechos.)* |
| 4-sep-2026 | **El prompt clínico conductual se queda como está.** Menciona "cognitive-ethological frameworks" entre sus marcos; se propuso quitarlo y el founder dijo que no. No tocarlo. |
| 4-sep-2026 | **ASIMETRÍA: que salga algo conductual a lo cognitivista es un resfriado; que salga algo COGNITIVISTA y contamine lo ABA conductual es el Ébola.** Palabras del founder. La vía conductual —es, en, it— es el producto principal y no puede llevar ni una palabra de zooantropología. Ante cualquier duda, se cierra hacia el lado conductual. |
| 4-sep-2026 | **`IT_ZOO_VENEER` APAGADO.** Metía una segunda pasada zooantropológica ENCIMA del análisis y el plan CONDUCTUALES del profesional italiano. Estaba a `true` en Railway (el código lo trae apagado por defecto). No volver a encenderlo. |
| 4-sep-2026 | **Estanqueidad cognitivista: hay que cerrar Nueva consulta (problema de comportamiento) y Seguimiento del caso.** Hoy solo `clinical_ai` e `intervention_ai` comprueban la puerta; los otros once servicios que generan texto con IA no, así que le sirven vocabulario conductual al veterinario italiano que eligió cognitivista. |
| 4-sep-2026 | **La vía COGNITIVISTA es ESTANCA.** Nunca, bajo ningún motivo, puede contaminar ni filtrarse a la vía ABA conductual, ni a la versión en español, ni a la inglesa. Solo existe en italiano y solo con `stance='cognitive'`. Cualquier cambio cognitivista se comprueba además en las otras tres para verificar que NO se ha movido nada. |
| 4-sep-2026 | **El negocio está en la consulta.** Los paseos y lo demás son reclamo. Ante la duda entre servicio y coste, gana el servicio: los rasgos del camino (agua, bosque, miradores) se recuperan pagando Google. |
| 4-sep-2026 | **Código `PROINV-A04748`: abierto.** Lo usa cualquiera que lo tenga, no se gasta, y da un mes de plan Medio con cuenta profesional. |
| 3-sep-2026 | **Se acabó la Membresía Profesional de 19,99 €/año.** El acceso profesional lo da ahora una suscripción **Medio o superior**; la Básica NO. **Los 137 profesionales actuales CONSERVAN el acceso** (16 pagaron la membresía): no se degrada a nadie. Cuando se les acaben los créditos tendrán que contratar suscripción, como todo el mundo. |
| 5-sep-2026 | ~~**Quietud: 4 s el PRIMER uso, 8 s a partir de entonces.**~~ *(sustituido el 6-sep por 4 s siempre)*. La GRACIA de arranque es otra guarda distinta y se queda en 4. |
| 4-sep-2026 | **Quietud en el inicio: SIEMPRE sale, no es una tirada.** No es una tirada (antes 20 %, y en la práctica no salía nunca). **Nunca en los primeros 8 s de app viva**: con sesión la app entra directa al inicio y a los 2 s secuestraba la pantalla antes de que el usuario viera nada. Y **no depende de cómo se llegue al inicio**: se vigila la pantalla activa, no la navegación. Medido: splash 0,06 s → inicio 0,27 s → Niaz 2 a los 8,27 s. |
| 2-sep-2026 | **Vía cognitivista italiana: sin sellos académicos.** El bloque "Analisi basata su" (Skinner, Pavlov, revistas de ABA) es conductista y contradice el enfoque. Solo se ve en Analisi ABA. |
| 2-sep-2026 | **Paseo: 25 créditos** (antes 10). Con Google Maps un paseo cuesta 0,0478 € (1 geocoding + 1 places + 3 routes); a 10 créditos se perdía dinero en Max y no cubría en Pro. A 25 el margen es +0,06 € en Básico y +0,03 € en Max. |
| 2-sep-2026 | **Mapas: SIEMPRE Google Maps, sin excepción ni respaldo. OpenStreetMap ANULADO** — fuera Overpass, OSRM, Nominatim y Leaflet. La clave y la facturación están pagadas. *Me lo dijo, dije que ok y no lo escribí; al día siguiente verifiqué y estuve a punto de publicar sobre OSM.* |
| 1-sep-2026 | **Planes: precios fijos** 5 / 12 / 22 / 75 €. Solo varía el **crédito suelto**: un 20 % más caro que el crédito del plan que tiene cada uno, para que compense subir de plan. |
| 1-sep-2026 | Quien amplía suscripción teniendo saldo, **conserva los créditos**: se suman a los nuevos. |
| 1-sep-2026 | Se pueden comprar packs **sin cambiar de plan**. |
| 1-sep-2026 | **Los créditos van por delante de los paseos** en prioridad. |
| 1-sep-2026 | Al usuario **solo se le habla de créditos**. "Token" no existe de cara afuera (dentro sí: 1 token = 100 créditos). |
| 1-sep-2026 | **Ningún build se envía ni se publica sin su OK explícito**, y antes de enseñárselo lo compruebo yo paso a paso. |
| ago-2026 | **Stripe no puede aparecer en la app.** Web sí; nativo va por IAP/RevenueCat. |
| ago-2026 | **No subir un AAB/IPA encima** de otro que esté en revisión. |
| ago-2026 | **Ningún uso es gratis.** Toda función cobra créditos aunque nos cueste ~0. |

---

## Reglas duras de trabajo

- **NUNCA decir "está publicado" / "está subido" / "está hecho" sin haberlo
  MEDIDO al 99 %.** Founder, 9-sep-2026: *"nunca me des un dato como que has
  publicado sin poder medir al 99 % que es así"*.
  Medir no es que el comando saliera con código 0, ni que el script imprimiera
  un "ok", ni acordarme de haberlo hecho. Es **preguntarle al sitio que manda y
  leer la respuesta**:
  · Play → `tracks().list` y ver `status: completed` con el versionCode.
  · TestFlight → `GET /v1/betaGroups/$GI/builds` y ver el build en la lista.
  · App Store → el `processingState` del build, no el "UPLOAD SUCCEEDED".
  · Un arreglo en la app → abrir el índice DENTRO del IPA, no el del repositorio.
  Si no puedo medirlo, se dice **"lo he lanzado y no lo he podido comprobar"**,
  con esas palabras. Un "no lo sé" vale; un dato cómodo que luego se cae, no.
  Esta regla es la que faltaba detrás de los tres fallos de la semana: el muro
  de pago (6-sep), la quietud (8-sep) y los builds que no estaban en TestFlight
  (43-52). En los tres afirmé sobre lo que creía, no sobre lo que había mirado.

- **Cuando el founder habla, habla SIEMPRE de la app**, no de la web. La web
  la actualizo yo por mi cuenta como consecuencia de los cambios de la app.
  Si reporta un fallo, es del iPhone salvo que diga "web" explícitamente.
- Pruebo en el navegador porque ejecuta el MISMO código que va dentro del
  binario y tarda segundos en vez de una compilación. Pero lo que se arregla
  es la app.

- **SUBIR UN BUILD NO LO PONE EN TESTFLIGHT. Hay que ASIGNARLO AL GRUPO.**
  `altool --upload-app` lo sube y el envío a revisión lo manda a la App Store,
  pero TestFlight solo enseña los builds asignados a un grupo de pruebas. Sin
  ese paso el founder se queda congelado en el último que sí lo tuvo.
  Pasó de verdad: el grupo `Internal` tenía los builds **1 al 42 y ninguno más**,
  así que desde el 31-ago hasta el 9-sep él probaba la 1.0.10 mientras yo
  publicaba la 1.0.14, 1.0.15 y 1.0.16. De ahí salieron DOS cacerías de fallos
  inexistentes: el muro de pago vacío (6-sep) y "Niaz 2 no sale" (8-sep).
  **Después de cada `altool`, añadir el build al grupo:**

      GI=3d98316a-77f2-49e4-81d3-9771243f6d12   # grupo Internal
      POST /v1/betaGroups/$GI/relationships/builds
           {"data":[{"type":"builds","id":"<id del build>"}]}

  Y comprobarlo con `GET /v1/betaGroups/$GI/builds`.
- **PRIMERA PREGUNTA ANTE UN FALLO DEL MÓVIL, Y SE LE PREGUNTA A ÉL: ¿qué
  versión pone TestFlight?** No vale comprobarlo contra el repositorio ni contra
  el simulador: eso demuestra que el código puede funcionar, no que el suyo
  funcione. Es UNA pregunta y se hace ANTES de investigar nada.
  Pasó dos veces la misma semana. El 6-sep el muro de pago "volvía" a salir
  vacío: tenía la 1.0.12, anterior al arreglo. El 8-sep no le salían Niaz 2 ni
  Ale: tenía la **1.0.10 (build 42) del 31-ago**, diez builds atrás, donde la
  pantalla de Ale y el vigilante de la quietud sencillamente NO EXISTEN. En los
  dos casos perseguí un fallo que no existía. Sus palabras: *"no sé qué iPhone
  tienes tú porque a mí no me salen"*.
- **(regla anterior, que se queda)**
  El repositorio no es lo que él está usando. **TestFlight no se actualiza solo**,
  así que puede estar mirando un binario de hace días mientras yo verifico el
  código de hoy y digo que funciona. Se comprueba en qué build entró el arreglo
  (`git log -S"<línea>"`) y se compara con la fecha de subida del binario que él
  tiene. Nace del 6-sep-2026: el muro de pago "volvía" a salir vacío; el arreglo
  entró el 1-sep a las 17:41 y su 1.0.12 se había subido a las 08:55 de esa misma
  mañana. Diagnosticar contra el repositorio habría dado "no puede pasar".
- **Un texto nuevo se añade a los TRES diccionarios, y se audita.** `_i18nText`
  y `data-i18n` caen a un literal castellano cuando la clave no existe, y no
  avisan de nada: el inglés y el italiano se quedan en español sin que se note
  al probar en español. Así llevaban meses el subtítulo de Ale y los 20 errores
  del formulario de cachorro (los dos, 9-sep-2026). La auditoría es cruzar las
  claves de `_i18nText('…')` y `data-i18n` con los tres diccionarios de
  `TRANSLATIONS`; el 9-sep quedó en 987 usadas y 0 huecos. Ojo con dos trampas:
  una clave que sirva a la vez a un `data-i18n` y a JS con datos dentro (hay que
  partirla, o `applyLang` borra el dato), y una clave pedida desde dos sitios
  con literales distintos.
- **Verificar antes de afirmar.** Abrir el contenido real, no el envoltorio.
  Etiquetar lo que es deducción y no comprobación. Un "no lo sé" vale; una
  afirmación cómoda que luego se cae, no.
- **Probar por donde lo usa el usuario**, no barriendo lo que espero encontrar.
  Un grep de mi hipótesis confirma mi hipótesis, no la realidad.
- **Al tocar un valor compartido, listar quién lo lee** antes de darlo por bueno.
- **`netlify deploy` SIEMPRE** con `--site=152389f9-0282-46b5-a929-db9f9b142912`.
- **No inventar copy público.** Lo escribe el founder.
- **No quitar nada sin OK** para ese elemento concreto.
- Si algo depende de él: cortar el discurso, decir solo su paso, dar link
  comprobado y hacer el seguimiento yo por API.
- **PUERTA DE ENVÍO — no es opcional.** Antes de pedirle el OK para subir a
  cualquier tienda: `scripts/listo-para-enviar.sh comprobar`. Se niega si el
  frontend que va dentro del binario no es EXACTAMENTE el que registré como
  verificado, o si las dos tiendas llevan cosas distintas. Verificar y luego
  recompilar invalida la verificación: hay que repetirla sobre el binario
  nuevo y volver a registrarla con `registrar "prueba"…`.
  Nace del 4-sep-2026: verifiqué `2728e243`, recompilé a `2938b371` y le pedí
  permiso para enviar ése. *"¿Para qué me preguntas si lo envías cuando sabes
  que no debes?"* Saltársela exige que él lo pida explícitamente.

---

## Cómo se publica

`scripts/publicar.sh "mensaje"` — comprueba, despliega backend (espera HTTP 200)
y web (espera a que la CDN sirva el service worker nuevo). **Ojo:** solo entra en
la rama de backend si hay cambios sin commitear en `app/`; si ya se hizo commit
antes, hay que hacer `git push` a mano.

`scripts/compilar-apps.sh 1.0.X` — compila las dos tiendas y **se niega a seguir
si los frontends difieren**. Pide el número de build a Apple, no al fichero local
(contar en local repite número y Apple lo rechaza con ITMS-90062).

**Google Play va por API, con una credencial que NO está en el repositorio**
(`~/Desktop/PLAY-STORE-subir/CREDENCIAL-REVENUECAT.json`, cuenta
`tdm-play-billing@…`). El camino entero y la trampa —`status:'draft'` sube sin
publicar, `'completed'` publica— están en `PENDIENTES.md`. El 9-sep-2026 estuve
media hora buscándolo porque no lo había escrito en ninguna parte y el founder
tuvo que decirme que lo subía yo: *"a PLAY supuestamente lo subiste siempre tú"*.

Apple **no deja crear una versión nueva** mientras otra está pendiente o en
revisión: devuelve 409 *"You cannot create a new version of the App in the
current state"*. Subir el binario sí se puede siempre.

Un **502 a los ~24 s justo después de un despliegue** es el contenedor
reiniciándose, no el código. Repetir con el servidor estable.

---

## Arquitectura, lo mínimo

- `frontend/` es la fuente única: la web y las dos apps salen de ahí.
  **Capacitor mete el frontend en el binario al compilar**, así que un deploy web
  NO llega a las apps instaladas.
- El backend sí llega a todos a la vez sin pasar por tiendas.
- Service worker: el HTML va a red primero, los assets propios a caché primero →
  **al cambiar un `.js` hay que subir `CACHE_NAME`** en `frontend/service-worker.js`.
- Los tres endpoints que generan con IA (`/analysis`, `/training-analysis`,
  `/intervention`) mandan latidos si tardan más de 20 s — ver
  `app/core/latidos.py`. `/analysis/video` todavía no.

---

## Dónde está lo demás

- `PENDIENTES.md` — estado de las tres ramas y lista viva de lo que falta.
- `ONBOARDING.md` — contexto largo del producto.
- `APPSTORE_*.md` — todo lo de la App Store.
- `DESIGN-LOCK.md`, `CONTRASTE_VIBRANT_*.md` — identidad visual.

## PUERTA DURA DE LA VIA COGNITIVISTA (founder, 9-dic-2026)

> "La cognitivista esta exclusivamente atada al idioma italiano. No puede estar
> presente en ningun otro idioma." · Español e ingles: SOLO conductual (ABA).
> Italiano: ABA y cognitivista.

NO es una regla de pantalla. El cierre vive en `window._tdmStance`, definido con
`Object.defineProperty` en el primer `<script>` del `index.html`, y cierra DOS
veces: al escribir y al leer. Mas una regla CSS (`html:not([lang="it"])`) que no
deja pintar el selector ni las pantallas cognitivistas aunque no corra JS.
FALLA CERRADA: si el idioma no se puede determinar, conductual.

Antes de esto la puerta era de UI y habia un agujero real: al abrir un caso
archivado el enfoque se reconstruia desde el caso (`p.anamnesis.stance`, y un
regex sobre el texto) SIN mirar el idioma. Un caso cognitivista abierto en
español ponia la app en cognitivista.

Se comprueba desde la consola con `window._tdmAuditarPuerta()`.

## EL NAVEGADOR NO TRADUCE LA APP (founder, 9-dic-2026)

`<html translate="no" class="notranslate">` + `<meta name="google" content="notranslate">`.
Chrome veia la pagina declarada en italiano, ofrecia traducirla y servia la
version italiana pasada por su traductor en vez de la española: "Home" salia
como "Casa". La app trae sus tres idiomas escritos a mano.

## EL IDIOMA DEL SPLASH ENTRA (founder, 9-dic-2026)

ES/EN/IT no solo pintan: llaman a `splashIdioma()`, que fija el idioma y entra
en la portada. "Cuando entro, decir italiano, español, inglés, y directamente."


| 13-dic-2026 (2) | Protectoras, recorrido en italiano | Lo que se arma en JS no pasa por el diccionario de nodos: aviso de campos sin contestar, resumen del contexto y resultado del match traducidos aparte (`window.rfT` + tabla `PARES` de sustitución por trozos dentro de `traducirFrases`). Arreglado del informe del agente: tarjetas de adoptante vacías (el registro de búsquedas compartía la llave `rf_adoptantes`, ahora `rf_adopt_busquedas` y `pzGuardados()` filtra lo que no tiene `id`), el nombre vuelve al cargar un adoptante guardado, el código del perro viaja de Riabilitazione a la anamnesis (`raAbrir(codigo)` + `window._rfPerroElegido`), la lista de casos de Educazione se repinta al volver (`window.edRepintar`), el porcentaje «Test in corso» se recalcula al marcar cada prueba. Contraste: el normalizador dejaba el botón principal con texto papel sobre superficie (1.79); ahora le devuelve el cian. MEDIDO en beta: 1.170 textos en las 11 pantallas, 0 fallos de contraste; 0 restos en castellano en el match. |

| 13-dic-2026 (3) | Atrás, scroll y Michele | **Botón «← Indietro / Atrás / Back»** en todas las pantallas del módulo menos la portada: va DENTRO de la pantalla (`position:sticky`, no fijo a la ventana, que en pantallas anchas se salía por la izquierda —*"el dietro sale cortado"*—) y tira de una pila propia `window._rfPila` que llena el envoltorio de `goTo`. **La portada no se podía bajar**: `s-protectoras` tenía `overflow:hidden` con 822 px de alto y la cuarta tarjeta acababa en 839, así que era inalcanzable; ahora las pantallas del módulo llevan `overflow-y:auto` y la portada está apretada (titular 40 px, tarjetas 18/22) para entrar entera: última tarjeta en 712 de 822. **Michele Visone entra en «Quién firma el método»** de `/profesionales`, `/en/professionals` y `/it/professionisti`, desde `beta-cta.js` tras hidratar, con su línea: *"Aporta sus más de 30 años de experiencia en gestión de protectoras de animales · canili"*. |

| 13-dic-2026 (4) | La beta = BeVirtual + Canile, y nada más | Founder: *"esta Beta solo tiene las funciones de Bevirtual + Canile protectoras"* · *"no puede quedar ni un solo botón antiguo ni función antigua"*. En `beta.html` (detectado por ruta o por el host `beta.`) la clase `zona-prot` se queda puesta SIEMPRE —un MutationObserver la repone, porque la app se la quitaba al salir del módulo—, así que la barra de la app (`.dmw-nav`, `.dmw-saldo`, `.dmw-bar2`, `.bottom-nav`) está apagada en TODAS las pantallas y arriba solo queda la cabecera de BeVirtual. **Perfil del canile**: fila `.rf-top` en la columna del contenido (112→1328 a 1440) con «← Indietro» a la izquierda y, a la derecha, el logo de ejemplo en SVG + «Canile Mozzarella / PROFILO DEL CANILE» + el botón **«Banca dati canina»** (ES «Base de datos canina», EN «Dog database»), que lleva a `s-refugio-perros`, la lista de fichas con foto. El nombre sale de `localStorage['rf_protectora']`; el logo es un ejemplo y se cambia por el suyo. **Google Play junto a App Store**: en la cabecera del módulo y en el home de la beta (`beta-cta.js`), enlazando `play.google.com/store/apps/details?id=net.thedogsmind.app`. Dentro del módulo queda UNA sola flecha de atrás: `.ct-back` se apaga. |

| 13-dic-2026 (5) | Barrido de cuatro agentes sobre la beta | Medido por agentes en la beta desplegada, a 1440, 1900 y 1280: **60 pantallas** recorridas, ~4.000 elementos por tamaño, **126 clicables** del módulo listados y **85 pulsados de verdad**, y las 12 landings. Arreglado de ese barrido: la flecha redonda de la portada llevaba a `s-consult-type` (fuera del canile) → `.ct-back` apagada dentro del módulo; **«Chiedi a Cecilia» echaba a `s-login`** en mitad del recorrido → en la beta se vuelve a la pantalla de la que se salió; «Orso Mastín» se colaba en castellano en el panel de perros → a `PARES`; los radios ocultos de las píldoras medían 1440 px cada uno y estiraban `s-ficha-refugio` a 2593 y `s-refugio-anamnesis` a 2291 → **0 desbordes**; la cabecera `.tc-header` se encogía a 170 px a 1900 con el titular en 54 → **header 1900, título 1784**; cuatro enlaces del texto italiano caían en `/particulares#…` → a `/it/famiglie` y `/it/professionisti`. **Queda abierto**: las 17 tarjetas de caso de Educazione no responden sin sesión, «Vedi evoluzione» no hace nada sin datos, `/familias` no existe (la española es `/particulares`), dos fuentes woff2 dan 404 en las tres páginas de profesionales y React #418 sigue saliendo en las páginas ES y EN (no en las IT). |

| 13-dic-2026 (6) | Informe de calidad UI/UX y arreglos | Un agente de calidad recorrió las 11 pantallas a 1280, 1440 y 1900 (42 clicables pulsados). **Arreglado y medido en la beta servida**: la cabecera de BeVirtual **solo salía con sesión iniciada** —`ponerHome()` exigía `.dmw-bar-in`, que la app no monta sin token— y ahora se crea sola; el título iba en x=32 mientras la cabecera iba en x=112 (1440) y x=342 (1900) → todo el módulo comparte ya la columna de 1216 (medido: **xTítulo = xCabecera = 112 en las 11 pantallas**); la fila de «Indietro» y el perfil era transparente y el texto pasaba por detrás → banda sólida; **la ficha del adoptante no se pintaba** si se entraba por atrás o por `goTo` (0 campos, y el buscador reclamaba todo) → se pinta siempre, 38 preguntas, «Dimensione dell'abitazione» incluida; la opción marcada era un velo del 20 % → **cian sólido con texto papel**; verde #7eb86a y ámbar #e0b84a/#e4c89a fuera de paleta → **0 restos**; el panel de perros era translúcido con desenfoque → papel sólido y se cierra con Escape o pulsando fuera; las dianas de la cabecera medían 17-39 px → **0 por debajo de 44**; los 17 temas de Educazione llegaban al 35 % de opacidad → 62 %; «giorno 1 **de** 8» → «di». **Founder, 13-dic**: *"aunque falte alguna respuesta no pasa nada, tiene que ser operativo"* → **la búsqueda de adoptante NO se bloquea nunca**; lo que falte se marca con punto cian en el formulario y se avisa encima del resultado. Probado con 36 preguntas sin contestar: el resultado sale igual. |
