from models.user import User
from models.project import Project
from models.task import Task


def main():
    user = User("Alex", "alex@example.com")

    project = Project(
        "WorkBoard CLI",
        "CLI Project Manager",
        "2026-07-01"
    )

    task = Task("Implement User Model")

    project.add_task(task)
    user.add_project(project)

    print(user)
    print(project)

    for task in project.tasks:
        print(task)


if __name__ == "__main__":
    main()
