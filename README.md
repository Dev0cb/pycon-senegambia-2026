# Modern Python Tooling : uv, Ruff & ty — PyCon SeneGambia 2026

Supports du talk de **Malick BA** (35 min de présentation et démo live + 5 min de Q&A, en français).

| Fichier | Contenu |
| --- | --- |
| `modern_python_tooling_pycon_senegambia_2026.pdf` | Les slides (26) |
| `demo_project/demo_project/` | Le projet final `pricing` — tous les contrôles passent |
| `demo_project/live/` | Les fichiers des démos live (Ruff : slides 5 et 14 · ty : slide 18) |
| `demo_project/BEFORE_pricing.md` | L'état initial défaillant, avec les sorties réelles |

## Reproduire en deux minutes

Prérequis : [uv](https://docs.astral.sh/uv/) — il gère Python lui-même.

```bash
cd demo_project/demo_project
uv sync --frozen
uv run ruff check .            # All checks passed!
uv run ruff format --check .   # 4 files already formatted
uv run ty check                # All checks passed!
uv run pytest -q               # 6 passed
uv run pricing 0.10            # Total after 10% discount: 58.95 EUR
```

Versions de la préparation : uv 0.11.32, ruff 0.17.6, ty 0.0.111, pytest 9.2.0, CPython 3.12.13.

La CI (`.github/workflows/ci.yml`) rejoue ces contrôles à chaque push, avec `astral-sh/setup-uv@v10.4.0`.

## Ressources

- uv — https://docs.astral.sh/uv/
- Ruff — https://docs.astral.sh/ruff/
- ty — https://docs.astral.sh/ty/
- pytest — https://docs.pytest.org/
