class Task:
    next_id = 1

    def __init__(self, title: str, assigned_to=None):
        self.id = Task.next_id
        Task.next_id += 1

        self.title = title
        self.assigned_to = assigned_to
        self.status = "Pending"

    def complete(self):
        self.status = "Completed"

    def __str__(self):
        return f"Task #{self.id}: {self.title} [{self.status}]"
