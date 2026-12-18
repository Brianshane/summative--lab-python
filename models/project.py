from uuid import uuid4

class Project:
    def __inti__(self,title,description,due_date,owner_id):
        self.id = str(uuid4())
        self.title = title
        self.description = description 
        self.due_date = due_date
        self.owner_id =owner_id
        self.tasks = []

    def add_task(self,task):
        if task.id not in self.tasks:
            self.tasks.append(task.id)


    def remove_task(self,task_id):
        if task_id in self.tasks:
            self.tasks.remove(task_id)

    def to_dict(self):
        return{
            "id":self.id,
            "title":self.title,
            "description":self.description,
            "due_date":self.due_date,
             "owner_id":self.owner_id,
             "tasks": self.tasks

        }
    def __str__(self):
        return f"{self.title}| Due:{self.due_date}"
    