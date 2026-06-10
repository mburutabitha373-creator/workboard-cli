from services.storage import load_data, save_data


def main():
    data = load_data()

    if "users" not in data:
        data["users"] = []

    if len(data["users"]) == 0:
        data["users"].append(
            {
                "name": "Alex",
                "email": "alex@example.com"
            }
        )

        save_data(data)

    print(data)


if __name__ == "__main__":
    main()
