from uuid import uuid4

class Task:
    def __init__(self,title,project_id,assigned_to =None):
        self.id =str(uuid4())
        self.title =title
        self.status = "pending"
        self.project_id = project_id
        self.assigned_to = assigned_to
        self.contributors = []

    def add_contributor(self, user_id):
        if user_id not in self.contributors:
            self.contributors.append(user_id)

    def add_contributors(self, user_id):
        self.add_contributor(user_id)

    def complete(self):
        self.status ="completed"

    @property
    def status(self):
      return self._status

    @status.setter
    def status(self, value):
     if value not in ("pending", "completed"):
        raise ValueError("Invalid task status.")

     self._status = value

    def to_dict(self):
        return{
            "id":self.id,
            "title":self.title,
            "status":self.status,
            "project_id":self.project_id,
            "assigned_to":self.assigned_to,
            "contributors":self.contributors
        }
    def __str__(self):
        return f"{self.title}|status: {self.status}"