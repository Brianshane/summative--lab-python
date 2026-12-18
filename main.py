import argparse

from rich.console import Console
from rich.table import Table

from utils.service import DevTrack


app = DevTrack()
console = Console()


def display_users():
    """Display registered users."""
    table = Table(title="Registered Users")
    table.add_column("Name")
    table.add_column("Email")

    for user in app.users:
        table.add_row(user["name"], user["email"])

    console.print(table)


def display_projects(projects):
    """Display project records."""
    table = Table(title="Projects")
    table.add_column("Title")
    table.add_column("Description")
    table.add_column("Due Date")

    for project in projects:
        table.add_row(
            project["title"],
            project["description"],
            project["due_date"]
        )

    console.print(table)


def display_tasks(tasks):
    """Display task records."""
    table = Table(title="Project Tasks")
    table.add_column("Title")
    table.add_column("Status")
    table.add_column("Assigned To")

    for task in tasks:
        assigned = next(
            (
                u["name"] for u in app.users
                if u["id"] == task["assigned_to"]
            ),
            "Unassigned"
        )

        table.add_row(task["title"], task["status"], assigned)

    console.print(table)


def main():
    parser = argparse.ArgumentParser(
        description="DevTrack Project Management CLI"
    )

    commands = parser.add_subparsers(
        dest="command",
        required=True
    )

    # User commands
    add_user = commands.add_parser("add-user")
    add_user.add_argument("--name", required=True)
    add_user.add_argument("--email", required=True)

    commands.add_parser("list-users")

    # Project commands
    add_project = commands.add_parser("add-project")
    add_project.add_argument("--user", required=True)
    add_project.add_argument("--title", required=True)
    add_project.add_argument("--description", default="")
    add_project.add_argument("--due-date", required=True)

    user_projects = commands.add_parser("user-projects")
    user_projects.add_argument("--user", required=True)

    commands.add_parser("list-projects")

    # Task commands
    add_task = commands.add_parser("add-task")
    add_task.add_argument("--project", required=True)
    add_task.add_argument("--title", required=True)

    list_tasks = commands.add_parser("list-tasks")
    list_tasks.add_argument("--project", required=True)

    complete = commands.add_parser("complete-task")
    complete.add_argument("--task", required=True)

    assign = commands.add_parser("assign-task")
    assign.add_argument("--task", required=True)
    assign.add_argument("--user", required=True)

    contributor = commands.add_parser("add-contributor")
    contributor.add_argument("--task", required=True)
    contributor.add_argument("--user", required=True)

    update_project = commands.add_parser("update-project")
    update_project.add_argument("--title", required=True)
    update_project.add_argument("--description")
    update_project.add_argument("--due-date")

    update_task = commands.add_parser("update-task")
    update_task.add_argument("--task", required=True)
    update_task.add_argument("--title")
    update_task.add_argument("--status", choices=["pending", "completed"])

    args = parser.parse_args()

    try:
        if args.command == "add-user":
            app.add_user(args.name, args.email)
            console.print("[green]User created successfully![/green]")

        elif args.command == "list-users":
            display_users()

        elif args.command == "add-project":
            app.add_project(
                args.user,
                args.title,
                args.description,
                args.due_date
            )
            console.print("[green]Project created successfully![/green]")

        elif args.command == "list-projects":
            display_projects(app.projects)

        elif args.command == "user-projects":
            display_projects(app.user_projects(args.user))

        elif args.command == "add-task":
            app.add_task(args.project, args.title)
            console.print("[green]Task created successfully![/green]")

        elif args.command == "list-tasks":
            display_tasks(app.project_tasks(args.project))

        elif args.command == "complete-task":
            app.complete_task(args.task)
            console.print("[green]Task completed![/green]")

        elif args.command == "assign-task":
            app.assign_task(args.task, args.user)
            console.print("[green]Task assigned![/green]")

        elif args.command == "add-contributor":
            app.add_contributor(args.task, args.user)
            console.print("[green]Contributor added![/green]")

        elif args.command == "update-project":
            app.update_project(
                args.title,
                args.description,
                args.due_date
            )
            console.print("[green]Project updated![/green]")

        elif args.command == "update-task":
            app.update_task(
                args.task,
                args.title,
                args.status
            )
            console.print("[green]Task updated![/green]")

    except (ValueError, OSError) as error:
        console.print(f"[red]Error: {error}[/red]")


if __name__ == "__main__":
    main()