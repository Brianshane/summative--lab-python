import json 
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent/"data"

def save_data(filename,data):
    DATA_DIR.mkdir(parents = True,exist_ok = True)

    file_path = DATA_DIR/filename

    with file_path.open("w",encoding = "utf-8") as file:
        json.dump(data,indent=4)

def load_data(filename):
    file_path = DATA_DIR /filename

    try:
        with file_path.open("r",encoding = "utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

    except.json.JSONDecodeError:
        raise ValueError(f"{filename}contains invalid json data")
