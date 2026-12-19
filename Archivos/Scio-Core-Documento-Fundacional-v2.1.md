# SCIO
## Infraestructura personal de inteligencia y automatización

**Documento fundacional — versión 2.1**  
**Proyecto:** QuasarPunk · Scio Core  
**Inicio del proyecto:** 18 de diciembre de 2026  
**Estado:** En desarrollo  

> Scio no es una computadora. Es una inteligencia operativa, una identidad y una infraestructura de herramientas que pueden habitar distintas computadoras a lo largo del tiempo.

---

## 1. Resumen ejecutivo

Scio es un asistente personal inteligente, modular y multimodal destinado a coordinar recursos digitales, automatizar procedimientos y facilitar la relación del usuario con sus proyectos, conocimientos y dispositivos. Se inspira en la idea de un asistente como JARVIS, pero su construcción responde a necesidades reales, infraestructura disponible y capacidades verificables.

La finalidad no es crear otro chatbot ni entrenar un modelo fundacional desde cero. Es construir una capa propia sobre modelos existentes y herramientas de agentes que permita comprender instrucciones, recuperar contexto, preparar planes, ejecutar operaciones autorizadas y comunicar resultados.

La arquitectura recomendada combina **Hermes Agent como motor agéntico preferido, Ollama como plataforma de inferencia local y Scio Core como capa propia de identidad, políticas, integraciones y datos portables**. Hermes se adoptará como componente externo y reemplazable, no como un fork ni como una dependencia inseparable del proyecto. La ruta de arranque incluye una prueba de conversación directa mediante Ollama, de modo que Scio pueda avanzar incluso si las exigencias de Hermes superan temporalmente la capacidad de la PC.

La computadora con Windows 11 será el primer anfitrión central. Dorsett —la Cyberdeck basada en Raspberry Pi 5— será un cliente o nodo opcional, al igual que otros equipos futuros. El sistema deberá seguir siendo utilizable aunque Dorsett se encuentre apagada, desconectada o dedicada a otro proyecto.

El objetivo es obtener utilidad temprana y ampliar el alcance por etapas: primero el núcleo y el texto, luego memoria y herramientas controladas, después servicios y automatizaciones, y finalmente interfaces distribuidas, voz y hardware.

## 2. Fundamento y ámbito

La actividad cotidiana de QuasarPunk y otros proyectos implica trabajar con repositorios, notas, documentación, archivos, calendarios, correos, producción audiovisual y dispositivos. Buena parte de esa actividad consiste en trasladar información entre sistemas que no se comunican entre sí.

Scio procura reducir esa fragmentación sin crear una nueva dependencia cerrada. Una misma instrucción podría terminar produciendo un documento, un borrador de correo o una tarea de desarrollo sin que el usuario deba operar diez interfaces distintas.

Casos representativos:

- «Scio, recuperá las notas de la Asamblea de Lamat y prepará una propuesta de la próxima reunión».
- «Revisá mi agenda de la semana y señalame qué documentación necesito preparar».
- «Leé el repositorio autorizado de Social Hub, resumí el último cambio y proponé una prueba».
- «Organizá estos archivos de QuasarPunk y mostrame qué cambios harías antes de aplicarlos».
- «¿Qué temperatura está registrando WeatherNode?».
- «Prepará este material audiovisual para Social Hub; no lo publiques todavía».

El proyecto se orienta inicialmente a un usuario: Alí. Social Hub, GreenNode, Dorsett y los demás proyectos conservan su independencia. Scio será capaz de conversar con ellos, no absorberlos ni exigir su rediseño.

### Principios irrenunciables

1. **Portabilidad:** la identidad, la configuración declarativa y los datos canónicos no pertenecen a un aparato ni a un proveedor.
2. **Autonomía tecnológica pragmática:** preferencia por software libre, inferencia local y formatos abiertos, sin rechazar servicios externos cuando aporten una utilidad concreta y se autoricen explícitamente.
3. **Mínimo privilegio:** el modelo propone; las herramientas y las políticas determinan qué se puede hacer.
4. **Modularidad sin sobreingeniería:** se incorporan interfaces y abstracciones cuando exista una necesidad comprobada.
5. **Transparencia:** operaciones observables, resultados verificables, límites y errores visibles.
6. **Evolución incremental:** cada etapa debe producir una utilidad o una prueba reproducible.
7. **Centralidad humana:** el sistema está al servicio del usuario; no decide sus objetivos ni sustituye su criterio.

## 3. Decisión tecnológica

### 3.1. Modelo, runtime y harness

- **Modelo de lenguaje (LLM):** interpreta instrucciones y produce texto o solicitudes estructuradas de herramientas. Qwen y DeepSeek son ejemplos de familias de modelos.
- **Runtime de inferencia:** carga y ejecuta el modelo, atiende solicitudes y administra los recursos de cómputo. Ollama cumple esta función localmente.
- **Harness o infraestructura agéntica:** gestiona el ciclo de interacción con el LLM, herramientas, contexto, sesiones y otras capacidades de agente. Hermes Agent y DeepSeek Harness pertenecen a esta categoría.
- **Scio Core:** producto propio que define la identidad, contratos de interacción, registro de proyectos, políticas de permisos, conectores y control del estado. Puede delegar el razonamiento y la ejecución agéntica a un harness.

### 3.2. Comparación de alternativas

| Alternativa | Aporte principal | Ventaja para Scio | Limitación o riesgo | Decisión |
|---|---|---|---|---|
| Hermes Agent (Nous Research) | Agente general con sesiones, herramientas, skills, memoria, tareas y canales | Cubre mucha infraestructura que de otro modo habría que reconstruir; permite proveedores intercambiables, MCP y acceso programático | Gran superficie de herramientas; requisito de contexto y consumo real de inferencia; actualizaciones requieren pruebas | **Harness preferido**, sujeto a validación |

| DeepSeek Harness (DSH) | Infraestructura abierta extensible mediante plugins sobre Cordis | Muy interesante para construir aplicaciones agénticas personalizadas y reutilizar componentes | Su repositorio advierte que continúa en preview y puede introducir cambios incompatibles; implica aprender y mantener otro ecosistema | Laboratorio futuro, no dependencia de arranque |

| OpenClaw | Asistente personal orientado a canales, gateway y dispositivos | Vía directa para mensajería y acceso a múltiples plataformas | Su alcance incluye numerosas funciones que Scio no necesita todavía; adoptar toda la plataforma aumentaría complejidad y superficie de permisos | Alternativa si cambia la prioridad hacia mensajería |

| Núcleo propio desde cero | Control total sobre cada detalle | Facilita prototipos pequeños y portabilidad | Reconstruir toda la orquestación, memoria y manejo de herramientas demandaría mucho tiempo | Implementar solo la capa propia y un adaptador directo mínimo de contingencia |

La conclusión es aprovechar Hermes Agent **sin convertir a Scio en Hermes renombrado**. Sus funciones documentadas —skills, memoria de sesiones, conexión con herramientas, programación de tareas y canales— encajan con el objetivo del asistente. Además, su guía ya contempla Windows nativo, por lo que WSL2 queda como alternativa si una capacidad concreta lo requiere, no como requisito inicial.

DSH merece seguimiento precisamente por su arquitectura composable. Sin embargo, introducirlo simultáneamente con Hermes nos obligaría a mantener dos ciclos de ejecución cuando todavía no tenemos una primera conversación fiable. No se desarrollarán dos harnesses en paralelo.

### 3.3. Selección inicial de modelos

Se recomienda comprobar primero la capacidad de la PC: CPU, RAM total y libre, GPU, VRAM, controladores, espacio libre y velocidad de inferencia. No se presume que el equipo disponga de una GPU apropiada.

| Función | Primera opción para ensayar | Criterio de uso |
|---|---|---|
| Conversación local de referencia | Qwen3.5 4B mediante Ollama (`qwen3.5:4b`) | Modelos pequeños para validar instalación, diálogo en español y conectividad; no garantía de calidad agéntica |
| Conversación y herramientas | Qwen3.5 9B mediante Ollama (`qwen3.5:9b`) si los recursos alcanzan | Primera comparación de precisión, llamadas a herramientas y latencia; probar también 4B |
| Razonamiento exigente | Proveedor remoto explícitamente habilitado; DeepSeek API es candidato | Solo cuando haya necesidad, consentimiento, presupuesto y política de datos; nunca conmutación automática |
| Programación compleja | Codex u OpenCode como agente de desarrollo independiente | Primero para construir Scio; delegación controlada desde Scio en fases posteriores |
| Voz | Whisper/faster-whisper y Piper | Ensayo local futuro en español |
| Visión | Modelo multimodal compatible y validado | Incorporación tras consolidar texto y herramientas |

La familia Qwen3.5 dispone de variantes 4B y 9B con ventanas de contexto publicadas amplias. Esto no implica que el contexto efectivo configurado en Ollama sea igual al máximo anunciado ni que todo quepa en la RAM/VRAM disponible.

**Condición crítica:** la documentación de Hermes consultada indica un mínimo de 64.000 tokens de contexto para su funcionamiento agéntico. Debe comprobarse la versión instalada, el soporte real del modelo y el contexto servido por Ollama (incluido consumo de memoria, no únicamente peso del archivo). No se falseará ni se deshabilitará ese requisito para forzar compatibilidad. Si el equipo no logra atenderlo con rendimiento aceptable, Scio seguirá usando su adaptador Ollama directo para conversación y operaciones deterministas; se decidirá luego si dedicar hardware adicional, elegir otra solución o habilitar un proveedor remoto. No se descargará ningún modelo desde el primer paso del repositorio.

### 3.4. Stack seleccionado por momento de adopción

| Componente | Tecnología | Incorporación |
|---|---|---|
| Lenguaje del producto | Python 3.11+; preferir una versión soportada ya instalada | Fase 0 |
| Control de versiones | Git/GitHub, repositorio Scio-core | Fase 0 |
| Motor de inferencia local | Ollama nativo Windows, API HTTP local | Fase 1 |
| Harness | Hermes Agent, perfil dedicado a Scio, interfaz API local documentada | Fases 1–2, condicionado a pruebas |
| Estado propio | SQLite, archivos Markdown/JSON, migraciones y exportación | Fase 2 |
| Contratos de herramientas | Funciones Python validadas; MCP cuando el primer conector justifique su uso | Fase 3 |
| Interfaz | CLI, luego API propia con FastAPI y web ligera | Fases 0, 4 y 6 |
| Automatizaciones | Ejecución determinista en Python; n8n cuando los flujos lo justifiquen | Fase 5 |
| Integración física | MQTT, Home Assistant o Node-RED según proyecto | Fase 7 |
| Aislamiento/despliegue | Cuenta de ejecución restringida; WSL2 o contenedores si son necesarios y probados | Antes de herramientas reales |
| Pruebas | unittest inicialmente; pytest cuando compense | Fase 0 en adelante |

No instalar a la vez n8n, Docker, PostgreSQL, una base vectorial, un gateway público y tres plataformas de agentes. El primer sistema debe poder entenderse en una tarde.

## 4. Arquitectura propuesta

### 4.1. Capas y dependencias

```text
        Usuario — CLI / web / voz / móvil / Dorsett
                          │
                          ▼
                  SCIO CORE (propio)
       Identidad · sesión · políticas · registro de acciones
       contexto de proyectos · aprobación · API del producto
          │                            │
          │ interfaz de agente        │ estado canónico
          ▼                            ▼
   HermesAdapter (preferido)     SQLite / archivos / exportación
     Hermes Agent externo
          │
          ├── proveedor de modelo: Ollama local
          │                        o API remota consentida
          │
          └── herramientas autorizadas (MCP/contrato estrecho)
                          │
                          ▼
           SCIO TOOL GATEWAY (validación y autorización)
                 │                       │
        conectores digitales        adaptadores IoT
        archivos / Git / etc.       MQTT / servicios
```

Contingencia: `OllamaAdapter` se conecta directamente al modelo para diálogo básico y, en etapas posteriores, a funciones propias acotadas. No pretende reproducir todas las prestaciones de Hermes. El camino de la herramienta sensible exige la misma autorización independientemente del adaptador.

Hermes administra su propio bucle agéntico; Scio no debe duplicar ese bucle como orquestación paralela. Se integrará por una interfaz pública soportada (la API local documentada es la candidata principal), no importando internals volátiles de Hermes. La prueba de integración verificará el alcance exacto de sus endpoints, sesiones, estados y autenticación.

### 4.2. Scio Core: qué le pertenece

- Identidad del asistente, estilo, idioma, misión y límites.
- Registro de proyectos y recursos autorizados.
- Contratos estables para solicitudes, respuestas, errores y resultados de herramientas.
- Configuración portable y selección explícita de adaptador/modelo.
- Política de acciones aplicable fuera del modelo y registros de aprobación.
- Datos canónicos: notas, decisiones, tareas, preferencias aprobadas y auditoría.
- API/interfaz para clientes futuros.
- Adaptadores, conectores y pruebas específicas del ecosistema QuasarPunk.

La propiedad de los datos es distinta de la memoria operativa del agente. Hermes puede conservar sus sesiones y skills como estado de ejecución, pero las preferencias y datos importantes deberán tener un mecanismo propio de exportación, edición y recuperación. No se promete importar automáticamente toda memoria interna de un harness a otro.

### 4.3. Identidad de Scio

Un documento versionado `docs/IDENTITY.md` describirá al asistente: español rioplatense natural, comunicación clara, trato colaborativo, capacidad de explicar sus decisiones y obligación de distinguir propuestas de hechos verificados. Ese documento no contendrá información privada ni secretos. La configuración privada de preferencias vivirá fuera del repositorio.

`AGENTS.md` será otra cosa: instrucciones para los agentes de programación que modifican el repositorio (Codex/OpenCode), no el prompt de personalidad que utiliza Scio en sus conversaciones.

### 4.4. Topología, portabilidad y disponibilidad

| Elemento | Papel inicial | Requisito |
|---|---|---|
| PC Windows 11 | Aloja Scio, Ollama, estado propio y, cuando esté validado, Hermes | Anfitrión de referencia |
| Dorsett / Raspberry Pi 5 de 8 GB | Cliente HTTP o terminal, puente/servicio de hardware opcional | Nunca obligatorio |
| Teléfono/tablet | Cliente futuro autenticado | Opcional |
| Otro PC o servidor doméstico | Posible nuevo anfitrión | Migración documentada |
| Servidor remoto | Posible disponibilidad independiente de la PC | Requiere evaluación posterior |

La PC debe poder ejecutar Scio sin conexión con Dorsett. La identidad y datos se migrarán mediante copia de configuración no secreta, backup consistente de SQLite y documentos, verificación del esquema y restauración. Las credenciales se reprovisionarán o migrarán mediante un procedimiento seguro, no mediante Git.

Mientras la PC sea el anfitrión único, Scio no estará disponible si se apaga o suspende; una interfaz móvil no cambia ese hecho. Las tareas programadas solo tendrán lugar cuando el servicio correspondiente esté en funcionamiento. La disponibilidad 24/7 es una fase posterior, no una promesa inmediata.

## 5. Herramientas, memoria y seguridad

### 5.1. Contrato de herramientas

Cada herramienta tendrá nombre, descripción, esquema de entrada, salida estructurada, permisos, alcance, tratamiento de errores, tiempo máximo y pruebas. Los conectores de Scio serán el punto de entrada de acciones reales. Ejemplo: `projects.read_note(project_id, relative_path)` sobre una raíz previamente autorizada, no un comando arbitrario de PowerShell.

El flujo futuro será: solicitud → plan/propuesta → validación de argumentos y alcance → aprobación si corresponde → ejecución determinista → resultado y registro. No se otorgará ejecución de terminal, acceso global a archivos ni credenciales de terceros al modelo para evitar escribir conectores.

Hermes incorpora herramientas poderosas de forma predeterminada en algunos perfiles. Antes de conectarlo a información real se creará un perfil dedicado, limitado a herramientas necesarias y con sus capacidades de terminal, archivos, red, browser, delegación, ejecución y cron no requeridas desactivadas. Las restricciones del runtime y del sistema operativo deberán respaldar las del producto: filtrar nombres de herramientas no constituye por sí solo un aislamiento. Se verificará que no exista una vía alternativa que eluda la pasarela de Scio. Si dicha prueba falla, solo se usará Hermes en un entorno de prueba sin secretos ni acceso a recursos reales.

MCP es una interfaz de interoperabilidad, no una garantía de seguridad. Los servidores se evaluarán individualmente; se fijarán versiones, se limitarán capacidades y se validarán entradas. Los permisos se comprobarán del lado del ejecutor, no únicamente en el prompt.

### 5.2. Memoria

| Tipo | Ejemplos | Almacenamiento propuesto |
|---|---|---|
| Temporal | Mensajes de la tarea, resultados breves | Sesión del adaptador |
| Canónica de proyectos | Índice, decisiones, pendientes, rutas autorizadas | SQLite y Markdown |
| Preferencias | Idioma, políticas, autorizaciones explícitas | Configuración local y SQLite |
| Operativa | Acción, hora UTC, parámetros redactados, resultado | Auditoría SQLite o JSONL |
| Documental | Archivos seleccionados y metadatos | Sistema de archivos autorizado |

La búsqueda inicial utilizará metadatos, texto y eventualmente SQLite FTS. Embeddings y RAG serán incorporados solo si las consultas sobre documentos justifican su coste. Toda memoria persistente debe poder consultarse, corregirse, exportarse y borrarse conforme a una política definida. Las fuentes externas y los perfiles personales no se volcarán masivamente en el repositorio, ni se enviarán a servicios remotos por defecto.

### 5.3. Niveles de autonomía

| Nivel | Ejemplo | Regla |
|---|---|---|
| 0 — conversación | Explicar, redactar texto, simular | Sin efectos externos |
| 1 — lectura | Listar archivos de una carpeta autorizada o consultar agenda | Solo alcance y fuente aprobados |
| 2 — escritura controlada | Crear borrador o archivo nuevo en carpeta de trabajo | Política explícita, vista previa y registro; confirmación inicial |
| 3 — acciones externas o sensibles | Enviar correo, publicar, modificar repositorio remoto, eliminar, cambiar permisos, actuar sobre equipos | Confirmación humana específica ligada a los parámetros reales; nunca aprobación implícita |

Las rutinas automáticas solo serán posibles para acciones repetitivas previamente autorizadas de bajo riesgo y de alcance limitado. Una aprobación no equivale a un permiso permanente. Confirmar en la interfaz de Scio deberá generar una autorización efímera vinculada al destinatario, recurso, contenido y operación; un cambio material requiere nueva confirmación.

### 5.4. Controles mínimos

- Servicios locales vinculados a loopback al inicio; no abrir puertos en el router, exponer Ollama ni el API de Hermes directamente a Internet.
- Acceso remoto posterior mediante red privada o túnel autenticado, control de acceso, TLS según despliegue y revocación.
- Secretos fuera de Git y de prompts/logs; credenciales de alcance mínimo y almacenamiento seguro; la interfaz no muestra claves.
- Rutas absolutas resueltas contra carpetas permitidas, prevención de escape por rutas relativas, symlinks o junctions; no escritura en directorios personales por defecto.
- Correo, archivos, respuestas de herramientas y webs se consideran datos no confiables: no pueden conceder permisos, alterar políticas ni ordenar transferencia de secretos.
- Límites de tiempo, presupuesto y herramientas por ejecución, cancelación y tratamiento de errores; no repetir escrituras automáticamente sin idempotencia.
- Historial redactado de actuaciones y respaldo/restauración probados. Datos de sesión privada excluidos de commits.
- Para dispositivos físicos: control local independiente, límites de actuadores, parada manual y permisos separados; Scio no sustituye protecciones físicas ni controladores críticos.
- Pruebas negativas antes de habilitar capacidades reales.

## 6. Hoja de ruta y definición de las etapas

Las versiones son metas internas propuestas; el calendario es orientativo, no un compromiso. Una fase puede tener varios incrementos, y no se abre la siguiente únicamente por haber transcurrido una fecha.

| Fase | Horizonte | Resultado verificable |
|---|---|---|
| 0 · Cimientos (v0.0.1) | Primera sesión | Repositorio documentado, CLI offline mínima y pruebas |
| 1 · Primer diálogo (v0.1) | 1–2 semanas | Conversación local en español y evaluación Hermes |
| 2 · Identidad y continuidad (v0.2) | 1–3 semanas | Contexto persistente propio y recuperación tras reinicio |
| 3 · Primeras manos (v0.3) | 2–4 semanas | Leer y preparar documentos en área acotada, con autorización y auditoría |
| 4 · Asistente de escritorio (v0.4) | 2–4 semanas | Agenda, correo en lectura y borradores, repositorios y UI básica |
| 5 · Flujos de trabajo (v0.5) | 1–3 meses | Social Hub y automatización repetible, con estados y permisos |
| 6 · Presencia distribuida (v0.6) | 1–3 meses | Voz, acceso autenticado desde clientes, Dorsett opcional |
| 7 · Ecosistema (v1.0) | Horizonte 2027 en adelante | Integraciones estables, respaldo probado, IoT y autonomía controlada |

### Fase 0 — Cimientos del repositorio

**Objetivo:** establecer una base comprensible que no requiera modelos, servicios, cuentas ni dependencias de red.

- Inspeccionar repositorio clonado y documento(s) de la carpeta `Archivos/`.
- Crear o actualizar README, AGENTS, identidad, arquitectura, roadmap, seguridad, registro de decisiones y progreso.
- Incorporar paquete Python mínimo, CLI offline con `status` y `--version`, configuración ilustrativa, exclusión de secretos y tests con biblioteca estándar.
- Relevar versiones de Git y Python y, si está disponible, hardware local sin capturar información privada; la evaluación de modelos será fase 1.
- No instalar servicios, no generar credenciales, no realizar push, no modificar el documento fundacional original.

**Cierre:** `python -m scio status` y `python -m unittest discover -s tests -v` funcionan desde la raíz, o se documenta precisamente el bloqueo si no existe Python. `status` indica que Scio aún no está conectado a un modelo. No se declara capacidad no probada.

### Fase 1 — Primer diálogo y validación del harness

1. Verificar hardware y seleccionar modelo de prueba.
2. Instalar Ollama de forma deliberada, probar localmente y llamar a su API HTTP. Comenzar con Qwen3.5 4B; comparar 9B si es viable.
3. Implementar una interfaz sencilla de adaptador y diálogo directo mediante Ollama, de modo explícitamente local y sin herramientas.
4. Evaluar Hermes en perfil aislado y sin conectores sensibles, fijando versión y configurando proveedor Ollama si la máquina atiende el contexto real exigido.
5. Crear un adaptador Hermes solo si la prueba es satisfactoria; comparar precisión, latencia, estabilidad y respuesta a herramientas de juguete.
6. Registrar el resultado y elegir el adaptador activo. Si Hermes no es viable, mantener el adaptador directo y reevaluarlo más adelante en vez de detener todo el proyecto.

**Cierre:** al menos diez turnos básicos en español, manejo de desconexión/timeout sin caída, registro de recursos y pruebas offline con dobles; selección de runtime justificada. Nada de correo real, terminal agéntica, acceso remoto ni cambios de archivos.

### Fase 2 — Identidad y continuidad

- Inyectar la identidad de Scio de forma controlada sin tejer una personalidad dentro del código.
- Implementar SQLite, esquema versionado, catálogo de proyectos y preferencias no sensibles, con edición y exportación.
- Añadir identificadores de sesión y registro de operaciones redactado; delimitar qué es estado interno de Hermes y qué es dato de Scio.
- Mejorar manejo de errores y recuperación.

**Cierre:** reiniciar la aplicación, recuperar una nota explícitamente guardada y mostrar su fuente; exportar/importar datos en un entorno temporal. Las pruebas no incluyen información personal real.

### Fase 3 — Primeras manos

- Herramientas propias simples en carpeta de pruebas o workspace autorizado: listar, leer, buscar Markdown y preparar un documento.
- Política de permisos con denegación por defecto. Implementar vista previa de escritura y confirmación de acciones reales.
- Registrar ejecución, errores y permisos. Simular intentos de salir de la raíz y de obedecer instrucciones maliciosas incrustadas en archivos.
- Añadir MCP únicamente si facilita integrar las mismas herramientas con Hermes sin abrir accesos más amplios; validar su alcance.

**Demostración:** «Buscá las notas de ejemplo de GreenNode y prepará un resumen». Debe citar archivo origen y proponer una escritura que solo ocurre tras confirmación. Rechazar accesos a otra carpeta y verificar que no cambió.

### Fase 4 — Asistente administrativo y técnico

- API propia local y UI ligera con conversación, propuestas, confirmaciones y estado.
- Gmail y Calendar primero con OAuth de alcance mínimo y lectura. Redactar respuestas como borradores locales antes de habilitar envíos.
- Git: limitar a repositorios autorizados; comenzar con estado/diff/log. Después cambios sobre rama de trabajo, pruebas y propuesta de commit. Push, merge y operaciones destructivas requieren confirmación propia.
- Crear perfiles de trabajo Mail, Project, Developer y Personal Assistant. Inicialmente son conjuntos de instrucciones y herramientas del mismo motor, no cuatro modelos autónomos.

**Cierre:** preparar una agenda semanal con fuentes, proponer un correo y diagnosticar un repositorio de prueba; comprobar que las acciones externas no se ejecutan sin aprobación.

### Fase 5 — Flujos, delegación y Social Hub

- Definir un contrato de integración con Social Hub sin asumir que ya existe una API disponible. Probar en un ambiente de ensayo.
- Crear una operación sencilla que entregue material y un borrador editorial y consulte su estado. Social Hub conserva su propio control de publicación.
- Agregar automatizaciones deterministas y tareas programadas, con identificadores, cancelación, límites, reintentos seguros y registro. Incorporar n8n solo para orquestaciones que realmente necesiten su ecosistema, evitando dos planificadores activos para la misma tarea.
- Evaluar Telegram y WhatsApp mediante APIs oficiales o integraciones expresamente autorizadas. El envío de mensajes depende de cuentas, permisos y restricciones reales.
- Delegación al agente de programación en un repositorio aislado: entregar objetivo, recibir diff y tests; revisión humana previa a la integración.

**Cierre:** un flujo de extremo a extremo en entorno de prueba, desde recibir una instrucción hasta devolver un resultado verificable; la publicación/envío real permanece sujeto a confirmación.

### Fase 6 — Voz y presencia distribuida

- Voz primero con pulsar para hablar: Whisper/faster-whisper local, salida Piper, prueba de pronunciación en español. Confirmaciones sensibles deberán ser inequívocas; no confiar en la voz como autenticación.
- Crear interfaz web propia accesible mediante autenticación desde equipos autorizados, empezando en la LAN privada.
- Incorporar Dorsett como cliente de prueba de Scio Core; luego teléfono/tablet y, si se desea, avatar original.
- Verificar degradación: desconectar Dorsett, cambiar de cliente, reiniciar el anfitrión y comprobar la continuidad y las limitaciones.

**Cierre:** una conversación hablada o textual a través de dos clientes autorizados, compartiendo los datos permitidos de Scio; la PC sigue operando cuando la Raspberry Pi se desconecta.

### Fase 7 — Ecosistema y producto completo

- Integrar nodos GreenNode, WeatherNode u otros como proveedores de telemetría; empezar en modo lectura.
- Añadir órdenes a controladores físicos con reglas verificadas, confirmación y parada independiente.
- Mejorar recuperación documental, flujos de larga duración, notificaciones y UI/identidad gráfica.
- Decidir alojamiento continuo si la disponibilidad real lo requiere, sin imponer un servidor particular.
- Probar restauración en un segundo anfitrión, rotación de secretos, límites de recursos y revisión de seguridad.

**Cierre v1.0:** Scio resulta útil a diario, puede migrar a otro equipo con estado y configuración propios, funciona con los clientes disponibles, coordina al menos tres tipos de servicios, controla claramente sus permisos y errores y cuenta con documentación de recuperación. No es necesario controlar cada aplicación imaginable.

### Meta realista del verano

Priorizar fases 0–3 completas. Aspirar a iniciar fase 4 si el hardware y las pruebas acompañan. El verano será exitoso si existe un núcleo real que conversa, usa contexto persistente y ejecuta una tarea documental segura, incluso si la voz o la integración con redes todavía están pendientes. No confundir una demostración espectacular con un producto estable.

## 7. Organización del repositorio y desarrollo

La ruta local informada es `C:\Ali Rafiq\Desarrollo Web\Scio Core\Scio-core`, un clon existente, con documentos previos en `Archivos/`. No se reinicializará Git ni se moverá esa carpeta sin autorización.

Estructura de la fase 0:

```text
Scio-core/
├── Archivos/                 # documentación fundacional existente (conservar)
├── docs/
│   ├── ARCHITECTURE.md
│   ├── IDENTITY.md
│   ├── ROADMAP.md
│   ├── SECURITY.md
│   ├── DEVELOPMENT.md
│   ├── PROGRESS.md
│   └── adr/
│       └── 0001-agent-runtime.md
├── scio/
│   ├── __init__.py
│   ├── __main__.py
│   └── cli.py
├── tests/
│   └── test_cli.py
├── config.example.toml
├── .gitignore
├── .gitattributes
├── pyproject.toml
├── README.md
├── AGENTS.md
└── CHANGELOG.md
```

La configuración de ejemplo será descriptiva y no operativa en fase 0. Los archivos reales de configuración, runtime, bases, logs, entornos y secretos quedan ignorados. Los paquetes `adapters/`, `tools/`, `memory/`, `integrations/`, `api/` y `workflows/` se crearán conforme a la fase en la que tengan código o contrato real. La licencia del código propio se decidirá de modo explícito antes de distribuirlo; no inferirla ni agregar una sin autorización.

### Política de desarrollo y documentación

- Un objetivo pequeño por incremento. Inspeccionar siempre el árbol y el estado Git antes de editar.
- Código en Python con nombres claros, contratos tipados cuando aporten valor y documentación en español.
- Cada avance incluye prueba, evidencia (comando, resultado, fecha), limitaciones y siguiente tarea.
- ADR para decisiones que tengan impacto arquitectónico. Actualizar CHANGELOG y PROGRESS a medida que cambia el estado, no registrar trabajo imaginario.
- Versionar código y documentación no sensible; no versionar sesiones, credenciales, bases de datos o conversaciones.
- Commits pequeños y revisables; revisión del diff antes de commit o push.
- Para portfolio de QuasarPunk: capturas anonimizadas, comandos reproducibles, demostraciones con datos ficticios y explicación de la arquitectura. No filmar claves, datos personales ni conversaciones reales.

## 8. Criterios de éxito y riesgos

### Hitos de aceptación global

- **Funcionalidad:** una tarea real desde instrucción hasta resultado observable y documentado.
- **Independencia:** misma configuración de identidad y datos portables, con capacidad de cambiar de modelo y reinstalar o sustituir un anfitrión.
- **Fiabilidad:** manejo de indisponibilidad, recuperación de estado propio, validación de argumentos y límites; fallos sin efectos imprevistos.
- **Seguridad:** acciones sensibles nunca efectuadas sin autorización; intentos de escape o inyección rechazados con pruebas.
- **Utilidad:** reducción medible de tiempo o pasos en tareas repetitivas seleccionadas, sin convertir el mantenimiento mismo en una carga.
- **Auditabilidad:** decisiones de implementación, dependencias, versiones, pruebas y operaciones principales revisables.

| Riesgo | Respuesta |
|---|---|
| PC insuficiente para contexto/modelo | Baseline local pequeño, medir, mantener adaptador directo; decidir infraestructura después |
| Cambios de API de Hermes/DSH | Adaptadores, versiones probadas y tests de contrato; no forks tempranos |
| Exceso de autonomía o prompt injection | Herramientas estrechas, aislamiento, validación externa y confirmación específica |
| Exposición de datos privados | Secretos fuera de Git, minimización de contexto, consentimiento explícito para nube |
| Dorsett ocupado o desconectado | Cliente/nodo opcional por diseño |
| PC apagada | Indicar indisponibilidad; trasladar anfitrión solo si se necesita servicio continuo |
| Proliferación de servicios y proyectos | Una entrega por fase, incorporar servicios solo cuando exista un caso de uso |
| Integraciones de plataformas inaccesibles | APIs oficiales, permisos limitados y fallback de borradores/manual; no prometer operaciones sin validar |

## 9. Registro inicial de decisiones

| Decisión | Estado |
|---|---|
| Windows 11 como anfitrión inicial; Dorsett opcional | Definida por el titular del proyecto |
| Hermes Agent como harness preferido externo y reemplazable | Propuesta adoptada para la hoja de ruta; pendiente de validación práctica |
| Ollama local y Qwen3.5 4B/9B para ensayos | Selección inicial de prueba; modelo definitivo pendiente del hardware |
| Python, CLI simple y SQLite futuro | Propuesta de implementación |
| Repositorio creado y clonado | Informado por el usuario; verificar localmente en fase 0 |
| Identidad y políticas propias, datos exportables | Requisito del diseño |
| DSH y OpenClaw como alternativas, no dependencias actuales | Propuesta adoptada |
| Conectores externos, API, voz, memoria, hardware | Planificados; no implementados ni probados |

## 10. Referencias técnicas y límites de la evaluación

Fuentes del proyecto: documento fundacional SCIO v1.0 del 17/11/2026 y disposición posterior del titular sobre el rol de PC y Dorsett. Se conserva la visión del documento original y se revisa su arquitectura; esta versión es una propuesta nueva, no un informe de capacidades ya implementadas.

Documentación técnica consultada el 18/12/2026:

- [Hermes Agent — repositorio oficial](https://github.com/NousResearch/hermes-agent): arquitectura general, agente, memoria, skills y canales.
- [Hermes Agent — Windows nativo](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/windows-native.md): soporte nativo y diferencias con WSL.
- [Hermes Agent — proveedores de modelos](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/integrations/providers.md): Ollama y condición de contexto.
- [Hermes Agent — API server](https://hermesagent.com/docs/user-guide/features/api-server): acceso programático y autenticación.
- [Hermes Agent — MCP](https://hermesagent.com/docs/user-guide/features/mcp): servidores externos y filtrado de herramientas.
- [Hermes Agent — toolsets](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/reference/toolsets-reference.md): capacidades de los perfiles y necesidad de restringirlas.
- [DeepSeek Harness — repositorio oficial](https://github.com/deepseek-ai/deepseek-harness): plugins, Cordis y advertencia de compatibilidad de preview.
- [OpenClaw — repositorio oficial](https://github.com/openclaw/openclaw): asistente personal multicanal y gateway.
- [Ollama — Windows](https://github.com/ollama/ollama/blob/main/docs/windows.mdx): ejecución nativa y API local.
- [Ollama — Qwen3.5 y variantes](https://ollama.com/library/qwen3.5/tags): candidatos para evaluación, tamaños y contexto anunciado.
- [Ollama — llamadas a herramientas](https://github.com/ollama/ollama/blob/main/docs/capabilities/tool-calling.mdx): capacidades de la API de modelos compatibles.
- [DeepSeek API — modelos y precios](https://api-docs.deepseek.com/quick_start/pricing/): referencia para la opción remota, si se autoriza en el futuro.

Las opciones evolucionan rápidamente. No se ha ejecutado Hermes, Ollama ni un modelo en la PC de Alí durante esta revisión. Las rutas y versiones concretas de instalación se comprobarán cuando se aborde la fase correspondiente. Las estimaciones de duración y la selección de stack son decisiones de diseño propuestas, no garantías de rendimiento. No se asume ninguna suscripción, coste recurrente ni compra de hardware.

---

**SCIO — Inteligencia al servicio de la autonomía.**

La ambición del proyecto es que Scio pueda sobrevivir a sus anfitriones, no que todos sus anfitriones deban sobrevivir para mantener vivo a Scio. La siguiente tarea consiste únicamente en poner sus cimientos.
