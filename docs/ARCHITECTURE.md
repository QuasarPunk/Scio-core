# Arquitectura

## Implementado en fase 0

`python -m scio` entra por `__main__.py`. La CLI usa argparse y la versión de `scio/__init__.py`. El estado describe la compilación actual sin sondear hardware ni servicios.

## Diseño previsto

```text
PC Windows 11 (cliente local)       Dorsett (cliente opcional)
            |                              |
            +--------> Scio Core <---------+
                       | identidad, configuración, política
                       | estado canónico exportable (SQLite)
                       |
                       +-- diálogo directo ----------> Ollama
                       +-- adaptador Hermes externo -> Ollama
                       +-- pasarela de herramientas -> conectores
```

El núcleo residirá inicialmente en la PC y podrá migrar con su configuración y datos. Dorsett (Raspberry Pi 5) podrá desconectarse o actuar como nodo auxiliar sin interrumpir el núcleo.

Por turno se elegirá una ruta de diálogo. Ollama ejecutará el modelo local. El adaptador directo dará una referencia y una vía de contingencia. Hermes gestionaría su ciclo agéntico, contexto y sesiones mediante una interfaz pública compatible por validar. Los datos importantes deberán poder recuperarse desde Scio aunque se descarte la sesión de Hermes.

Las solicitudes de herramientas pasarán por validación de esquema, permisos, alcance y confirmación antes de ejecutar un conector acotado. El resultado estructurado volverá al diálogo con registro redactado. MCP será opcional si conserva esos límites.

FastAPI y la web se estudiarán después de validar el núcleo. Ninguna interfaz de red está implementada. Ver [seguridad](SECURITY.md) y [ADR 0001](adr/0001-agent-runtime.md).
