# ⚡ FastAPI REST API

A fully documented REST API with CRUD operations built with FastAPI.

## 🚀 Features
- Full CRUD operations (Create, Read, Update, Delete)
- Auto-generated Swagger UI docs at /docs
- Health check endpoint
- Filter tasks by status
- Built with FastAPI + Pydantic

## ⚙️ Run
```bash
pip install fastapi uvicorn pydantic
uvicorn main:app --reload --port 8000
```

## 📡 Endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /health | Health check |
| GET | /tasks | List all tasks |
| POST | /tasks | Create a task |
| GET | /tasks/{id} | Get a task |
| PUT | /tasks/{id} | Update a task |
| DELETE | /tasks/{id} | Delete a task |
| GET | /tasks/status/{status} | Filter by status |

## 📸 Swagger UI
Open http://localhost:8000/docs for interactive API documentation

## 👤 Author
Prasad Sonar — [GitHub](https://github.com/prasad-sonar-code)
