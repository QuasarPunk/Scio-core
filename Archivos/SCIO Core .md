# **SCIO**

## **Sistema Personal de Inteligencia y Automatización**

**Documento fundacional — Versión 1.0**

**Fecha de inicio:** 17 de noviembre de 2026  
**Horizonte inicial:** Verano 2026–2027  
**Estado:** Diseño y planificación  
**Enfoque:** Inteligencia artificial, agentes autónomos, software libre, automatización personal y autonomía tecnológica.

---

# **1\. Resumen ejecutivo**

Scio es un proyecto destinado al desarrollo de un asistente digital personal, multimodal y modular, capaz de interactuar con dispositivos, aplicaciones, cuentas, archivos y servicios digitales para automatizar una parte sustancial de las tareas cotidianas del usuario.

El objetivo es construir un sistema inspirado en el concepto de JARVIS, de Iron Man: una presencia digital permanentemente disponible, capaz de comprender instrucciones en lenguaje natural, interpretar información contextual, utilizar herramientas y ejecutar operaciones complejas.

A diferencia de un asistente convencional, Scio no estará limitado a responder consultas. Deberá poder actuar sobre el entorno digital del usuario.

Entre sus capacidades proyectadas se encuentran:

* Comunicación por texto y voz.  
* Reconocimiento y procesamiento de instrucciones habladas.  
* Lectura, clasificación y gestión de correos electrónicos.  
* Preparación y envío de respuestas.  
* Consulta y administración de calendarios.  
* Organización de archivos y documentación.  
* Acceso a repositorios GitHub.  
* Edición de código y gestión de commits.  
* Administración de redes sociales mediante Social Hub.  
* Gestión de proyectos y tareas.  
* Recepción, análisis y envío de imágenes, documentos y audios.  
* Automatización de procesos entre diferentes aplicaciones.  
* Consulta contextual de información personal y proyectos.  
* Control e interacción con dispositivos físicos.  
* Funcionamiento local y remoto, con capacidades progresivas de autonomía.

El desarrollo priorizará herramientas gratuitas, de código abierto y autohospedables, buscando minimizar los costos operativos, preservar la privacidad y mantener el control sobre los datos y la infraestructura.

Scio se desarrollará incrementalmente. La primera versión será un asistente funcional de escritorio con capacidades de automatización limitadas. Las versiones posteriores incorporarán nuevos conectores, agentes especializados, interacción por voz, integración con hardware y una interfaz visual propia.

# **2\. Fundamentación y necesidad**

La gestión cotidiana de múltiples proyectos implica una cantidad considerable de tareas administrativas y operativas.

La información se encuentra distribuida entre diferentes aplicaciones, cuentas, repositorios, documentos y dispositivos. Cada plataforma requiere procedimientos específicos, y muchas operaciones consisten en trasladar información de un lugar a otro.

Esto genera tres problemas principales:

1. Fragmentación: la información y las herramientas se encuentran dispersas.  
2. Repetición: numerosas tareas requieren ejecutar procedimientos similares una y otra vez.  
3. Sobrecarga operativa: administrar las herramientas consume tiempo que podría destinarse al desarrollo de los proyectos.

Scio pretende resolver estos problemas mediante una infraestructura centralizada de automatización inteligente.

En lugar de operar cada herramienta manualmente, el usuario podrá transmitir una instrucción general y delegar en Scio la coordinación de los procedimientos necesarios.

Por ejemplo:

"Scio, revisá mis correos de hoy. Identificá los que necesitan respuesta y preparame las contestaciones."

"Enviá la fotografía de la Asamblea a mi padre por WhatsApp."

"Necesito documentar el proyecto de hidroponía que estuvimos desarrollando. Buscá nuestras notas y prepará el documento técnico."

"Revisá el repositorio de Social Hub, corregí el error que encontramos ayer y prepará un commit."

"¿Qué reuniones tengo esta semana? Decime qué documentación necesito preparar."

El sistema deberá comprender la intención, identificar los recursos involucrados, ejecutar las acciones correspondientes y comunicar los resultados.

# **3\. Objetivos**

## **3.1. Objetivo general**

Diseñar e implementar un asistente digital personal, inteligente, multimodal y extensible, capaz de centralizar la interacción con las herramientas digitales del usuario y automatizar progresivamente sus tareas administrativas, comunicacionales, técnicas y organizativas.

## **3.2. Objetivos específicos**

1. Construir un agente principal capaz de interpretar instrucciones en lenguaje natural.  
2. Implementar comunicación por texto y voz.  
3. Integrar modelos de IA locales mediante Ollama.  
4. Crear un sistema modular de herramientas y conectores.  
5. Integrar correo electrónico y calendarios.  
6. Incorporar acceso controlado a archivos y repositorios.  
7. Integrar Social Hub como módulo especializado.  
8. Automatizar tareas de programación y documentación.  
9. Implementar memoria contextual de proyectos y actividades.  
10. Desarrollar mecanismos de seguridad, permisos y confirmación.  
11. Integrar la Raspberry Pi 5 como dispositivo de interacción y nodo informático.  
12. Permitir la incorporación futura de dispositivos IoT y sistemas robóticos.  
13. Desarrollar una interfaz propia con identidad visual y avatar.

# **4\. Principios de diseño**

El desarrollo de Scio seguirá los siguientes principios:

**Autonomía tecnológica:** favorecer herramientas que permitan controlar los datos, la infraestructura y los procesos.

**Software libre:** priorizar soluciones abiertas, auditables y autohospedables. Se admitirán herramientas con licencias diferentes cuando exista una justificación técnica clara.

**Modularidad:** cada capacidad deberá funcionar como un módulo independiente, conectado a un sistema coordinador.

**Interoperabilidad:** utilizar APIs, protocolos abiertos y conectores estandarizados siempre que sea posible.

**Privacidad:** proteger credenciales, documentos, comunicaciones e información personal.

**Automatización responsable:** distinguir entre operaciones que pueden ejecutarse automáticamente y aquellas que necesitan autorización humana.

**Escalabilidad:** evitar decisiones arquitectónicas que limiten el crecimiento futuro.

**Economía de recursos:** minimizar gastos recurrentes y aprovechar el hardware disponible.

**Centralidad humana:** Scio debe reducir la carga administrativa, no convertirse en otro sistema que demande mantenimiento constante.

# **5\. Arquitectura general**

La arquitectura se organizará en seis componentes principales.

## **5.1. Núcleo de inteligencia — Scio Core**

Será el componente central del sistema.

Sus responsabilidades serán:

* Recibir instrucciones.  
* Interpretar el lenguaje natural.  
* Identificar la intención del usuario.  
* Consultar el contexto y la memoria.  
* Determinar qué herramientas necesita utilizar.  
* Coordinar agentes especializados.  
* Supervisar la ejecución.  
* Comunicar resultados.

Scio Core no deberá realizar necesariamente todas las operaciones por sí mismo. Su función será decidir qué componente debe intervenir y coordinar su trabajo.

Se buscará implementar una arquitectura de agentes y herramientas que permita ampliar las capacidades sin modificar permanentemente el núcleo.

## **5.2. Motor de inteligencia artificial**

Se utilizarán modelos de lenguaje para interpretar instrucciones, analizar información, generar respuestas y coordinar herramientas.

**Herramienta principal propuesta: Ollama.**

Ollama permitirá ejecutar modelos localmente, reduciendo la dependencia de servicios comerciales y posibilitando el funcionamiento sin conexión a Internet para determinadas tareas.

Se estudiará la utilización de diferentes modelos según la operación:

* Modelos generales para conversación y razonamiento.  
* Modelos especializados en programación.  
* Modelos multimodales para imágenes y documentos.  
* Modelos ligeros para clasificación y tareas sencillas.

Se contempla una arquitectura híbrida:

* IA local como primera opción.  
* Servicios externos como alternativa cuando la capacidad local resulte insuficiente.  
* Selección dinámica del modelo según la complejidad de la tarea.

La elección de cada modelo tendrá en cuenta su calidad, consumo de memoria, velocidad, licencia y rendimiento en español.

**Consideración de hardware:** la Raspberry Pi 5 de 8 GB podrá ejecutar determinados modelos pequeños y funcionar como nodo de coordinación, pero no se considerará suficiente para ejecutar modelos grandes con buen rendimiento. Se priorizará inicialmente utilizar la PC de escritorio para las tareas de inferencia más exigentes.

## **5.3. Sistema de herramientas y conectores**

Este componente permitirá que Scio interactúe con aplicaciones y servicios externos.

Se estudiará la implementación de herramientas mediante:

* APIs oficiales.  
* MCP (Model Context Protocol).  
* Scripts propios.  
* Conectores especializados.  
* Servicios locales.

MCP será una de las tecnologías de interés para estandarizar la comunicación entre agentes y herramientas.

Cada conector deberá tener una función delimitada y permisos específicos.

Se contemplan inicialmente las siguientes integraciones:

**Comunicación**

* Gmail.  
* WhatsApp.  
* Telegram.

**Organización**

* Google Calendar.  
* Gestión de tareas.  
* Archivos y documentos.

**Desarrollo**

* GitHub.  
* Git.  
* VS Code.  
* OpenCode.

**Redes sociales**

* Social Hub.  
* Postiz.  
* Plataformas de publicación.

**Sistema local**

* Sistema de archivos.  
* Terminal.  
* Aplicaciones instaladas.  
* Servicios de la Raspberry Pi.

La disponibilidad efectiva de cada operación dependerá de las APIs, permisos y restricciones de cada plataforma.

## **5.4. Motor de automatización**

Se propone utilizar un sistema de automatización para ejecutar procedimientos que involucren múltiples herramientas.

Herramienta candidata: **n8n**.

Permitirá:

* Ejecutar flujos de trabajo.  
* Conectar aplicaciones.  
* Recibir eventos.  
* Procesar información.  
* Gestionar condiciones.  
* Ejecutar tareas programadas.  
* Administrar errores.  
* Enviar notificaciones.

Se evaluará también Node-RED para determinadas automatizaciones locales e integración con hardware.

La selección definitiva deberá considerar licencias, requisitos de alojamiento y complejidad de mantenimiento.

## **5.5. Memoria y almacenamiento contextual**

Scio necesitará conservar información útil sobre proyectos, documentos, tareas y conversaciones anteriores.

Se propone organizar la memoria en diferentes niveles:

**Memoria operativa:** información temporal necesaria para completar una tarea en curso.

**Memoria de proyectos:** documentación, decisiones, repositorios, objetivos y estado de cada iniciativa.

**Memoria contextual:** preferencias de trabajo, instrucciones recurrentes y criterios establecidos por el usuario.

**Historial de operaciones:** registro de las acciones ejecutadas, sus resultados y posibles errores.

Herramientas candidatas:

* SQLite para una primera implementación.  
* PostgreSQL para una infraestructura de mayor escala.  
* Sistema de archivos para documentos y materiales.  
* Búsqueda semántica y bases vectoriales cuando resulten necesarias.

Se priorizará una memoria estructurada y recuperable antes que acumular indiscriminadamente todas las conversaciones.

## **5.6. Interfaz y comunicación**

El sistema deberá admitir diferentes mecanismos de interacción.

Primera etapa:

* Terminal.  
* Interfaz web sencilla.  
* Chat de texto.

Etapas posteriores:

* Entrada de audio.  
* Respuestas habladas.  
* Notificaciones.  
* Acceso desde dispositivos móviles.  
* Interfaz gráfica propia.  
* Avatar digital.

Se estudiarán tecnologías como Whisper para reconocimiento de voz y Piper para síntesis de voz local.

La interfaz deberá permitir visualizar las tareas en curso, los resultados, las solicitudes de autorización y los registros de actividad.

# **6\. Agentes especializados**

Scio contará con un agente principal y diferentes agentes o módulos especializados.

Estos agentes no necesitan ser modelos independientes. Inicialmente podrán ser perfiles de instrucciones y herramientas coordinados por un mismo modelo.

## **6.1. Scio Core — Agente principal**

Interpreta las instrucciones generales y determina cómo ejecutarlas.

Ejemplo:

"Scio, necesito preparar la reunión de mañana."

El agente deberá consultar el calendario, recuperar información relacionada con la reunión, revisar documentos relevantes y preparar un resumen.

## **6.2. Mail Manager**

Responsable de la gestión del correo electrónico.

Funciones:

* Leer correos.  
* Clasificar mensajes.  
* Identificar prioridades.  
* Resumir conversaciones.  
* Detectar solicitudes pendientes.  
* Preparar respuestas.  
* Enviar correos previa autorización.

A futuro podrá identificar compromisos y registrar tareas derivadas de las conversaciones.

## **6.3. Project Manager**

Responsable de la organización de proyectos.

Funciones:

* Consultar documentación.  
* Identificar tareas pendientes.  
* Registrar decisiones.  
* Preparar informes.  
* Crear documentación.  
* Actualizar estados.  
* Organizar archivos.

Deberá poder trabajar con proyectos como Ecoaldea Lamat, QuasarPunk, Radio Lamat, Ruca Chap y Scio.

## **6.4. Developer Agent**

Responsable de las operaciones de desarrollo.

Funciones:

* Acceder a repositorios autorizados.  
* Leer y modificar archivos.  
* Analizar código.  
* Identificar errores.  
* Ejecutar pruebas.  
* Preparar commits.  
* Gestionar ramas.  
* Preparar documentación técnica.

Se utilizarán OpenCode y otras herramientas de programación asistida cuando resulte conveniente.

El agente deberá trabajar dentro de los directorios y repositorios autorizados, sin disponer de acceso irrestricto al sistema.

## **6.5. Social Manager**

Responsable de la administración de redes sociales.

Este agente se integrará con Social Hub, que conservará su identidad como proyecto independiente.

Funciones:

* Recibir fotografías, videos y audios.  
* Identificar el proyecto al que pertenecen.  
* Generar publicaciones.  
* Adaptar contenidos a cada plataforma.  
* Preparar videos cortos.  
* Consultar calendarios editoriales.  
* Programar publicaciones.  
* Informar resultados.

Social Hub será el encargado de ejecutar los procedimientos específicos de comunicación digital, mientras Scio funcionará como interfaz general de acceso y coordinación.

## **6.6. Personal Assistant**

Responsable de las tareas cotidianas.

Funciones:

* Consultar agendas.  
* Preparar recordatorios.  
* Identificar compromisos.  
* Organizar pendientes.  
* Preparar resúmenes diarios.  
* Consultar información solicitada.  
* Coordinar diferentes agentes.

# **7\. Integración con Cyberdeck**

La Cyberdeck será uno de los dispositivos principales de interacción con Scio.

El proyecto existente, denominado Dorsett, está basado en una Raspberry Pi 5 de 8 GB y contempla una computadora modular, portátil, reparable y capaz de trabajar de forma autónoma.

Se propone aprovechar esta infraestructura como terminal personal de Scio.

Funciones iniciales:

* Acceder a Scio Core.  
* Enviar instrucciones.  
* Consultar información.  
* Recibir notificaciones.  
* Visualizar tareas y resultados.  
* Administrar servicios locales.  
* Acceder a repositorios.  
* Interactuar con otros dispositivos.

Se contempla una arquitectura distribuida:

* PC de escritorio: procesamiento intensivo y desarrollo.  
* Raspberry Pi 5: interfaz, servicios ligeros y coordinación local.  
* Servidor remoto opcional: servicios que requieran disponibilidad permanente.  
* Dispositivos móviles: acceso remoto.

La Cyberdeck podrá funcionar como terminal autónoma y mantener determinadas capacidades locales incluso cuando no exista conexión a Internet.

# **8\. Integración con hardware e IoT**

Scio no estará limitado al entorno informático.

A largo plazo podrá comunicarse con dispositivos electrónicos y sistemas físicos.

Se aprovechará el inventario existente de Arduino, sensores, actuadores, módulos de comunicación y la Raspberry Pi.

Posibles integraciones:

* GreenNode: supervisión de hidroponía.  
* WeatherNode: estación meteorológica.  
* WaterNode: gestión de agua.  
* EnergyNode: monitoreo energético.  
* RoboNode: sistemas robóticos.  
* HomeNode: automatización doméstica.

Se propone estudiar MQTT como protocolo de comunicación entre dispositivos y la integración de Home Assistant para la administración domótica.

En esta arquitectura, los dispositivos físicos tendrán controladores propios y Scio podrá consultar información o emitir instrucciones autorizadas.

Las funciones críticas deberán conservar mecanismos de seguridad independientes del modelo de IA.

# **9\. Seguridad y niveles de autonomía**

La capacidad de operar múltiples cuentas y dispositivos requiere un sistema de permisos bien definido.

No todas las operaciones deberán ejecutarse automáticamente.

Se establecerán tres niveles de autonomía.

**Nivel 1 — Asistido**

Scio analiza información y prepara operaciones, pero no las ejecuta sin autorización.

Ejemplos:

* Preparar un correo.  
* Proponer cambios en un repositorio.  
* Preparar una publicación.  
* Elaborar un documento.

**Nivel 2 — Semiautomático**

Scio puede ejecutar operaciones previamente autorizadas y solicitar confirmación para acciones sensibles.

Ejemplos:

* Clasificar correos.  
* Crear carpetas.  
* Actualizar documentación.  
* Ejecutar pruebas.  
* Preparar commits locales.  
* Programar publicaciones aprobadas.

**Nivel 3 — Automático**

Scio ejecuta procedimientos rutinarios bajo reglas previamente establecidas.

Ejemplos:

* Preparar un resumen diario.  
* Clasificar determinados correos.  
* Registrar eventos.  
* Sincronizar archivos.  
* Generar informes periódicos.

Se mantendrá confirmación humana obligatoria para acciones de especial impacto, como enviar comunicaciones a terceros, publicar contenidos, borrar información, modificar permisos o realizar operaciones irreversibles.

Medidas de seguridad:

* Almacenamiento seguro de credenciales.  
* Tokens y permisos de alcance limitado.  
* Separación de cuentas y proyectos.  
* Registro de operaciones.  
* Copias de seguridad.  
* Confirmación de acciones sensibles.  
* Restricción de acceso a terminal y sistema de archivos.  
* Protección contra instrucciones maliciosas presentes en documentos, correos o páginas web.  
* Posibilidad de detener las operaciones automatizadas.

El objetivo es que Scio tenga capacidad de acción sin convertirse en un riesgo para la información o los recursos del usuario.

# **10\. Tecnologías propuestas**

La siguiente selección es preliminar. Cada herramienta deberá evaluarse antes de incorporarse definitivamente.

| Componente | Tecnología candidata | Función |
| ----- | ----- | ----- |
| Modelos locales | Ollama | Ejecutar IA |
| Agente de desarrollo | OpenCode | Programación y herramientas |
| Orquestación | n8n | Automatización de procesos |
| Integración de agentes | MCP | Conexión con herramientas |
| Voz a texto | Whisper | Reconocimiento de voz |
| Texto a voz | Piper | Síntesis de voz |
| Base de datos | SQLite / PostgreSQL | Almacenamiento |
| Archivos | Sistema local | Documentación |
| Control de versiones | Git / GitHub | Desarrollo |
| Comunicación IoT | MQTT | Conectar dispositivos |
| Automatización física | Node-RED | Flujos locales |
| Domótica | Home Assistant | Control de dispositivos |
| Redes sociales | Social Hub / Postiz | Gestión editorial |
| Interfaz futura | Aplicación web propia | Interacción general |

Se evaluarán alternativas y licencias para evitar dependencias innecesarias.

# **11\. Plan de implementación**

El proyecto se desarrollará mediante tres horizontes de crecimiento.

## **11.1. Corto plazo — Construir el núcleo funcional**

**Horizonte: verano 2026–2027 (noviembre a marzo).**

Objetivo: conseguir una primera versión operativa de Scio que pueda recibir instrucciones, comprenderlas, consultar información y ejecutar tareas sencillas.

### **Fase 0\. Preparación e infraestructura**

* Crear un repositorio GitHub exclusivo para Scio.  
* Preparar un entorno de desarrollo en VS Code.  
* Definir la estructura de carpetas.  
* Instalar y probar Ollama.  
* Evaluar modelos locales compatibles con el hardware disponible.  
* Preparar un entorno de ejecución con Python.  
* Evaluar Docker y Docker Compose para administrar servicios.  
* Documentar las decisiones técnicas.

**Resultado esperado:** entorno de desarrollo funcional y arquitectura inicial documentada.

### **Fase 1\. Construcción de Scio Core**

* Crear el agente principal.  
* Implementar comunicación por texto.  
* Integrar Ollama.  
* Diseñar el sistema de instrucciones.  
* Crear un mecanismo básico de memoria.  
* Implementar un registro de operaciones.  
* Desarrollar una interfaz de terminal o web sencilla.

**Resultado esperado:** Scio puede mantener conversaciones y comprender instrucciones generales.

### **Fase 2\. Primeras herramientas**

* Implementar acceso controlado al sistema de archivos.  
* Crear herramientas para leer y generar documentos.  
* Incorporar búsqueda de archivos.  
* Integrar Git.  
* Implementar lectura de repositorios autorizados.  
* Permitir generar commits locales con confirmación.  
* Estudiar la integración con MCP.

**Resultado esperado:** Scio puede realizar tareas concretas sobre archivos y proyectos.

### **Fase 3\. Comunicación y organización**

* Integrar correo electrónico.  
* Implementar lectura y clasificación de mensajes.  
* Generar borradores de respuesta.  
* Integrar Google Calendar.  
* Consultar eventos y compromisos.  
* Preparar resúmenes de agenda.  
* Crear recordatorios y tareas.

**Resultado esperado:** primer asistente administrativo funcional.

### **Fase 4\. Integración con Social Hub**

* Definir el mecanismo de comunicación entre ambos proyectos.  
* Permitir que Scio reciba instrucciones de gestión editorial.  
* Enviar archivos a Social Hub.  
* Consultar el estado de publicaciones.  
* Recuperar resultados.  
* Incorporar los perfiles editoriales de cada proyecto.

**Resultado esperado:** Social Hub funciona como módulo operativo de Scio.

### **Fase 5\. Voz y Cyberdeck**

* Integrar reconocimiento de voz.  
* Implementar respuestas habladas.  
* Probar Whisper y Piper.  
* Desarrollar una interfaz de acceso desde la Raspberry Pi.  
* Configurar la comunicación entre PC y Cyberdeck.  
* Implementar notificaciones básicas.

**Resultado esperado:** Scio puede utilizarse mediante instrucciones habladas y desde la Cyberdeck.

### **Meta final del verano**

Disponer de una versión inicial capaz de:

1. Recibir instrucciones por texto y voz.  
2. Consultar información contextual.  
3. Leer correos.  
4. Consultar el calendario.  
5. Preparar respuestas.  
6. Leer y modificar archivos autorizados.  
7. Trabajar con repositorios Git.  
8. Crear documentación.  
9. Comunicarse con Social Hub.  
10. Informar sobre las operaciones realizadas.

No es necesario completar todas las integraciones para considerar exitosa esta etapa. Se priorizará disponer de un núcleo estable y de varias capacidades realmente funcionales.

## **11.2. Mediano plazo — Convertir Scio en un asistente integral**

**Horizonte: marzo a noviembre de 2027\.**

Objetivo: ampliar la capacidad de ejecución, mejorar la memoria contextual y permitir que Scio coordine procedimientos que involucren múltiples plataformas.

### **Desarrollo de agentes especializados**

* Implementar Mail Manager.  
* Implementar Project Manager.  
* Implementar Developer Agent.  
* Implementar Social Manager.  
* Incorporar perfiles de trabajo diferenciados.  
* Permitir delegación y coordinación entre agentes.

### **Automatización avanzada**

* Implementar flujos con n8n.  
* Crear procedimientos recurrentes.  
* Automatizar la clasificación de información.  
* Desarrollar informes diarios y semanales.  
* Integrar notificaciones.  
* Incorporar seguimiento de tareas.

### **Comunicación multimodal**

* Mejorar reconocimiento de voz.  
* Incorporar análisis de imágenes.  
* Procesar documentos PDF y otros formatos.  
* Implementar recepción y envío de archivos.  
* Mejorar síntesis de voz.  
* Permitir conversaciones continuas.

### **Integración de servicios**

* Ampliar integración con WhatsApp mediante mecanismos oficiales o autorizados.  
* Integrar nuevas cuentas y servicios.  
* Mejorar la administración de repositorios.  
* Incorporar herramientas de documentación.  
* Evaluar alojamiento remoto para disponibilidad permanente.

### **Memoria contextual**

* Organizar información por proyectos.  
* Implementar recuperación semántica.  
* Relacionar documentos y decisiones.  
* Registrar tareas y compromisos.  
* Crear resúmenes de actividad histórica.

**Resultado esperado:** Scio se convierte en un asistente capaz de administrar buena parte de las operaciones digitales cotidianas.

## **11.3. Largo plazo — Ecosistema Scio**

**Horizonte: noviembre de 2027 en adelante.**

Objetivo: desarrollar un ecosistema de automatización personal que integre servicios digitales, dispositivos físicos y diferentes interfaces.

### **Interfaz visual**

* Crear identidad gráfica.  
* Diseñar avatar de Scio.  
* Desarrollar interfaz conversacional propia.  
* Incorporar indicadores visuales de actividad.  
* Implementar interacción por voz más natural.  
* Evaluar reconocimiento de presencia y activación contextual.

### **Autonomía operativa**

* Incorporar planificación de tareas complejas.  
* Permitir ejecución de procesos prolongados.  
* Implementar supervisión automática.  
* Crear mecanismos de recuperación ante errores.  
* Incorporar programación inteligente de actividades.  
* Desarrollar agentes capaces de trabajar de manera coordinada.

### **Integración física**

* Integrar GreenNode.  
* Incorporar WeatherNode.  
* Conectar dispositivos IoT.  
* Desarrollar automatizaciones domésticas.  
* Integrar sistemas robóticos.  
* Incorporar paneles de control para hardware.

### **Infraestructura propia**

* Evaluar un servidor doméstico permanente.  
* Separar servicios críticos de los dispositivos de interacción.  
* Implementar copias de seguridad automatizadas.  
* Mejorar disponibilidad y redundancia.  
* Desarrollar una red local de dispositivos.

**Resultado esperado:** Scio funciona como una infraestructura personal de inteligencia y automatización, accesible desde diferentes dispositivos y conectada con el entorno físico y digital.

# **12\. Primeros casos de uso prioritarios**

Para evitar que el proyecto se disperse, se establecen algunos escenarios que servirán para evaluar el desarrollo.

| Caso de uso | Operación esperada |
| ----- | ----- |
| Gestión de correo | Leer mensajes, resumirlos y preparar respuestas |
| Agenda semanal | Consultar reuniones y preparar información |
| Documentación | Recuperar notas y generar documentos |
| Desarrollo | Modificar archivos, ejecutar pruebas y preparar commits |
| Redes sociales | Enviar material e instrucciones a Social Hub |
| Comunicación | Preparar y enviar archivos a contactos autorizados |
| Organización | Identificar pendientes y actualizar proyectos |
| Asistencia por voz | Recibir órdenes y responder verbalmente |

Cada caso de uso deberá convertirse en una prueba funcional documentada.

# **13\. Organización del desarrollo**

Se propone mantener un repositorio central:

**scio-core**

Estructura inicial sugerida:

```
scio-core/
│
├── core/
│   ├── assistant.py
│   ├── orchestrator.py
│   └── context.py
│
├── agents/
│   ├── mail_manager/
│   ├── project_manager/
│   ├── developer_agent/
│   └── social_manager/
│
├── tools/
│   ├── filesystem/
│   ├── github/
│   ├── email/
│   ├── calendar/
│   └── communication/
│
├── integrations/
│   ├── ollama/
│   ├── mcp/
│   ├── social_hub/
│   └── raspberry/
│
├── memory/
│
├── interface/
│
├── workflows/
│
├── config/
│
├── tests/
│
├── docs/
│
└── README.md
```

La estructura podrá modificarse conforme avance el desarrollo.

Se mantendrá documentación de:

* Arquitectura.  
* Instalación.  
* Configuración.  
* Herramientas.  
* Integraciones.  
* Agentes.  
* Permisos.  
* Pruebas.  
* Errores.  
* Decisiones técnicas.  
* Registro de versiones.

OpenCode podrá utilizarse como herramienta de desarrollo y mantenimiento del propio Scio.

Es importante distinguir su función: OpenCode será inicialmente un agente de programación y una herramienta para construir el sistema, no necesariamente el motor permanente que coordine todas las tareas cotidianas.

# **14\. Criterios de éxito**

Scio se considerará funcional en su primera versión cuando:

1. Pueda recibir y comprender instrucciones en lenguaje natural.  
2. Utilice un modelo local.  
3. Disponga de herramientas conectadas.  
4. Pueda consultar información de archivos autorizados.  
5. Pueda generar y modificar documentos.  
6. Pueda consultar correos y calendario.  
7. Pueda interactuar con repositorios.  
8. Pueda ejecutar al menos un flujo completo de automatización.  
9. Disponga de mecanismos de autorización.  
10. Mantenga registros de sus operaciones.

En versiones posteriores se evaluará la reducción efectiva del tiempo dedicado a tareas repetitivas, la fiabilidad de las operaciones y la capacidad de coordinación entre proyectos.

# **15\. Registro de progreso**

Esta sección deberá actualizarse periódicamente.

## **Estado inicial**

| Componente | Estado | Observaciones |
| ----- | ----- | ----- |
| Concepto general | Definido | Documento fundacional |
| Scio Core | Pendiente | Diseñar primera versión |
| Ollama | Pendiente | Evaluar instalación y modelos |
| OpenCode | Disponible | Herramienta de desarrollo |
| VS Code | Disponible | Entorno de programación |
| GitHub | Disponible | Repositorio del proyecto |
| Raspberry Pi 5 | Disponible | Cyberdeck Dorsett |
| Interfaz | Pendiente | Inicialmente terminal/web |
| Memoria | Pendiente | Diseñar arquitectura |
| Sistema de herramientas | Pendiente | Evaluar MCP |
| Automatización | Pendiente | Evaluar n8n |
| Gmail | Pendiente | Integración |
| Calendar | Pendiente | Integración |
| GitHub Agent | Pendiente | Acceso controlado |
| Social Hub | En planificación | Integración futura |
| Voz | Futuro cercano | Whisper / Piper |
| Avatar | Futuro | Diseño de identidad |

## **Registro de avances**

| Fecha | Componente | Actividad | Resultado |
| ----- | ----- | ----- | ----- |
| 17/11/2026 | Proyecto | Elaboración del documento fundacional | Versión 1.0 |

## **Registro de decisiones técnicas**

Se documentarán las herramientas seleccionadas, los motivos de elección, las alternativas evaluadas y las modificaciones de arquitectura.

## **Registro de problemas**

Se documentarán errores, incompatibilidades, dificultades de instalación y soluciones aplicadas.

# **16\. Primeras tareas concretas**

Para comenzar el desarrollo, se establecen las siguientes actividades:

1. Crear el repositorio GitHub `scio-core`.  
2. Preparar el entorno Python y VS Code.  
3. Instalar Ollama en la PC de escritorio.  
4. Evaluar los modelos disponibles según el hardware.  
5. Crear un prototipo conversacional.  
6. Implementar una primera herramienta para leer archivos.  
7. Implementar una herramienta para generar documentos.  
8. Crear un sistema básico de permisos.  
9. Integrar Git para consultar repositorios.  
10. Documentar y probar cada capacidad antes de continuar.

**Primera meta operativa:** poder decirle a Scio una instrucción en lenguaje natural, conseguir que interprete su intención, consulte los recursos necesarios y ejecute una operación concreta, comunicando el resultado.

---

# **17\. Filosofía del proyecto**

Scio nace de una aspiración de autonomía tecnológica.

No se trata simplemente de utilizar inteligencia artificial para producir más o trabajar más rápido. Se trata de construir una infraestructura que permita recuperar tiempo, reducir la dependencia de plataformas dispersas y disponer de herramientas propias para desarrollar proyectos de mayor alcance.

La inteligencia artificial deberá funcionar como una extensión de las capacidades humanas, no como un sustituto del criterio humano.

Scio deberá ser:

* Un asistente, no un supervisor.  
* Una herramienta de autonomía, no de dependencia.  
* Un sistema ampliable, no una aplicación cerrada.  
* Una infraestructura propia, no una colección de suscripciones.  
* Un colaborador digital, no una caja negra incontrolable.

La prioridad será construir capacidades reales, documentadas y verificables.

El desarrollo comenzará con tareas pequeñas, pero cada componente deberá contribuir a una arquitectura mayor.

**SCIO: inteligencia al servicio de la autonomía.**

---

**FIN DEL DOCUMENTO — SCIO v1.0**

*Documento vivo. Su contenido deberá actualizarse conforme se implementen funcionalidades, se adopten decisiones técnicas y se amplíen las capacidades del sistema.*

