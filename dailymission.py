import random

def generate_mission():
    missions = [
        "study for 20 minutes",
        "clean your desk",
        "drink enough water",
        "take a 10-minute walk",
        "read 5 pages of a book"
    ]

    mission = random.choice(missions)
    print("\nYour daily mission:", mission)

    return mission
