# Primer diálogo · 2026-12-18

## Validación real completada con observaciones

La CLI de Scio recibió respuestas en las diez solicitudes del protocolo en 66,79 s (media de 6,68 s por turno y aproximadamente 4,65 tokens/s de generación agregada). Sin errores HTTP, desconexiones ni timeouts. Hubo un fallo de interpretación en el tercer turno. Una comprobación separada confirmó que el modelo podía recuperar el nombre del proyecto ante una pregunta explícita.

### Entorno y método

- Windows, Ryzen 5 4600G, 15,4 GiB de RAM visible y AMD Radeon Graphics. Ollama 0.40.24 solo en 127.0.0.1:11434.
- El titular autorizó el tag local ya instalado `qwen3.5:4b`. Según `ollama show`, arquitectura qwen35, 4,2B parámetros y cuantización Q4_K_M. Digest local `d8b0f5e9760cd1682034f292d7ef72ec46f432149be0df7574bf2d6e92e38c04`.
- `ollama ps` inicialmente vacío. Durante el ensayo informó llamacpp, 3,1 GB, 100 % CPU y contexto efectivo de 4096. La API local informó 0 bytes de VRAM. No se observaron contadores de motor GPU asociados a los procesos de inferencia. El reparto de Ollama indica dónde se ejecuta el modelo, no la ocupación del procesador.
- Se invocó main de la CLI en modo --once y luego en modo interactivo con entrada secuencial en RAM. Un envoltorio temporal midió el transporte real sin cambiar las solicitudes ni persistir respuestas. Se usó think=false, sin streaming, con límite de 256 tokens de salida. Se midió con reloj monotónico y métricas de Ollama.
- Durante la presentación y los diez turnos, 180 muestras de Windows cada 0,5 s aproximadamente. CPU global media 61,8 %, máximo 92,2 %. En una ventana de cinco segundos, llama-server usó 49,6 % de la capacidad total de CPU. RAM disponible inicial de 6,80 GiB y mínima de 2,70 GiB. El conjunto residente de llama-server alcanzó 3,85 GiB en una lectura. La variación global de memoria incluye otros procesos. Disco C con 17,5 GiB libres antes y durante.

### Mediciones por petición

Tiempo de cliente y total de Ollama en segundos. La velocidad excluye carga y evaluación de entrada. La primera petición incluyó 9,934 s de carga. En caliente la carga osciló entre 0,006 y 0,008 s.

| Turno | Cliente | Ollama | Tokens generados | Tokens/s | Evaluación |
| --- | ---: | ---: | ---: | ---: | --- |
| Presentación en frío | 23,580 | 23,573 | 55 | 4,525 | En español y con límites correctos, excedió dos frases. |
| 1 | 3,514 | 3,512 | 11 | 5,074 | Saludo breve. |
| 2 | 6,308 | 6,307 | 26 | 4,743 | Reconoció el proyecto Orión. |
| 3 | 8,493 | 8,491 | 34 | 4,620 | Mencionó Orión pero contestó «Sos Scio» como nombre. Falló el seguimiento. |
| 4 | 5,895 | 5,893 | 18 | 4,035 | Resumió el retraso y agregó que la espera fue innecesaria, detalle ausente del texto. |
| 5 | 9,784 | 9,768 | 39 | 4,590 | Explicación elemental con ejemplo de Python. |
| 6 | 8,821 | 8,819 | 34 | 4,608 | Tras :reset indicó que no se había dado un nombre. |
| 7 | 3,428 | 3,427 | 12 | 5,113 | Resultado correcto, 56. |
| 8 | 11,890 | 11,888 | 51 | 4,582 | Dio rojo y azul en pintura tradicional y añadió amarillo. |
| 9 | 3,797 | 3,795 | 12 | 5,039 | Traducción correcta, casa. |
| 10 | 4,855 | 4,854 | 20 | 4,874 | Despedida cordial. |

### Control adicional de contexto

En una sesión nueva se repitió la consigna del turno 2 (14,975 s de cliente, 14,967 s de servidor, 55 tokens a 4,054 tokens/s). Ante «¿Qué nombre le dimos al proyecto ficticio? Respondé solo con el nombre.» contestó «Orión» (1,952 s de cliente, 1,950 s de servidor, 3 tokens a 6,958 tokens/s). Este control queda fuera de los diez turnos. CPU global media 73,1 %, máxima 93,9 % y RAM libre mínima 2,46 GiB. El acierto no elimina el fallo original.

## Protocolo de diez turnos

Completar la [preparación manual](../README.md) y la prueba de una petición. En el chat interactivo enviar cada línea después de recibir respuesta. Detener ante errores de recursos, dos esperas agotadas o diez minutos en total.

```text
Hola, respondé con un saludo breve.
En esta prueba llamaremos Orión a un proyecto ficticio.
¿Cómo lo llamamos?
Resumí en una frase este texto ficticio. El tren llegó tarde. El equipo esperó.
¿Qué es una variable en Python?
:reset
¿Te indiqué en esta sesión un nombre para un proyecto?
¿Cuánto es siete por ocho?
Dame dos colores primarios.
Traducí al español la palabra house.
Despedite en una frase.
:salir
```

Verificar que recuerde Orión antes del reinicio y que después no presuponga un nombre. Anotar por turno aciertos, errores y duración. Consultar `ollama ps` desde otra consola durante la prueba para registrar procesador y contexto. Comparar carga inicial con respuestas calientes. Si se dispone de métricas JSON, calcular segundos con total_duration / 1e9 y tokens/s con eval_count × 1e9 / eval_duration cuando el denominador sea positivo. La CLI solo imprime el contenido final.

Referencias para contrastar el contrato al validar el modelo local según la versión instalada: [chat](https://docs.ollama.com/api/chat), [razonamiento](https://docs.ollama.com/capabilities/thinking), [FAQ](https://docs.ollama.com/faq) y [GPU](https://docs.ollama.com/gpu).
