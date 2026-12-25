# Contributing to ECOMERE

Thank you for helping build climate intelligence for human welfare.

## Before contributing
1. Read the README and this guide.
2. Search existing issues and pull requests.
3. Open an issue before large changes.
4. Never commit credentials, personal data or restricted datasets.
5. Check dataset/document licenses before use.
6. Never present synthetic demo values as measured outcomes.

## Local setup

Backend:
```bash
cd backend
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

## Workflow
1. Fork the repository.
2. Create a focused branch from `main`.
3. Make a small, scoped change.
4. Add/update tests and documentation.
5. Run checks locally.
6. Push your branch and open a PR against `Payal29037/ECOMERE:main`.
7. Respond constructively to review feedback.

Branch examples: `feature/add-worldpop-adapter`, `fix/nasa-date-validation`,
`docs/data-provenance`, `test/scenario-optimizer`.

Commit examples:
- `feat(data): add WorldPop adapter`
- `fix(api): validate climate date range`
- `docs: explain dataset provenance`

## Quality expectations
- Document data source, license, units, spatial/temporal resolution and uncertainty.
- Distinguish observations, estimates, simulations and verified outcomes.
- Document ML training data, evaluation and limitations.
- Keep factual AI answers traceable to evidence.
- Include reproducible test instructions.

## Pull request checklist
- [ ] Change has a clear purpose.
- [ ] Tests added or updated.
- [ ] Documentation updated.
- [ ] No secrets or restricted data committed.
- [ ] Data provenance and license documented.
- [ ] Synthetic values clearly labeled.
