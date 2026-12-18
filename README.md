# Full Stack Project Template

This project is a full-stack application with a React frontend and a FastAPI backend.

## Project Structure

- `frontend/`: Contains the React (Vite + TS) application.
- `backend/`: Contains the FastAPI application with a domain-driven structure.
- `infra/`: Contains the `docker-compose.yml` for infrastructure (PostgreSQL, pgAdmin).

## How to Run

### 1. Start the Database

First, you need to start the PostgreSQL database and pgAdmin using Docker.

```bash
cd infra
docker compose up -d
```

- PostgreSQL will be running on `localhost:5432`.
- pgAdmin will be accessible at `http://localhost:3030`.

### 2. Set up the Backend

a. **Create a virtual environment and install dependencies:**

```bash
cd ../backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

b. **Create a `.env` file:**

Before running the backend, create a `.env` file in the `backend` directory.

```bash
cp .env.example .env
```

This file holds the database and JWT secrets.

If you see `asyncpg.exceptions.InvalidPasswordError`, your running PostgreSQL data volume was likely initialized with a different password. In local development, reset and recreate DB data:

```bash
cd ../infra
docker compose down -v
docker compose up -d
```

Then restart the backend.

c. **Run the FastAPI server:**

The server will start, and automatically create the necessary database tables on startup.

```bash
python uvicorn_run.py
```

- The backend API will be running on `http://127.0.0.1:8000`.
- You can access the OpenAPI docs at `http://127.0.0.1:8000/docs`.

### 3. Set up the Frontend

a. **Install dependencies:**

```bash
cd ../frontend
npm install
```

b. **Run the Vite development server:**

```bash
npm run dev
```

- The frontend application will be running on `http://localhost:5173`.

### 4. Access the Application

- Open your browser and navigate to `http://localhost:5173`.
- You can create a new user account using the "Sign Up" form.
- After signing up, you can log in to receive a JWT token, which is stored in local storage.

### Tech Stack

- **Frontend:** React, Vite, TypeScript, Tailwind CSS, Material-UI, Axios
- **Backend:** FastAPI, Python 3.10+, SQLAlchemy 2.0 (async), Pydantic
- **Database:** PostgreSQL (via Docker)
- **Authentication:** JWT
