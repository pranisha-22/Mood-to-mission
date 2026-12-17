# Store all missions
missions = []


# Add a new mission
def add_mission(name):
    missions.append({
        "name": name,
        "completed": False
    })
    print("Mission added successfully!")


# View all missions
def view_missions():
    if not missions:
        print("No missions available.")
    else:
        print("\n===== YOUR MISSIONS =====")

        for i, mission in enumerate(missions, start=1):
            status = "Completed" if mission["completed"] else "Pending"
            print(i, mission["name"], "-", status)


# Complete a mission
def complete_mission():
    view_missions()

    if missions:
        try:
            number = int(input("Enter mission number: "))

            if 1 <= number <= len(missions):
                missions[number - 1]["completed"] = True
                print("Mission completed!")
            else:
                print("Invalid number.")

        except ValueError:
            print("Please enter a valid number.")


# Main program
while True:
    print("\n===== MISSION MANAGER =====")
    print("1. Add Mission")
    print("2. View Missions")
    print("3. Complete Mission")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        mission = input("Enter mission name: ")
        add_mission(mission)

    elif choice == "2":
        view_missions()

    elif choice == "3":
        complete_mission()

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Try again.")