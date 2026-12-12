import json
from pathlib import Path

FILE_PATH = Path(__file__).resolve().parent / "tasks.json"

def save_tasks(tasks):
    with open(FILE_PATH, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)
    

def load_tasks():
    try:
         with open(FILE_PATH, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError :
        return []