import json
import os

FILE_NAME = "data.json"

def load_data():
    if not os.path.exists(FILE_NAME):
        return {
            "mood_history": [],
            "goals": [],
            "missions": []
        }

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, OSError):
        print("Could not read saved data.")
        return {
            "mood_history": [],
            "goals": [],
            "missions": []
        }


def save_data(data):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully!")

    except OSError:
        print("Could not save data.")


def add_mood_history(data, mood):
    data["mood_history"].append(mood)