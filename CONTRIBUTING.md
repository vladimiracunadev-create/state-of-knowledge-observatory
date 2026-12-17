# Cómo aportar

1. Lee [AGENTS.md](AGENTS.md), [DATA-CONTRACT](docs/DATA-CONTRACT.md) y [METHODOLOGY](docs/METHODOLOGY.md).
2. Nunca subas datos personales: todo lo privado vive en `private/` (ignorado por Git).
3. Ninguna oportunidad sin verificar humana puede quedar como elegible; las fuentes nuevas entran como *candidatas* y requieren contraste.
4. Cualquier uso de IA, agente o bot deja trazabilidad y requiere aprobación humana antes de acciones externas.
5. Antes de proponer cambios:

```bash
python3 -m observatory validate
python3 -m unittest discover -s tests -v
```

6. Documenta el cambio en [CHANGELOG](CHANGELOG.md).
