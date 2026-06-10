class Project:
    next_id = 1

    def __init__(self, title: str, description: str, due_date: str):
        self.id = Project.next_id
        Project.next_id += 1

        self.title = title
        self.description = description
        self.due_date = due_date
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def __str__(self):
        return f"Project #{self.id}: {self.title}"
