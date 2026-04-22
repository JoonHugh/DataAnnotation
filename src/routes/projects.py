from flask import Blueprint, request, jsonify
from src.app import db
from src.models.project import Project, project_schema, projects_schema
from src.middleware.auth import require_auth

projects_bp = Blueprint("projects", __name__)


@projects_bp.route("/projects", methods=["POST"])
@require_auth
def create_project(current_user):
    data = request.get_json()

    project = Project(
        name=data["name"],
        description=data.get("description", ""),
        owner_id=current_user.id,
    )

    db.session.add(project)
    db.session.commit()

    return jsonify(project_schema.dump(project)), 201


@projects_bp.route("/projects", methods=["GET"])
@require_auth
def list_projects(current_user):
    projects = Project.query.all()
    # TODO: Filter projects by user membership/ownership
    # TODO: Add pagination
    return jsonify(projects_schema.dump(projects))


@projects_bp.route("/projects/<int:project_id>", methods=["GET"])
@require_auth
def get_project(current_user, project_id):
    project = Project.query.get(project_id)
    if not project:
        return jsonify({"error": "Project not found"}), 404

    return jsonify(project_schema.dump(project))


@projects_bp.route("/projects/<int:project_id>", methods=["PUT"])
@require_auth
def update_project(current_user, project_id):
    project = Project.query.get(project_id)
    if not project:
        return jsonify({"error": "Project not found"}), 404

    # NOTE: No ownership check - any authenticated user can update any project
    data = request.get_json()

    if "name" in data:
        project.name = data["name"]
    if "description" in data:
        project.description = data["description"]
    if "status" in data:
        project.status = data["status"]

    db.session.commit()
    return jsonify(project_schema.dump(project))


@projects_bp.route("/projects/<int:project_id>", methods=["DELETE"])
@require_auth
def delete_project(current_user, project_id):
    project = Project.query.get(project_id)
    if not project:
        return jsonify({"error": "Project not found"}), 404

    db.session.delete(project)
    db.session.commit()

    return "", 204
