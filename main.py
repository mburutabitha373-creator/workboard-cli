import argparse
from services.storage import load_data, save_data


def add_user(args):
    data = load_data()

    if "users" not in data:
        data["users"] = []

    data["users"].append({
        "name": args.name,
        "email": args.email
    })

    save_data(data)

    print(f"User '{args.name}' added successfully.")


def list_users(args):
    data = load_data()

    users = data.get("users", [])

    if not users:
        print("No users found.")
        return

    print("\nUsers:")
    for index, user in enumerate(users, start=1):
        print(f"{index}. {user['name']} - {user['email']}")


def main():
    parser = argparse.ArgumentParser(description="WorkBoard CLI")

    subparsers = parser.add_subparsers()

    add_user_parser = subparsers.add_parser("add-user")
    add_user_parser.add_argument("--name", required=True)
    add_user_parser.add_argument("--email", required=True)
    add_user_parser.set_defaults(func=add_user)

    list_users_parser = subparsers.add_parser("list-users")
    list_users_parser.set_defaults(func=list_users)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
