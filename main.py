import argparse


def main():
    parser = argparse.ArgumentParser(
        description="DevTrack Project Management CLI"
    )

    subparsers = parser.add_subparsers(
        dest="command",
        required=True
    )

    # ADD USER
    add_user = subparsers.add_parser("add-user")
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    # LIST USERS
    subparsers.add_parser("list-users")

    # ADD PROJECT
    add_project = subparsers.add_parser("add-project")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", default="")
    add_project.add_argument("--due-date", required=True)

    
    add_task = subparsers.add_parser("add-task")
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)

    args = parser.parse_args()

    print(args)


if __name__ == "__main__":
    main()