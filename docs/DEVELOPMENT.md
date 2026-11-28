# Development workflow

## Branches

- `main`: stable, reviewed baseline.
- `develop`: integration branch after it is established.
- `feature/<name>`: new capabilities.
- `fix/<name>`: isolated repairs.

## Pull requests

- Keep each PR scoped to one milestone or cohesive change.
- Include tests and documentation for behavior changes.
- Run formatting, linting, and tests before requesting review.
- Do not merge failing or unverified changes.
- Do not modify ML4T or AI_STOCK_ANALYZER as part of this project.

## Local setup

Use Python 3.12 in a dedicated virtual environment. Do not change the system
Python installation.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
pytest
ruff check .
ruff format --check .
```

The official TensorTrade runtime installation is intentionally deferred until
its upstream commit and compatible dependency set have been pinned and tested.
