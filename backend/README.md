# FastAPI and PostgreSQL (Docker)

This folder contains a FastAPI app backed by PostgreSQL. It currently stores users with an `id` and `name`.

Start the API and database from the project root:

```bash
docker compose up --build
```

Create a user:

```bash
curl -X POST http://localhost:8000/users \\
	-H 'Content-Type: application/json' \\
	-d '{"name":"Alex"}'
```

List users:

```bash
curl http://localhost:8000/users
```

The API documentation is available at http://localhost:8000/docs.

PostgreSQL data is stored in the `postgres_data` Docker volume. `docker compose down` keeps the data; `docker compose down -v` deletes it.
