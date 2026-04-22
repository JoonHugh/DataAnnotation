# TaskFlow API

A lightweight task management REST API built with Flask.

## Overview

TaskFlow lets teams create projects, assign tasks, and track progress. It supports user accounts, project workspaces, and task assignments with priorities.

## Setup

```bash
pip install -r requirements.txt
python run.py
```

The server runs on port 5000 by default.

## API Endpoints

### Users
- `POST /api/users` - Create a new user
- `GET /api/users/<id>` - Get user profile
- `PUT /api/users/<id>` - Update user profile
- `DELETE /api/users/<id>` - Delete user account

### Projects
- `POST /api/projects` - Create project
- `GET /api/projects` - List all projects
- `GET /api/projects/<id>` - Get project details

### Tasks
- `POST /api/projects/<id>/tasks` - Create task in project
- `GET /api/tasks` - List tasks (supports filtering)
- `PUT /api/tasks/<id>` - Update task
- `DELETE /api/tasks/<id>` - Delete task

## Authentication

The API uses token-based authentication. Include the token in the `Authorization` header:

```
Authorization: Bearer <token>
```

## Task Priorities

Tasks support priority levels: `low`, `medium`, `high`, `critical`

## Status Codes

The API returns standard HTTP status codes. All error responses include a `message` field.

## Database

Uses SQLite for development. See `config/` for database settings.

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `FLASK_ENV` | Environment mode | `development` |
| `DATABASE_URL` | Database connection string | `sqlite:///taskflow.db` |
| `SECRET_KEY` | App secret key | `dev-secret-key` |
