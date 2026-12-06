# Iris Full-Stack Classifier

FastAPI Iris classifier + Streamlit UI + PostgreSQL inference logging, all run with Docker Compose.

**Inputs:** sepal length, sepal width, petal length, petal width (cm)
**Classes:** setosa, versicolor, virginica

## Structure
```
.
├── compose.yaml
├── api/   (FastAPI, model training, SQLAlchemy logging, .env)
└── ui/    (Streamlit app + Dockerfile)
```

## Run
```bash
docker compose up --build
```
- UI: http://localhost:8501
- API docs: http://localhost:8000/docs
- Recent inferences (JSON): http://localhost:8000/inferences

## Verify inference records in PostgreSQL
```bash
docker compose exec db psql -U postgres -d iris -c "SELECT * FROM inferences ORDER BY id DESC LIMIT 10;"
```

## Notes
- The UI calls the API at `http://api:8000` (Compose service name, not localhost).
- `api/.env` holds `DATABASE_URL=postgresql://postgres:postgres@db:5432/iris`, matching the `db` service settings.
- Data persists in the `pgdata` named volume (`docker compose down -v` to wipe it).
