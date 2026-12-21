# ADR 0001 · Ejecución agéntica

**Propuesta del 18 de diciembre de 2026.** Basada en la revisión fundacional 2.1. Sin instalación ni benchmarks en esta tarea.

## Estado en fase 1A

El primer adaptador directo ya existe. Inferencia local validada con `qwen3.5:4b` a 4096 tokens de contexto. Hermes continúa propuesto para 1B.

## Decisión

Primero medir conversación directa con Ollama para Windows. Qwen3.5 4B y 9B son candidatos sujetos a CPU, RAM, GPU, VRAM, espacio, calidad y latencia. Conservar ese adaptador como contingencia local.

Después evaluar Hermes Agent como servicio externo reemplazable mediante una interfaz pública soportada, posiblemente su API local. Permitiría reutilizar sesiones y gestión de contexto sin mantener un fork ni encadenar dos harnesses. Scio conservará identidad, configuración, política, conectores y datos exportables.

## Alternativas consideradas según la revisión 2.1

- DeepSeek Harness ofrece plugins sobre Cordis. La advertencia de cambios incompatibles en preview y el costo de otro ecosistema aconsejan diferirlo.
- OpenClaw tendría sentido si la mensajería multicanal se vuelve prioritaria. Sus canales y gateway amplían los permisos a controlar.
- Desarrollar todo el ciclo agéntico daría control directo pero exigiría mantener sesiones, herramientas y contexto antes de validar el diálogo.

## Condiciones de revisión

La revisión cita un mínimo aproximado de 64.000 tokens para Hermes. Verificar el requisito de la versión elegida, contexto efectivo servido por Ollama, consumo de memoria y rendimiento sostenido. No omitir la comprobación ni asumir que basta el contexto anunciado.

Si faltan recursos, compatibilidad de interfaz o aislamiento verificable, conservar diálogo directo y limitar Hermes a pruebas aisladas. Reabrir la decisión al cambiar hardware, requisitos o prioridades. La nube exige autorización separada.

## Referencias oficiales recogidas en la revisión 2.1

Enlaces conservados para evaluación posterior, sin verificación en línea en fase 0.

- [Hermes Agent](https://github.com/NousResearch/hermes-agent), [Windows](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/user-guide/windows-native.md), [proveedores y contexto](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/integrations/providers.md), [API](https://hermesagent.com/docs/user-guide/features/api-server), [MCP](https://hermesagent.com/docs/user-guide/features/mcp) y [herramientas](https://github.com/NousResearch/hermes-agent/blob/main/website/docs/reference/toolsets-reference.md).
- [Ollama en Windows](https://github.com/ollama/ollama/blob/main/docs/windows.mdx), [Qwen3.5](https://ollama.com/library/qwen3.5/tags) y [llamadas a herramientas](https://github.com/ollama/ollama/blob/main/docs/capabilities/tool-calling.mdx).
- [DeepSeek Harness](https://github.com/deepseek-ai/deepseek-harness), [OpenClaw](https://github.com/openclaw/openclaw) y [DeepSeek API](https://api-docs.deepseek.com/quick_start/pricing/) como referencia remota futura.

## Fase 1B.1 · 2026-12-21

La [medición](../HERMES-FEASIBILITY.md) alcanzó 32768 efectivos por CPU. La proyección a 65536 deja unos 2,49 GiB disponibles. Se mantiene la propuesta y el diálogo directo. Antes de instalar Hermes, demostrar margen a 65536 y obtener autorización de Alí. La decisión requiere además aislamiento y rendimiento comprobados.
