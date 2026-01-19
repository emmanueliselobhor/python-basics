#Emmanuel iselobhor cgpa calculator


student_name = input("Enter your name : ")

while True:
    try:

        course_number = int(input("How many course : "))
        if course_number <= 0:
            print("Number of courses must be greater than 0.")
        else:
            break
    except ValueError :
        print("Enter a valid number.")
       
total_unit_grade = 0
total_course_unit = 0


#add a for loop for course number
for i in range(course_number):
    print(f"\nCourse {i + 1}")
    course_name = input("Enter course name : ")
    while True:
        try:

            course_unit = int(input("Enter course unit: "))
            if course_unit <= 0:
                print("Course unit must be greater than 0.")
            else:
                break
        except ValueError:
            print("Please enter a valid number.")

    # validate course grade
    while True:
        course_grade = input("Enter course grade (A-F): ").upper()
        if course_grade in ["A", "B", "C", "D", "E", "F"]:
            break
        else:
            print("Invalid grade. Enter A, B, C, D, E, or F.")
    # grade to unit mapping
    grade_points = {
        "A": 5,
        "B": 4,
        "C": 3,
        "D": 2,
        "E": 1,
        "F": 0
    }
    grade_unit = grade_points[course_grade]

    unit_grade = course_unit*grade_unit
    total_unit_grade += unit_grade
    total_course_unit += course_unit
   
   
cgpa = round((total_unit_grade/total_course_unit),2)
print(f'{student_name} your CGPA is : {cgpa}\ncongrats')
