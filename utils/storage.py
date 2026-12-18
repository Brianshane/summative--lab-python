import json
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_data(filename):
    """Load records from a JSON file."""
    DATA_DIR.mkdir(exist_ok=True)

    path = DATA_DIR / filename

    if not path.exists():
        return []

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid JSON in {filename}") from error


def save_data(filename, data):
    """Save records to a JSON file."""
    DATA_DIR.mkdir(exist_ok=True)

    path = DATA_DIR / filename

    with path.open("w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)