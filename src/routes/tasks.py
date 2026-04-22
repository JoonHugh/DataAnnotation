from flask import Blueprint, request, jsonify
from src.app import db
from src.models.task import Task
from src.models.project import Project
from src.middleware.auth import require_auth

tasks_bp = Blueprint("tasks", __name__)


@tasks_bp.route("/projects/<int:project_id>/tasks", methods=["POST"])
@require_auth
def create_task(current_user, project_id):
    project = Project.query.get(project_id)
    if not project:
        return jsonify({"message": "Project not found"}), 404

    data = request.get_json()

    task = Task(
        title=data["title"],
        description=data.get("description"),
        priority=data.get("priority", "medium"),
        project_id=project_id,
        assignee_id=data.get("assignee_id"),
    )
    # TODO: Validate that assignee_id refers to a real user
    # TODO: Validate priority is one of the allowed values
    # TODO: Parse and validate due_date if provided

    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201


@tasks_bp.route("/tasks", methods=["GET"])
def list_tasks():
    """List all tasks. Supports filtering by status, priority, assignee."""
    # NOTE: This endpoint has no authentication - anyone can list all tasks
    status = request.args.get("status")
    priority = request.args.get("priority")
    assignee = request.args.get("assignee_id")

    query = Task.query

    if status:
        query = query.filter_by(status=status)
    if priority:
        query = query.filter_by(priority=priority)
    if assignee:
        query = query.filter_by(assignee_id=assignee)

    # TODO: Add pagination
    # TODO: Add sorting options
    tasks = query.all()
    return jsonify([t.to_dict() for t in tasks])


@tasks_bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    # NOTE: No auth required to view individual tasks
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"message": "Task not found"}), 404
    return jsonify(task.to_dict())


@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT"])
@require_auth
def update_task(current_user, task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"message": "Task not found"}), 404

    data = request.get_json()

    if "title" in data:
        task.title = data["title"]
    if "description" in data:
        task.description = data["description"]
    if "status" in data:
        task.status = data["status"]
    if "priority" in data:
        task.priority = data["priority"]
    if "assignee_id" in data:
        task.assignee_id = data["assignee_id"]
    if "due_date" in data:
        task.due_date = data["due_date"]  # BUG: Not parsing string to datetime

    db.session.commit()
    return jsonify(task.to_dict())


@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
@require_auth
def delete_task(current_user, task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"message": "Task not found"}), 404

    # TODO: Should check if current_user is the assignee or project owner
    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Task deleted"}), 200
