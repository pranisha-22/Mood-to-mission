import json
import os

FILE_NAME = "data.json"


# Load saved data
def load_data():
    if not os.path.exists(FILE_NAME):
        return {
            "mood_history": [],
            "goals": [],
            "missions": []
        }

    try:
        with open(FILE_NAME, "r") as file:
            data = json.load(file)

            # Check that all required sections exist
            data.setdefault("mood_history", [])
            data.setdefault("goals", [])
            data.setdefault("missions", [])

            return data

    except (json.JSONDecodeError, OSError):
        print("Could not read saved data.")
        return {
            "mood_history": [],
            "goals": [],
            "missions": []
        }


# Save data
def save_data(data):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

        print("Data saved successfully!")

    except OSError:
        print("Could not save data.")


# Add mood to history
def add_mood_history(data, mood):
    data["mood_history"].append(mood)
    save_data(data)

