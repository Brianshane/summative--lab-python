from uuid import uuid4

class Task:
    def __init__(self,title,project_id,assigned_to =None):
        self.id =str(uuid4())
        self.title =title
        self.status = "pending"
        self.project_id = project_id
        self.assgned_to = self.assgned_to
        self.contributors = []

    def add_contributors(self,user_id):
        if user_id not in self.contributors:
            self.contributors.append(user_id)

    def complete(self):
        self.status ="completed"

    def to_dict(self):
        return{
            "id":self.id,
            "title":self.title,
            "status":self.status,
            "project_id":self.project_id,
            "assigned_to":self.assgned_to,
            "contributors":self.contributors
        }
    def __str__(self):
        return f"{self.title}|status: {self.status}"