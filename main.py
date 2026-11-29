# GRADEPILOT

def calculate_sgpa():
    print("\n--- SGPA Calculator ---")

    number_of_subjects = int(input("How many subjects do you have? "))

    total_points = 0
    total_credits = 0

    for i in range(number_of_subjects):
        print("\nSubject", i + 1)

        credit = float(input("Enter subject credits: "))
        grade = float(input("Enter grade point (0 to 10): "))

        total_points = total_points + (credit * grade)
        total_credits = total_credits + credit

    sgpa = total_points / total_credits

    print("\nYour SGPA is:", round(sgpa, 2))


def calculate_cgpa():
    print("\n--- CGPA Calculator ---")

    old_cgpa = float(input("Enter your previous CGPA: "))
    old_credits = float(input("Enter total credits completed before this semester: "))

    new_sgpa = float(input("Enter your latest semester SGPA: "))
    new_credits = float(input("Enter credits in your latest semester: "))

    total_points = (old_cgpa * old_credits) + (new_sgpa * new_credits)
    total_credits = old_credits + new_credits

    cgpa = total_points / total_credits

    print("\nYour updated CGPA is:", round(cgpa, 2))


def target_planner():
    print("\n--- Target CGPA Planner ---")

    current_cgpa = float(input("Enter your current CGPA: "))
    completed_credits = float(input("Enter credits completed so far: "))
    target_cgpa = float(input("Enter your target CGPA: "))
    next_credits = float(input("Enter credits in your next semester: "))

    required_sgpa = (
        target_cgpa * (completed_credits + next_credits)
        - current_cgpa * completed_credits
    ) / next_credits

    print("\nYou need an SGPA of:", round(required_sgpa, 2))

    if required_sgpa > 10:
        print("Your target is not possible in one semester.")
    else:
        print("Your target is possible if you achieve this SGPA.")


def main():
    while True:
        print("\n==============================")
        print("          GRADEPILOT")
        print("==============================")
        print("1. Calculate SGPA")
        print("2. Calculate CGPA")
        print("3. Find required SGPA for a target")
        print("4. Exit")
        print("==============================")

        choice = input("Enter your choice: ")

        if choice == "1":
            calculate_sgpa()

        elif choice == "2":
            calculate_cgpa()

        elif choice == "3":
            target_planner()

        elif choice == "4":
            print("Thank you for using GradePilot!")
            break

        else:
            print("Invalid choice. Please select 1, 2, 3 or 4.")


main()
