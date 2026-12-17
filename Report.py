def show_report(missions):
    total = len(missions)
    completed = 0

    # Count completed missions
    for mission in missions:
        if mission["completed"]:
            completed += 1

    # Calculate completion percentage
    if total > 0:
        percentage = (completed / total) * 100
    else:
        percentage = 0

    # Display progress report
    print("\n===== PROGRESS REPORT =====")
    print("Total missions:", total)
    print("Completed:", completed)
    print("Pending:", total - completed)
    print("Completion:", round(percentage, 2), "%")
