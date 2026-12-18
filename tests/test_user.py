from models.user import User

def test_user_creation():
    user  = User("alex","alex@gmail.com")

    assert user.name == "alex"
    assert user.email =="alex@gmail.com"
    assert user.projects == []


def test_user_add_project():
    user = User("alex","alex@gmail.com")

    class MockProject:
        id = "project-001"

    project =MockProject()

    user.add_project(project)

    assert"project-001" in user.project
