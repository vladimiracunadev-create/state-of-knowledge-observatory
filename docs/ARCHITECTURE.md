# Arquitectura no invasiva

El observatorio es una capa de integración y decisión, no la fuente canónica de cursos ni el dueño de otros repositorios.

| Componente | Proyecto de origen | Estado aquí |
|---|---|---|
| Estrategia curricular | lifelong-learning-ecosystem | vínculo, no duplicación |
| Método científico | ai-augmented-learning-and-research-program | referencia de formación |
| Historia de la ciencia | nobel-knowledge-program | fuente candidata |
| Captura web | universal-web-research | adaptador futuro, no se invoca |
| Normalización documental | ai-dataset-foundry | contrato futuro |
| Afirmaciones y RAG | learning-path-datasets | estándar de referencia; no se copia el dataset |
| Práctica | applied-data-analysis-and-assessment-lab | evidencia documental |
| Agentes | operational-ai-agents | futuras tareas delegables con gate humano |
| Bots | operational-ai-bots | futuros jobs de observación, no habilitados |
| Plugins | agentic-plugins-toolkit | composición futura |

Contrato propuesto para adaptadores: importar JSON local con origen, fecha, hash cuando se disponga, licencia, revisión y ruta; validar; guardar como candidato; revisión humana; exportar. No se ejecuta código remoto ni se descargan clases automáticamente. Usar solo credenciales de lectura y permisos mínimos si se construye integración.

Frontera pública: catálogo, documentación, casos sintéticos, resultados autorizados. Frontera privada: CV, RUT, contactos, ofertas, expediente de postulación, cotizaciones, documentos de clientes, propuestas y estados reales. No introducir estas variables en CI ni GitHub Pages.

El dashboard generado usa escaping HTML, no JS remoto, no cookies, no CDN. Mantenerlo estático evita consumir RAM adicional en Chromebook. JSON es la salida estructurada para futuras integraciones.
