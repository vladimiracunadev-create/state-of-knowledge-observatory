# Ecosistema: cómo se vincula el observatorio con los otros repositorios

> El observatorio **no copia ni reemplaza** a ningún repositorio: los *referencia* por identificador (`data/capabilities.json` → `data/github-inventory.json`) y `python3 -m observatory validate` falla si una referencia deja de existir.

Cada fila es una **capacidad candidata**: una correspondencia editorial entre lo que un repositorio publica y lo que una necesidad u oportunidad podría requerir. No acredita dominio, certificación ni resultados; la evidencia se audita caso por caso (ver [METODOLOGÍA](METHODOLOGY.md)).

## Capacidades y repositorios de origen

| Capacidad | Qué podría ofrecerse | Repositorios fuente |
|---|---|---|
| **Arquitectura y desarrollo de sistemas** (`software`) | Diagnóstico, diseño y modernización incremental de sistemas | [`modern-software-engineering-program`](https://github.com/vladimiracunadev-create/modern-software-engineering-program), [`database-systems-labs`](https://github.com/vladimiracunadev-create/database-systems-labs), [`problem-driven-systems-lab`](https://github.com/vladimiracunadev-create/problem-driven-systems-lab) |
| **Datos, analítica e interoperabilidad** (`data`) | Control de calidad de datos, indicadores, integraciones y tableros | [`applied-data-analysis-and-assessment-lab`](https://github.com/vladimiracunadev-create/applied-data-analysis-and-assessment-lab), [`python-data-science-program`](https://github.com/vladimiracunadev-create/python-data-science-program), [`universal-api-orchestrator`](https://github.com/vladimiracunadev-create/universal-api-orchestrator) |
| **IA y automatización responsable** (`ai`) | Prototipos acotados de IA, evaluación y automatización con supervisión | [`artificial-intelligence-evolution-program`](https://github.com/vladimiracunadev-create/artificial-intelligence-evolution-program), [`operational-ai-agents`](https://github.com/vladimiracunadev-create/operational-ai-agents), [`operational-ai-bots`](https://github.com/vladimiracunadev-create/operational-ai-bots), [`ai-dataset-foundry`](https://github.com/vladimiracunadev-create/ai-dataset-foundry), [`learning-path-datasets`](https://github.com/vladimiracunadev-create/learning-path-datasets) |
| **Formación y tecnología educativa** (`education`) | Diseño de recursos formativos, capacitación y apoyo técnico a evaluación | [`lifelong-learning-ecosystem`](https://github.com/vladimiracunadev-create/lifelong-learning-ecosystem), [`chilean-school-learning-path`](https://github.com/vladimiracunadev-create/chilean-school-learning-path), [`education-pedagogy-learning-sciences-program`](https://github.com/vladimiracunadev-create/education-pedagogy-learning-sciences-program), [`psychometrics-and-assessment-program`](https://github.com/vladimiracunadev-create/psychometrics-and-assessment-program) |
| **Seguridad y continuidad operativa** (`security`) | Diagnóstico no invasivo y recomendaciones de hardening con autorización | [`modern-cybersecurity-program`](https://github.com/vladimiracunadev-create/modern-cybersecurity-program), [`rootcause-windows-inspector`](https://github.com/vladimiracunadev-create/rootcause-windows-inspector), [`rootcause-linux-inspector`](https://github.com/vladimiracunadev-create/rootcause-linux-inspector), [`multi-cloud-engineering-program`](https://github.com/vladimiracunadev-create/multi-cloud-engineering-program) |
| **Investigación aplicada y documentación** (`research`) | Revisión documental, análisis exploratorio e informes trazables | [`ai-augmented-learning-and-research-program`](https://github.com/vladimiracunadev-create/ai-augmented-learning-and-research-program), [`universal-web-research`](https://github.com/vladimiracunadev-create/universal-web-research), [`nobel-knowledge-program`](https://github.com/vladimiracunadev-create/nobel-knowledge-program), [`cliodynamics-and-social-systems-program`](https://github.com/vladimiracunadev-create/cliodynamics-and-social-systems-program) |
| **Gestión, empresa y procesos** (`business`) | Levantamiento de procesos, diseño de soluciones y evaluación de viabilidad | [`modern-business-creation-program`](https://github.com/vladimiracunadev-create/modern-business-creation-program), [`empresa-operativa-chile`](https://github.com/vladimiracunadev-create/empresa-operativa-chile), [`executive-leadership-founder-program`](https://github.com/vladimiracunadev-create/executive-leadership-founder-program), [`finance-and-banking-evolution-program`](https://github.com/vladimiracunadev-create/finance-and-banking-evolution-program) |

## Líneas preliminares (sin repositorio todavía)

Declaradas por el titular el 2026-12-17; no tienen URL y no se les asigna ninguna inventada.

| Línea | Área | Propósito |
|---|---|---|
| Derecho | derecho | Comprensión jurídica, obligaciones, relaciones laborales y regulación; no asesoría habilitante. |
| Formación de metodólogos | investigacion | Diseño, evaluación y validación de investigaciones y proyectos. |
| Cómo ser escritor | humanidades | Escritura, creatividad, edición y publicación. |
| Nuevo conocimiento para el currículo de Chile | educacion | Analizar brechas curriculares y escenarios futuros, sin sustituir el currículo oficial. |
| Computación cuántica | ciencia | Explorar fundamentos, tecnologías y aplicaciones emergentes. |

## Componentes de integración futura

Ver la tabla de [ARQUITECTURA](ARCHITECTURE.md): `lifelong-learning-ecosystem`, `learning-path-datasets`, `universal-web-research`, `ai-dataset-foundry`, `operational-ai-agents`, `operational-ai-bots`, `agentic-plugins-toolkit`. Hoy son vínculos documentales; ningún código remoto se ejecuta.

## Inventario completo

`data/github-inventory.json` registra 78 repositorios públicos no fork del propietario al 2026-12-17. Para actualizarlo: `scripts/refresh_inventory.py` (ver [README](../README.md#inventario-y-evolución)).
