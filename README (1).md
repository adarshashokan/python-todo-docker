# Python Todo App 📝

A simple Todo web application built with Flask and containerised with Docker Compose.

## Features
- ✅ Add new tasks
- 👁️ View all tasks
- ✔️ Mark tasks as completed
- 🗑️ Delete tasks

## Project Structure
```
python-todo-app/
├── app.py                  # Flask application
├── requirements.txt        # Python dependencies
├── Dockerfile              # Docker image definition
├── docker-compose.yml      # Docker Compose config
├── .gitignore
└── templates/
    └── index.html          # Frontend UI
```

## Running with Docker Compose

```bash
docker compose up --build
```

Then open your browser at: **http://localhost:5000**

## Running Locally (without Docker)

```bash
pip install -r requirements.txt
python app.py
```

## GitHub Setup

```bash
git init
git add .
git commit -m "Initial commit - Python Todo App with Docker Compose"
git remote add origin https://github.com/<your-username>/python-todo-docker.git
git branch -M main
git push -u origin main
```
