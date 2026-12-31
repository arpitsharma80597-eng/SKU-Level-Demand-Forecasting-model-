# Project contribution notes

This is an educational forecasting project. Keep the workflow reproducible and the assumptions transparent.

## Before making changes
1. Create a Python environment and install `requirements.txt`.
2. Run `python src/run_pipeline.py` from the repository root.
3. Run `pytest -q`.

## Data rules
- Do not add personal or confidential business data.
- Clearly label generated sample data as synthetic.
- Keep column names aligned between Python, CSV files and PostgreSQL queries.

## Pull request checklist
- [ ] Pipeline runs without errors.
- [ ] Tests pass.
- [ ] Documentation and data dictionary are updated.
- [ ] AI assistance is recorded honestly in `AI_LOG.md`.
