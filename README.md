<div align="center">

# 🔭 State of Knowledge Observatory

## **Un observatorio federado que conecta lo que sabes hacer con lo que Chile necesita**

**Capa coordinadora: relaciona 78 repositorios públicos con necesidades, oportunidades laborales, licitaciones y preguntas de investigación, siempre con revisión humana.**

[![Quality](https://github.com/vladimiracunadev-create/state-of-knowledge-observatory/actions/workflows/quality.yml/badge.svg?branch=main)](https://github.com/vladimiracunadev-create/state-of-knowledge-observatory/actions/workflows/quality.yml)
[![Versión](https://img.shields.io/badge/versión-0.1.0-7c5cff?style=for-the-badge)](CHANGELOG.md)
[![Repositorios](https://img.shields.io/badge/repositorios%20vinculados-78-2e8b57?style=for-the-badge)](docs/ECOSISTEMA.md)
[![Idioma](https://img.shields.io/badge/idioma-español-blue?style=for-the-badge)](README.md)
[![Licencia](https://img.shields.io/badge/licencia-MIT-3fb950?style=for-the-badge)](LICENSE)

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](pyproject.toml)
[![Sin dependencias](https://img.shields.io/badge/dependencias-0-0078D4?style=flat-square)](pyproject.toml)
[![Offline](https://img.shields.io/badge/informes-offline-222?style=flat-square)](docs/ARCHITECTURE.md)
[![Privacidad](https://img.shields.io/badge/datos%20privados-fuera%20de%20Git-d73a49?style=flat-square)](SECURITY.md)

[🌐 Informe demo](https://vladimiracunadev-create.github.io/state-of-knowledge-observatory/) · [🧭 Por qué existe](#-por-qué-existe) · [⚡ Inicio rápido](#inicio-en-5-minutos-linux-chromeos-debian-macos-o-windows) · [🔗 Ecosistema](docs/ECOSISTEMA.md) · [📂 Documentación](docs/README.md) · [🧪 Método](docs/METHODOLOGY.md) · [📐 Datos](docs/DATA-CONTRACT.md) · [🇨🇱 Chile](docs/CHILE-OPERATIONS.md) · [🛡️ Seguridad](SECURITY.md) · [🗺️ Roadmap](ROADMAP.md)

</div>

---

> [!IMPORTANT]
> **Estado: 0.1.0, entrega inicial.** Las coincidencias son heurísticas orientativas, no un ATS ni una predicción de contratación. Ninguna oportunidad puede marcarse elegible sin verificación humana. No hay bots en ejecución ni envíos automáticos.

## 🧭 Por qué existe

Quien mantiene decenas de proyectos (programas de estudio, laboratorios, herramientas, agentes) enfrenta tres problemas a la vez:

1. **Dispersión:** el trabajo vive en 78 repositorios y nadie, ni su autor, puede responder rápido «¿qué evidencia tengo para esta necesidad?».
2. **Oportunidades difíciles de verificar:** empleos, licitaciones y fondos en Chile tienen plazos, bases y requisitos que cambian; actuar sobre información sin contrastar cuesta tiempo y credibilidad.
3. **Riesgo de duplicar:** la solución fácil sería otro curso, otra plataforma o otro agente. Ya existen.

**Este repositorio no crea contenido nuevo: lo conecta.** Cada proyecto conserva su identidad y sus releases; el observatorio solo guarda el *mapa* (capacidades → repositorios), las *necesidades* y *fuentes* candidatas, y un motor explicable que cruza ambos y señala brechas, exclusiones y próximas acciones, dejando la decisión a una persona.

| Pregunta | Dónde se responde |
|---|---|
| ¿Qué sé hacer y dónde está la evidencia? | [`data/capabilities.json`](data/capabilities.json) · [Ecosistema](docs/ECOSISTEMA.md) |
| ¿Qué necesita Chile (hipótesis a validar)? | [`data/needs.json`](data/needs.json) |
| ¿Esta oportunidad es real, vigente y elegible? | [Metodología](docs/METHODOLOGY.md) · `observatory report` |
| ¿Qué me falta y qué hago esta semana? | `observatory plan` · [Operación semanal](docs/WEEKLY.md) |
| ¿Cómo se investiga y se mide esto? | [Artículo](research/ARTICLE.md) |

## 🔗 Vinculación con otros repositorios

El observatorio **referencia, no copia**. Los repositorios fuente más importantes:

| Rol | Repositorio |
|---|---|
| Estrategia curricular | [`lifelong-learning-ecosystem`](https://github.com/vladimiracunadev-create/lifelong-learning-ecosystem) |
| Estándar de afirmaciones y RAG | [`learning-path-datasets`](https://github.com/vladimiracunadev-create/learning-path-datasets) |
| Captura web (futuro) | [`universal-web-research`](https://github.com/vladimiracunadev-create/universal-web-research) |
| Normalización documental (futuro) | [`ai-dataset-foundry`](https://github.com/vladimiracunadev-create/ai-dataset-foundry) |
| Agentes con gate humano (futuro) | [`operational-ai-agents`](https://github.com/vladimiracunadev-create/operational-ai-agents) |
| Bots de observación (futuro) | [`operational-ai-bots`](https://github.com/vladimiracunadev-create/operational-ai-bots) |
| Selección de personas | [`professional-recruitment-learning-path`](https://github.com/vladimiracunadev-create/professional-recruitment-learning-path) |
| Práctica de datos | [`applied-data-analysis-and-assessment-lab`](https://github.com/vladimiracunadev-create/applied-data-analysis-and-assessment-lab) |

La tabla completa capacidad por capacidad está en [docs/ECOSISTEMA.md](docs/ECOSISTEMA.md); `validate` detecta referencias rotas.

## Inicio en 5 minutos (Linux, ChromeOS Debian, macOS o Windows)

Python >= 3.11, sin dependencias Python externas para ejecutar desde el árbol del repositorio; no requiere IA, Docker, cuenta ni conectividad para los informes.

```bash
cd state-of-knowledge-observatory
python3 -m observatory validate
python3 -m observatory report --demo --as-of 2026-12-17 --output examples/demo-report
```

Abre `examples/demo-report/index.html` en el navegador o mira el [informe demo publicado](https://vladimiracunadev-create.github.io/state-of-knowledge-observatory/) (datos sintéticos, nada postulable). En Windows usa `py -3` si no tienes `python3`. Con uv: `uv run --no-project python -m observatory validate`. No se requiere instalar el proyecto como paquete; se ejecuta desde su raíz.

## Operación real (todos los datos personales fuera de Git)

```bash
python3 -m observatory init
# Edita private/profile.json y una copia de examples/opportunities.csv
python3 -m observatory import-csv private/mis-oportunidades.csv
python3 -m observatory validate
python3 -m observatory report
python3 -m observatory plan ID_DE_OPORTUNIDAD
```

Abre `private/report/index.html`. El JSON paralelo contiene coincidencias, fuentes, evidencias candidatas, brechas y acciones. No compartas esta carpeta sin revisar su contenido. No edites la demo para incluir datos privados: usa private/. Si deseas un entorno distinto, pasa `--private RUTA` antes del subcomando.

El CSV incluido contiene ejemplos ficticios **no postulables**. No se ha hecho búsqueda de vacantes vigentes ni se ha verificado ningún plazo. Copia el archivo a private/, elimina sus filas de ejemplo y agrega oportunidades reales verificadas. Respeta las bases: las postulaciones se hacen exclusivamente por los canales y autorizaciones indicados.

## Qué coordina

| Área | Entrada | Resultado |
|---|---|---|
| Conocimiento | fuentes, afirmaciones, hipótesis, escenarios | inventario de estados y límites |
| Portafolio | 78 repositorios públicos propios al 17-12-2026 | evidencias candidatas por capacidad |
| Programas en desarrollo | derecho, metodología, escritura, currículo chileno, cuántica | registro preliminar |
| Oportunidad laboral | cargo, condiciones, fecha, requisitos y fuente | coincidencia orientativa + brechas + plan |
| Negocio y Estado | necesidad, sector, fuente, contraparte | servicios candidatos y validación |
| Prospectiva | escenarios de capacidades requeridas | prioridades de investigación y formación |
| Investigación | pregunta, evidencia, hipótesis y resultados | artículo / dossier reproducible |
| Operación | informes offline, cortes y comparaciones | seguimiento sin duplicar proyectos |

## Ciclo de coordinación

```mermaid
flowchart TD
  A[Repositorios y fuentes] --> B[Inventario y evidencia]
  C[Necesidades de Chile y oportunidades] --> D[Registro privado]
  B --> E[Mapa de capacidades]
  D --> F[Coincidencias y restricciones]
  E --> F
  F --> G[Revisión humana]
  G --> H[Postulación, propuesta o investigación autorizada]
  H --> I[Resultados y aprendizaje]
  I --> B
```

- [Índice de documentación](docs/README.md)
- [Ecosistema y repositorios vinculados](docs/ECOSISTEMA.md)
- [Cómo aportar](CONTRIBUTING.md)
- [Arquitectura y límites](docs/ARCHITECTURE.md)
- [Manual Chile, empleo y negocios](docs/CHILE-OPERATIONS.md)
- [Modelo de registros](docs/DATA-CONTRACT.md)
- [Metodología y métricas](docs/METHODOLOGY.md)
- [Plan de investigación y artículo](research/ARTICLE.md)
- [Prompt maestro](PROMPT-MAESTRO.md)
- [Roadmap](ROADMAP.md)
- [Operación semanal](docs/WEEKLY.md)

## Inventario y evolución

`data/github-inventory.json` contiene 78 repositorios públicos no forks consultados mediante GitHub el 17-12-2026. La revisión anterior identificó también 77 forks (155 públicos totales). Los forks no acreditan autoría. El inventario usa metadatos, mientras que las fichas de capacidades son correspondencias editoriales que necesitan auditoría de evidencia según el caso. No hay acceso incluido a repositorios privados.

Para cortes ulteriores, usa el exportador opcional `scripts/refresh_inventory.py` (requiere red y acceso a GitHub); nunca sobrescribe el inventario canónico.

```bash
python3 -m observatory snapshot --out private/corte-inicial.json
python3 scripts/refresh_inventory.py --owner vladimiracunadev-create --out private/corte-nuevo.json
python3 -m observatory diff private/corte-inicial.json private/corte-nuevo.json
```

Después de comprobar los resultados y revisar los proyectos retirados/renombrados, actualiza manualmente el archivo canónico y las referencias. `validate` detecta referencias de capacidades que dejan de existir.

## Estado de la entrega

Operativo local: validación estructural, importación CSV sin sobrescrituras silenciosas, informes HTML/JSON, ranking explicable, exclusiones, plan de acción, cortes y comparación de inventarios. Datos públicos de GitHub obtenidos al preparar el ZIP; exportador remoto no probado en vivo dentro del paquete. Integraciones externas se declaran como contratos y posibles desarrollos, no conexiones ya habilitadas. Sin bots en ejecución, monitorización de vacantes en tiempo real ni envío automático.

Licencia de código: MIT propuesta. Los contenidos y datos de repos ajenos conservan sus licencias; no se copian cursos ni datasets de terceros. Verifica condiciones antes de redistribuir contenidos.
