

 Python-based command-line project management application.

## Features

- Create and list users.
- Create and manage projects.
- Assign projects to users.
- Create tasks under projects.
- Assign tasks to developers.
- Add task contributors.
- Mark tasks as completed.
- Persist records using JSON.
- Display information using Rich tables.

## Technologies

- Python
- argparse
- JSON
- Rich
- pytest
- Pipenv

## Installation

Clone the repository:

Install dependencies:

pipenv install

Activate environment:

pipenv shell

## Usage

Create a user:

python main.py add-user --name "Alex" --email "alex@gmail.com"

List users:

python main.py list-users

Create a project:

python main.py add-project --user "Alex" --title "DevTrack" --description "CLI application" --due-date "2027-01-30"

List projects:

python main.py list-projects

View a user's projects:

python main.py user-projects --user "Alex"

Create a task:

python main.py add-task --project "DevTrack" --title "Build authentication"

List tasks:

python main.py list-tasks --project "DevTrack"

Complete a task:

python main.py complete-task --task "Build authentication"

Assign a task:

python main.py assign-task --task "Build authentication" --user "Alex"

## Testing

Run:

pytest -v

## Data storage

Application data is stored in JSON files inside the data directory.

## Known limitations

- This version is designed for local CLI use.
- It does not include password authentication or role-based permissions.
- Projects and tasks are currently identified by their titles in CLI commands.