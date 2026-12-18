from uuid import uuid4

from models.person import Person

class User(Person):
    def __init__(self,name,email):
        super().__init__(name,email)
        self.id = str(uuid4())
        self.projects = []

    @property
    def project(self):
        return self.projects

    def add_project(self, project):
        if project.id not in self.projects:
            self.projects.append(project.id)

    def add_projects(self, project):
        self.add_project(project)

    def remove_project(self,project_id):
        if project_id in self.projects:
            self.projects.remove(project_id)

    def to_dict(self):
        return{
            "id":self.id,
            "name":self.name,
            "email":self.email,
            "projects":self.projects
        }
    def __str__(self):
     return f"user:{self.name}|email: {self.email}"
