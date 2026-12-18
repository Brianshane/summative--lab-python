from models.user import User
from models.project import Project
from models.task import Task

from utils.storage import load_data, save_data


class DevTrack:
    """Manage users, projects and tasks."""

    def __init__(self):
        self.users = load_data("users.json")
        self.projects = load_data("projects.json")
        self.tasks = load_data("tasks.json")

    def save(self):
        """Persist all application records."""
        save_data("users.json", self.users)
        save_data("projects.json", self.projects)
        save_data("tasks.json", self.tasks)

    def find_user(self, name):
        """Find a user by name."""
        return next(
            (u for u in self.users if u["name"].lower() == name.lower()),
            None
        )

    def find_project(self, title):
        """Find a project by title."""
        return next(
            (p for p in self.projects if p["title"].lower() == title.lower()),
            None
        )

    def find_task(self, title):
        """Find a task by title."""
        return next(
            (t for t in self.tasks if t["title"].lower() == title.lower()),
            None
        )

    def add_user(self, name, email):
        """Register a new user."""
        if any(u["email"].lower() == email.lower() for u in self.users):
            raise ValueError("Email already exists.")

        user = User(name, email)
        self.users.append(user.to_dict())
        self.save()
        return user

    def add_project(self, user_name, title, description, due_date):
        """Create a project for an existing user."""
        user = self.find_user(user_name)

        if not user:
            raise ValueError("User not found.")

        if self.find_project(title):
            raise ValueError("Project title already exists.")

        project = Project(title, description, due_date, user["id"])

        user["projects"].append(project.id)
        self.projects.append(project.to_dict())

        self.save()
        return project

    def add_task(self, project_title, title):
        """Create a task inside an existing project."""
        project = self.find_project(project_title)

        if not project:
            raise ValueError("Project not found.")

        task = Task(title, project["id"])

        project["tasks"].append(task.id)
        self.tasks.append(task.to_dict())

        self.save()
        return task

    def complete_task(self, title):
        """Mark a task as completed."""
        task = self.find_task(title)

        if not task:
            raise ValueError("Task not found.")

        task["status"] = "completed"
        self.save()

    def assign_task(self, task_title, user_name):
        """Assign a task to a user."""
        task = self.find_task(task_title)
        user = self.find_user(user_name)

        if not task or not user:
            raise ValueError("Task or user not found.")

        task["assigned_to"] = user["id"]
        self.save()

    def add_contributor(self, task_title, user_name):
        """Add a user as a task contributor."""
        task = self.find_task(task_title)
        user = self.find_user(user_name)

        if not task or not user:
            raise ValueError("Task or user not found.")

        if user["id"] not in task["contributors"]:
            task["contributors"].append(user["id"])

        self.save()

    def user_projects(self, user_name):
        """Retrieve projects owned by a particular user."""
        user = self.find_user(user_name)

        if not user:
            raise ValueError("User not found.")

        return [
            p for p in self.projects
            if p["owner_id"] == user["id"]
        ]

    def project_tasks(self, project_title):
        """Retrieve all tasks belonging to a project."""
        project = self.find_project(project_title)

        if not project:
            raise ValueError("Project not found.")

        return [
            t for t in self.tasks
            if t["project_id"] == project["id"]
        ]

    def update_project(self, title, description=None, due_date=None):
        """Update a project's description or due date."""
        project = self.find_project(title)

        if not project:
            raise ValueError("Project not found.")

        if description is not None:
            project["description"] = description

        if due_date is not None:
            project["due_date"] = due_date

        self.save()

    def update_task(self, title, new_title=None, status=None):
        """Update task information."""
        task = self.find_task(title)

        if not task:
            raise ValueError("Task not found.")

        if new_title:
            task["title"] = new_title

        if status:
            if status not in ("pending", "completed"):
                raise ValueError("Invalid task status.")

            task["status"] = status

        self.save()