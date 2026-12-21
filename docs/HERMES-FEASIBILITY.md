# Hermes y hardware · 1B.1 · 2026-12-21

## Equipo medido

Windows 11 Pro x64 10.0.26300. Ryzen 5 4600G, 6 núcleos y 12 hilos, 3701 MHz reportados. CIM informó un módulo de 16 GiB en DIMM 0, velocidad nominal y configurada 2400, dos posiciones declaradas y 15,40 GiB visibles. Canales sin verificar. Disponibles al relevar 7,97 GiB.

SSD NVMe de 500,1 GB. C tiene 498,95 GB y 24,32 GB libres. Volumen sin letra de 1035 MB con 120 MB libres. D informó cero de capacidad y libre. Python 3.13.0, Git 2.52.0.windows.1 y Ollama 0.40.25. Sin comando hermes en PATH.

## Método y resultados

PowerShell, CIM y cliente temporal en memoria con http.client y psutil ya disponible. Listener exclusivo en 127.0.0.1:11434, sin chat detectado, conexiones activas ni modelos residentes al inicio. Se verificaron versión, list, show y ps. Solo se usó qwen3.5:4b local, qwen35, 4,2B, Q4_K_M, 3,3 GB, embedding 2560, máximo declarado 262144. Admite herramientas, visión y razonamiento.

Por escalón, comprobar /api/ps vacío y al menos 6 GiB disponibles. Repetir dos veces este [POST /api/chat](https://docs.ollama.com/api/chat) con timeout de socket de 120 s y dejar vencer la residencia.

```json
{"model":"qwen3.5:4b","messages":[{"role":"user","content":"Define un sensor en una frase breve."}],"stream":false,"think":false,"keep_alive":"12s","options":{"num_ctx":4096,"num_predict":64,"temperature":0.1}}
```

Solo varió num_ctx. /api/ps confirmó la ventana tras cada respuesta y size_vram cero. Sin razonamiento devuelto, 20 tokens de entrada por llamada y salidas dentro del límite. La respuesta no certifica temperatura ni el corte exacto en 64. Pares en orden frío y cálido, con frío referido a modelo ausente de RAM según Ollama. Caché del sistema sin purgar. Total y carga del servidor en segundos (ns / 10⁹), velocidad de generación según eval_count × 10⁹ / eval_duration. RAM disponible global en GiB al inicio, mínimo muestreado, fin cálido y 15 s después con ps vacío. Hilo independiente cada 0,4 s para RAM y CPU global. Los mínimos pueden omitir transitorios.

| Pedido | Efectivo | RAM | Total s | Carga s | Salida tokens | Tokens/s | Pico CPU | VRAM |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4096 | 4096 | 7,92 / 4,49 / 4,50 / 8,03 | 16,83 / 6,16 | 9,932 / 0,006 | 30 / 28 | 4,72 / 4,79 | 78,5 % | 0 B |
| 8192 | 8192 | 8,01 / 4,37 / 4,38 / 8,02 | 11,49 / 6,21 | 4,879 / 0,038 | 28 / 28 | 4,69 / 4,77 | 81,2 % | 0 B |
| 16384 | 16384 | 8,00 / 4,07 / 4,07 / 8,00 | 11,97 / 7,06 | 4,881 / 0,007 | 28 / 31 | 4,29 / 4,59 | 89,6 % | 0 B |
| 32768 | 32768 | 8,02 / 3,55 / 3,60 / 8,00 | 11,99 / 6,92 | 4,876 / 0,007 | 28 / 31 | 4,32 / 4,73 | 93,8 % | 0 B |
| 65536 | Sin probar | ≈2,49 mínima estimada | — | — | — | — | — | — |

## Dictamen · postergar por recursos

Al pasar de 16384 a 32768, size de /api/ps creció de 3661616904 a 4232042248 bytes. Proyectar el mismo costo por token para otros 32768 agrega 1,06 GiB. Restarlos de 3,55 deja 2,49 GiB, bajo la alerta operativa de 3 incluso antes de Hermes. La caída observada de 0,52 GiB entre mínimos respalda el orden de magnitud. Es una estimación lineal con carga de fondo variable. No demuestra imposibilidad física. Se detuvo antes de 65536. Nunca se alcanzó el umbral de cancelación de 2 GiB. Paginación consultada puntualmente, sin serie continua.

La mayor demora inicial coincidió con casi diez segundos de carga. En caliente las respuestas breves tardaron 6–7 s con distinta cantidad de tokens. Dos llamadas por ventana no permiten estimar latencia sostenida con entradas largas. No se llenó ninguna ventana. Tras recuperar RAM, el chat original respondió en español sobre sensores y ollama ps confirmó 4096 y 100 % CPU. Se dejó vencer su residencia normal.

## Aceleración AMD sin confirmar

Radeon integrada del 4600G, driver 31.0.21925.1001. Windows expuso uso dedicado y compartido mediante GPUAdapterMemory. Queda verificar capacidades en Administrador de tareas → Rendimiento → GPU. La memoria compartida consume RAM. A 16384 ollama ps mostró llamacpp y 100 % CPU, que indica reparto del modelo. El registro del servidor indicó exclusión de la integrada y sugirió OLLAMA_IGPU_ENABLE=1. Hay cargador Vulkan y ggml-vulkan.dll. La [lista ROCm](https://docs.ollama.com/gpu) para [Windows](https://docs.ollama.com/windows) no incluye esta APU. La presencia de bibliotecas no confirma compatibilidad efectiva del driver.

Prueba futura separada con autorización y sin usuarios activos. Comparar 4096 en una instancia temporal exclusiva de loopback con esa opción solo en su proceso frente al control CPU. Verificar selección Vulkan en registros, [reparto y contexto](https://docs.ollama.com/context-length), VRAM, RAM y velocidad. Cerrar normalmente la instancia temporal y comprobar el estado original. Sin cambios persistentes.

## Condiciones para 1B.2

Candidata [Hermes Agent v1.0.8](https://github.com/NousResearch/hermes-agent/releases/tag/v1.0.8), con [soporte nativo de Windows](https://hermesagent.com/docs/user-guide/windows-native). La [guía de proveedores](https://hermesagent.com/docs/integrations/providers) exige 64000 tokens para uso agéntico con herramientas. Propone Custom Endpoint, model.provider custom, model.base_url http://127.0.0.1:11434/v1 y model.default qwen3.5:4b, sin clave real. Verificar la ventana realmente servida por esa ruta. No asumir que hereda las opciones de /api/chat ni declarar una ventana ficticia.

Seguir con Ollama directo. Primero repetir la evaluación con más RAM disponible (objetivo estimado de 9 GiB libres o más al inicio), comprobando de nuevo el margen antes de 65536. Solo tras demostrar 65536 efectivos con holgura, evaluar entrada representativa más larga y pedir autorización de Alí para instalación manual aislada. Perfil sintético sin secretos, shell, archivos del usuario, herramientas de red, delegación, gateways, cron, mensajería ni fallback externo. Permitir únicamente inferencia local. Hermes sigue sin instalar ni validar en esta sesión.
