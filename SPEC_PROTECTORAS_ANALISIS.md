# Protectoras — análisis de los documentos de Odette

**Leídos enteros el 11-nov-2026**: 14 folios en 4 documentos. (Llegó un quinto
PDF colado por error, ajeno a la propuesta; descartado a indicación del founder
y no se archiva.)

---

## 1. QUÉ HAY, EN UNA TABLA

Odette Abramovich propone **un sistema de tres capas**, no tres documentos
sueltos:

| capa | documento | qué hace |
|---|---|---|
| 1 | Scheda d'Ingresso | captura rápida al entrar el perro. Secciones A-H + K |
| 2 | **Scheda IDA** (Índice de Adoptabilidad) | el núcleo. 10 parámetros 0-5 + sociabilidad + emoción + pruebas opcionales + eventos críticos |
| 3 | Scheda Adottante + Matching | perfil de la familia y motor de cruce a 4 niveles |

Y encima de las tres, una **línea de tiempo**: ingreso → IDA periódicas →
adopción → seguimiento a 72 h, 7 d, 30 d y 90 d.

### Las cuatro piezas de diseño que son buenas de verdad

| pieza | por qué importa |
|---|---|
| **Anclas descriptivas 0-5** | cada nivel tiene una descripción observable ("0 — Isolamento/Freezing", "3 — Ricerca di contatto moderata"). El evaluador no puntúa a ojo: elige la frase que ve |
| **Regla de No-Mediación** | un evento crítico (mordedura, custodia de recursos, fuga) **no se promedia**. Dispara una alerta aparte: "Perfil favorable con elemento crítico a profundizar" |
| **Índice de Confianza** | la valoración vale según cuántas observaciones, contextos y evaluadores la respaldan |
| **Sociabilidad partida** | 3.1 con personas y 3.2 con perros se miden por separado. Un perro puede ser excelente con gente y conflictivo con perros |

---

## 2. LA PREGUNTA DEL FOUNDER: ¿ES EXCESIVAMENTE COGNITIVISTA?

**Respuesta corta: no, salvo en una sección concreta. Y Odette lo diseñó así a
propósito.**

Lo dice ella misma en la propuesta arquitectónica, punto 2:

> *"Estandarización de Términos: Se utilizan términos compatibles para mantener
> plena compatibilidad entre el enfoque cognitivo-relacional y conductual."*

Medido párrafo a párrafo:

| sección | marco | veredicto |
|---|---|---|
| Scheda d'Ingresso entera | observación de conducta | **conductual**, cualquier analista la firma |
| Los 10 parámetros IDA (anclas 0-5) | descripciones de lo que el perro HACE | **conductual** |
| Sección 3, sociabilidad | catálogo de respuestas observables | **conductual** |
| Sección 5, pruebas situacionales | pruebas de estímulo-respuesta | **conductual puro** |
| Sección 6, eventos críticos | registro de hechos | **conductual** |
| Scheda Adottante y matching | variables de contexto | **neutro** |
| **Sección 4.2 — Mapa de Sistemas Motivacionales** | **17 sistemas: Possessiva, Predatoria, Epimeletica, Et-Epimeletica, Sillegica, Criptica…** | **COGNITIVISTA PURO** (zooantropología de Natoli / Marchesini) |

**El 4.2 es el único trozo cognitivista, y tiene un atenuante importante:**
Odette no pide clasificar al perro en un sistema motivacional por intuición;
pide marcar la casilla *"basandosi sui predicati d'azione visibili"* — y lista
los predicados: PROTEGGERE, NASCONDERE, PRENDERE, PUNTARE, INSEGUIRE,
AFFERRARE. **Son verbos observables.** El andamiaje es cognitivista; el dato
que se recoge, no.

### LO QUE ESTO SIGNIFICA PARA LA REGLA DEL CANAL ESTANCO

La decisión del 4-sep dice que lo cognitivista no puede contaminar la vía ABA
conductual. Esto NO lo incumple, por una razón de arquitectura:

**Protectoras es un módulo NUEVO, con pantallas propias, prompts propios y
salida propia.** No es la consulta ABA ni la relazione de Odette. Es un tercer
canal, y puede ser estanco igual que los otros dos.

**Pero hay que decidirlo explícitamente y hay una línea que no se cruza:** el
vocabulario del 4.2 (Epimeletica, Sillegica, Criptica…) **no puede aparecer en
ninguna salida de la vía conductual**, ni en español, ni en inglés, ni en el
ABA italiano. Si la elegibilidad se construye como una sola, ese vocabulario
vive SOLO dentro del módulo Protectoras y se audita con `sin-fugas` igual que
se auditó la relazione.

**Conclusión operativa: una sola elegibilidad, sí. Con el 4.2 marcado como
zona de vocabulario restringido.**

---

## 3. DÓNDE ESTÁ EL QUID

El quid no es cognitivismo contra conductismo. Es esto:

> **La propuesta de Odette es un sistema de MEDIR y CLASIFICAR. Dogs Mind es un
> sistema de INTERVENIR. Lo que falta en sus documentos es exactamente lo que
> esta app ya sabe hacer.**

Las tres schede producen: un número, un perfil, un matching y un semáforo. En
ningún punto producen **qué hay que trabajar con ese perro para que sea más
adoptable**.

Eso es el añadido, y no es un añadido cosmético: es el 50 % del valor.

| lo que hay | lo que falta |
|---|---|
| IDA = 2 en Tolerancia a la Frustración | plan para subirlo a 3 en seis semanas |
| Evento crítico: custodia de recursos | protocolo de intercambio, con criterio de cierre |
| Red Flag con niños pequeños | qué habría que lograr para que deje de serlo |

---

## 4. DÓNDE PUEDE ESTAR EL FALLO — Y HAY UNO GRANDE

### 4.1 ⚠️ LA VALIDEZ PREDICTIVA. Esto es lo serio.

Hay literatura publicada, y es incómoda: **las evaluaciones de conducta en
protectora predicen mal el comportamiento posterior en el hogar.**

Patronek y Bradley (2016), *"No better than flipping a coin"*: en su
simulación, un test con sensibilidad y especificidad muy buenas tendría un
valor predictivo positivo de **alrededor del 50 %** para conducta amenazante o
mordedura tras la adopción. Con las tasas representativas de los tests
actuales, estimaron que **~88 % de los perros que suspenden serían falsos
positivos**, y el valor predictivo caería al **12 %**. Su revisión de 2019
concluye que, sin fiabilidad ni validez establecidas, estos tests no deberían
usarse para decidir el futuro de un perro.

La ASPCA, en su postura oficial, lo dice más suave pero en la misma dirección:
se desconoce si alguna fuente de información predice mejor que otra la conducta
futura en el hogar.

**Salvedad honesta:** casi todas esas fuentes son del National Canine Research
Council, que está vinculado a los propios autores, y las cifras salen de una
simulación, no de una medición directa. No es una verdad cerrada. Pero es la
objeción científica principal que nos van a hacer, y hay que construir sabiendo
que existe.

**Qué implica para nosotros, y no es abandonar el proyecto:**

| no hacer | hacer |
|---|---|
| Presentar la IDA como **predicción** de conducta futura | presentarla como **observación estructurada** y ayuda al emparejamiento |
| Un número único que decida el destino del perro | un perfil con su índice de confianza y sus elementos críticos |
| "Este perro no es adoptable" | "este perro necesita esto antes de ser adoptado" |

Lo bueno: **el diseño de Odette ya apunta en la dirección correcta** — el
índice de confianza, la triangulación en dos contextos y la regla de
no-mediación son justo los antídotos contra el uso que la literatura critica.
Lo que falta es que el **encuadre** lo diga en voz alta.

### 4.2 La triangulación obligatoria puede dejar la herramienta inservible

*"observaciones en al menos 2 contextos distintos y por operadores diferentes
para alcanzar el Índice de Confianza Alto"*.

En una protectora pequeña no hay dos evaluadores. Si la app marca "confianza
baja" a todo el mundo, el usuario deja de mirar el índice — y entonces el
índice no protege de nada. Es el mismo fallo que tuvo mi guardián de push: una
alarma que salta siempre se ignora.

**Propuesta:** que la confianza module el LENGUAJE de la salida, no que la
bloquee. Con una sola observación el informe habla en condicional y dice
exactamente qué falta por ver.

### 4.3 El Red Flag es la pieza que hay que blindar EN CÓDIGO

Si la app alguna vez saca un perfil limpio de un perro con mordedura
registrada, y ese perro muerde a un niño en la casa adoptante, el daño es
irreversible y además nuestro.

La regla de No-Mediación **no puede ser una instrucción en el prompt**. Tiene
que ser una puerta en código, como la UNIQUE de los códigos de invitación: si
hay evento crítico marcado, la salida lo lleva, pase lo que pase con el modelo.

### 4.4 Falta la tendencia, que importa más que el número

Hay IDA periódicas y línea de tiempo, pero ninguna regla sobre la **pendiente**.
Un perro que baja de 4 a 2 en dos meses es una urgencia aunque 2 sea
"aceptable". Y "Burnout da canile / Sovraccarico" aparece como una opción
suelta de estado emocional, sin nada que lo vigile.

### 4.5 El problema de contexto que planteó el founder: la IDA ya lo resuelve a medias

La IDA sí contempla el contexto: *Box, Area Sgambatoio, Percorso Esterno,
Ambiente Urbano*. O sea que en protectora SÍ hay paseos y salidas.

Lo que hay que reubicar no es la evaluación: es **el plan de intervención**,
que hoy habla de la vida de un perro con familia. En protectora el plan debe
escribirse para: box, patio, pasillo, sala de visitas, salida con voluntario,
y con **turnos rotativos de personal** — que es la diferencia real, no el
espacio: quien aplica el plan cambia cada día.

### 4.6 Riesgo legal y de encuadre

- "No adoptable" como veredicto puede condenar a un perro a vivir en el box.
  Mejor: condiciones que faltan por cumplir.
- La app no puede presentarse como emisora de certificados veterinarios de
  comportamiento. Es la misma regla que ya prohíbe atribuirse "etólogo".

---

## 5. ¿A LA RAG?

| | |
|---|---|
| **Las tres schede** | **NO.** Son un ESQUEMA, no conocimiento. Van en código, como campos estructurados. Meter formularios de casillas en un almacén vectorial ensucia la recuperación de todo lo demás |
| **La propuesta arquitectónica** | **NO.** Es una especificación. Va al repo, que es donde está |
| **Bibliografía de conducta en protectora** | **SÍ, y hace falta.** Es el único trozo que es conocimiento de verdad |

### Qué bibliografía, en orden de utilidad

1. **La literatura crítica sobre evaluaciones** (Patronek & Bradley 2016 y 2019,
   postura ASPCA). Contraintuitivo meter lo que nos critica, pero es lo que
   evita que construyamos una promesa que no se sostiene.
2. **Estrés de confinamiento y bienestar en protectora**: deterioro por tiempo
   de estancia, enriquecimiento, efecto del alojamiento.
3. **Qué sí predice la devolución tras adopción**: las devoluciones se explican
   más por el ajuste de expectativas del adoptante que por el perro. Eso
   refuerza que el valor está en el MATCHING, no en puntuar al perro.
4. **Protocolos de modificación aplicables en entorno de protectora**, con
   personal rotativo.

---

## 6. LO QUE PROPONGO CONSTRUIR, Y EN QUÉ ORDEN

| | qué | por qué primero |
|---|---|---|
| 1 | **Ficha de ingreso + IDA** como formularios estructurados | sin el dato no hay nada que calcular |
| 2 | **Regla de No-Mediación en código** | es la que protege a una familia |
| 3 | **Informe de la IDA**, con confianza y elementos críticos | es lo que el operador lee |
| 4 | **El añadido conductual: plan de trabajo para subir el IDA** | es nuestro valor diferencial |
| 5 | Ficha adoptante + matching 4 niveles | depende de que 1 y 3 existan |
| 6 | Línea de tiempo y tendencia | necesita histórico |
| 7 | Seguimiento post-adopción 72 h / 7 d / 30 d / 90 d | lo último |

El botón 1 (problema de conducta en protectora) es más barato: es el motor
actual con el contexto cambiado. Puede ir antes que todo esto.

---

## 7. LO QUE NECESITO DEL FOUNDER ANTES DE EMPEZAR

| | |
|---|---|
| **Decisión del canal** | ¿Protectoras es un tercer canal estanco, con el vocabulario motivacional restringido a él? |
| **Encuadre** | ¿Se acepta presentar la IDA como observación estructurada y no como predicción? |
| **Veredicto** | ¿"No adoptable" existe como salida, o solo "le falta esto"? |
| **Nombre de la segunda sección** | dijo "adiestramiento específico, me parece" |
