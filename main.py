import argparse
from services.storage import load_data, save_data
def print_header(title):
    print("\n" + "=" * 40)
    print(title)
    print("=" * 40)


# ---------------- USERS ----------------
def add_user(args):
    data = load_data()

    data["users"].append({
        "name": args.name,
        "email": args.email
    })

    save_data(data)
    print(f"User '{args.name}' added successfully.")


def list_users(args):
    data = load_data()

    if not data["users"]:
        print("No users found.")
        return

    for i, u in enumerate(data["users"], 1):
        print(f"{i}. {u['name']} - {u['email']}")


# ---------------- PROJECTS ----------------
def add_project(args):
    data = load_data()

    data["projects"].append({
        "user": args.user,
        "title": args.title
    })

    save_data(data)
    print(f"Project '{args.title}' added.")


def list_projects(args):
    data = load_data()

    if not data["projects"]:
        print("No projects found.")
        return

    for i, p in enumerate(data["projects"], 1):
        print(f"{i}. {p['title']} ({p['user']})")


# ---------------- TASKS ----------------
def add_task(args):
    data = load_data()

    if "tasks" not in data:
        data["tasks"] = []

    for t in data["tasks"]:
        if t["project"] == args.project and t["title"] == args.title:
            print("Task already exists.")
            return

    data["tasks"].append({
        "project": args.project,
        "title": args.title,
        "status": "Pending"
    })

    save_data(data)
    print(f"Task '{args.title}' added.")


def list_tasks(args):
    data = load_data()

    tasks = [t for t in data["tasks"] if t["project"] == args.project]

    if not tasks:
        print("No tasks found for this project.")
        return
    
    print_header(f"Tasks for {args.project}")

    for i, t in enumerate(tasks, 1):
        print(f"{i}. {t['title']} [{t['status']}]")

    


def complete_task(args):
    data = load_data()

    for t in data["tasks"]:
        if t["project"] == args.project and t["title"] == args.title:

            if t["status"] == "Completed":
                print("Task already completed.")
                return

            t["status"] = "Completed"
            save_data(data)
            print(f"Task '{args.title}' completed.")
            return

    print("Task not found.")


# ---------------- CLI ----------------
def main():
    parser = argparse.ArgumentParser(description="WorkBoard CLI")
    sub = parser.add_subparsers()

    # USERS
    u1 = sub.add_parser("add-user")
    u1.add_argument("--name", required=True)
    u1.add_argument("--email", required=True)
    u1.set_defaults(func=add_user)

    u2 = sub.add_parser("list-users")
    u2.set_defaults(func=list_users)

    # PROJECTS
    p1 = sub.add_parser("add-project")
    p1.add_argument("--user", required=True)
    p1.add_argument("--title", required=True)
    p1.set_defaults(func=add_project)

    p2 = sub.add_parser("list-projects")
    p2.set_defaults(func=list_projects)

    # TASKS
    t1 = sub.add_parser("add-task")
    t1.add_argument("--project", required=True)
    t1.add_argument("--title", required=True)
    t1.set_defaults(func=add_task)

    t2 = sub.add_parser("list-tasks")
    t2.add_argument("--project", required=True)
    t2.set_defaults(func=list_tasks)

    t3 = sub.add_parser("complete-task")
    t3.add_argument("--project", required=True)
    t3.add_argument("--title", required=True)
    t3.set_defaults(func=complete_task)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()