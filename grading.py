def get_grade(marks):
    if 75 <= marks <= 100:
        return "A"
    elif 65 <= marks <= 74:
        return "B"
    elif 55 <= marks <= 64:
        return "C"
    elif 35 <= marks <= 54:
        return "S"
    elif 0 <= marks <= 34:
        return "F"
    else:
        return None  # Out of range

def main():
    while True:
        try:
            user_input = input("Enter your marks (0 - 100): ")
            marks = int(user_input)

            if 0 <= marks <= 100:
                grade = get_grade(marks)
                print(f"Your grade is: {grade}")
                break  # exit after successful input and output
            else:
                print("Marks must be between 0 and 100. Please try again.")
        except ValueError:
            print("Invalid input! Please enter a number between 0 and 100.")

# Run the program
main()
