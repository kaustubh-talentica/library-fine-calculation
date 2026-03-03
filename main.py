def calculate_fine(days_late:int) -> int:
    if not isinstance(days_late, int):
        raise TypeError("days_late must be an integer")
    
    if days_late < 0: 
        return 0
    
    fine = 0
    if days_late <= 7:
        return 0
    elif days_late <= 14:
        fine = (days_late - 7) * 10
    else: 
        fine = (days_late - 14) * 20
        # add fine of 10rs per day late for days between 8 to 14
        fine += 70 

    return fine if fine <= 500 else 500


if __name__ == "__main__": # pragma: no cover
    days_late = int(input("Enter number of days late: "))
    result = calculate_fine(days_late)
    print("Fine:", result)