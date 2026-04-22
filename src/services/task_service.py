from src.models.task import Task
from src.app import db
from datetime import datetime


class TaskService:
    """Service layer for task operations."""

    VALID_STATUSES = ["todo", "in_progress", "done"]
    VALID_PRIORITIES = ["low", "medium", "high", "critical"]

    @staticmethod
    def get_overdue_tasks(project_id=None):
        """Get all tasks past their due date that aren't done."""
        query = Task.query.filter(
            Task.due_date < datetime.utcnow(),
            Task.status != "done"
        )
        if project_id:
            query = query.filter_by(project_id=project_id)
        return query.all()

    @staticmethod
    def validate_status_transition(current_status, new_status):
        """Validate that a status transition is allowed.
        
        Allowed transitions:
        - todo -> in_progress
        - in_progress -> done
        - in_progress -> todo (send back)
        - done -> todo (reopen)
        """
        allowed = {
            "todo": ["in_progress"],
            "in_progress": ["done", "todo"],
            "done": ["todo"],
        }
        return new_status in allowed.get(current_status, [])

    @staticmethod
    def get_project_stats(project_id):
        """Get task statistics for a project."""
        # TODO: Implement this - should return counts by status and priority
        pass

    @staticmethod
    def bulk_assign(task_ids, assignee_id):
        """Assign multiple tasks to a user at once."""
        # TODO: Implement this
        pass

    @staticmethod
    def notify_assignee(task, old_assignee_id):
        """Send notification when task is reassigned."""
        # TODO: Implement notification system
        # For now, just log it
        print(f"Task '{task.title}' reassigned from user {old_assignee_id} to {task.assignee_id}")
