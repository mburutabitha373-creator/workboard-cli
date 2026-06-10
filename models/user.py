from models.person import Person


class User(Person):
    next_id = 1

    def __init__(self, name: str, email: str):
        super().__init__(name, email)

        self.id = User.next_id
        User.next_id += 1

        self.projects = []

    def add_project(self, project):
        self.projects.append(project)

    def __str__(self):
        return f"User #{self.id}: {self.name}"
