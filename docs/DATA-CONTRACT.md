# Contrato de datos 0.1

- github-inventory.json: owner, observed_on ISO, scope, repositories[] (id, repo, URL HTTPS, default_branch, archived, visibility). Metadata observada no equivale a auditoría.
- preliminary.json: id, name, state, area, purpose, source. No asignar URL inventada.
- capabilities.json: id, name, tags, repositories[], offer. Referencias a inventario; capacidades candidatas, no acreditación.
- knowledge.json: id, topic, state (accumulated/current/emerging/required), claim, source, observed_on, evidence, review, capabilities[], limitations. Hipótesis y escenarios permanecen pending.
- needs.json: id, sector, need, tags, state, validation. Necesidades iniciales hipotéticas.
- sources.json: id, name, URL, type, state, use. Candidatas por defecto.
- private/profile.json: target_roles, tags, location, work_modes, note. Editable y privado.
- private/opportunities.json / CSV: id, title, kind, organization, source_url, observed_on, deadline, verification, status, tags, requirements, blocking_requirements, next_action. Tags en CSV separados por punto y coma. Campos de cierre vacíos bloquean empleos/licitaciones/financiamiento hasta revisión. verification=verified solo después de apertura y contraste humanos; es una declaración y no una comprobación automática.
- report.json: evaluación trazable por fecha, score, restricciones, brechas, proyectos candidatos, necesidades y fuentes.

No poner datos personales en data/ ni en examples/. Para tracking de postulaciones, modificar el JSON privado conservando ID, fuentes y fecha; si cambian bases, volver a revisar. No usar notas de terceros para inferir competencias personales.
