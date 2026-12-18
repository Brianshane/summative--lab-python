from models.user import User
from models.project import Project
from models.task import Task


def test_user_creation():
    user = User("Alex", "alex@gmail.com")

    assert user.name == "Alex"
    assert user.email == "alex@gmail.com"
    assert user.projects == []


def test_project_creation():
    project = Project(
        "DevTrack",
        "CLI application",
        "2027-01-30",
        "user-001"
    )

    assert project.title == "DevTrack"
    assert project.tasks == []


def test_task_completion():
    task = Task("Build CLI", "project-001")

    task.complete()

    assert task.status == "completed"


def test_task_contributors():
    task = Task("Build CLI", "project-001")

    task.add_contributor("user-001")
    task.add_contributor("user-002")

    assert len(task.contributors) == 2