def calculate_grade(marks):
    if marks>=95:
        return "A"
    elif marks>=70:
        return "B"
    elif marks>=50:
        return "C"
    else:
        return "Fail"

def dispaly_student():
    name="Pratibha"
    Roll_no=10

    print("Name:",name)
    print("Roll Number:",Roll_no)

    display_student()
    print("Grade:",calculate_grade(int(input("Enter Marks:\|t")))
  
