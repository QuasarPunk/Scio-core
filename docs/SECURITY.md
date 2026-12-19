# Seguridad

## Alcance actual

La CLI se ejecuta localmente. Solo chat inicia conexiones hacia Ollama en loopback con un tag fijo. Mantiene historial en RAM. Scio no escucha en puertos, ejecuta herramientas, lee documentos del usuario ni persiste conversaciones. El operador debe verificar el listener y el modelo local antes de usar chat. Las reglas siguientes son requisitos para futuras integraciones. Aún no existe un motor de permisos.

## Política prevista

- Denegar por defecto. Aislar procesos, limitar rutas, red, tiempo y permisos del sistema operativo. Prohibir terminal agéntica irrestricta.
- Tratar documentos y respuestas externas como datos no confiables. Su contenido jamás autoriza una operación.
- Antes de escribir o causar efectos externos, mostrar acción, destino y cambios. Pedir confirmación específica y volver a solicitarla si cambia el alcance.
- Mantener secretos fuera de Git y separados del contexto del modelo. Registrar decisiones y errores con datos sensibles redactados. Revisar archivos antes de agregarlos, incluso con reglas de exclusión.
- Mantener ejecución local y servidores sin exposición externa. Cualquier nube futura requiere consentimiento explícito, límites de datos y presupuesto. Sin conmutación automática.
- Antes de conectar Hermes a datos reales, probar un perfil aislado sin secretos. Desactivar terminal, archivos, navegador, red, delegación, ejecución y tareas programadas innecesarias. Verificar que ninguna vía pueda eludir la pasarela de Scio. Si falla, mantenerlo limitado a pruebas sintéticas.
