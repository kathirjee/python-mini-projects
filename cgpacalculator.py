def calculate_cgpa(courses):
    grade_points={"O":10, "A+":9, "A":8, "B+":7, "B":6, "C":5}
    total_points=0
    total_credits=0

    for name, credit, grade in courses:
        points = grade_points.get(grade.upper(),0)
        total_points+=points*credit
        total_credits+=credit
    
    return round(total_points/total_credits, 2) if total_credits else 0.0

if __name__=="__main__":
    sem4_courses=[
        ("AI on Edge", 4, "A+"),
        ("Discrete Math and Graph Theory", 4, "A"),
        ("Fluid Mechanics and Thermal Systems", 4, "A+"),
        ("Embedded Systems and signal processing", 4, "A+"),
        ("Control System Engineering", 4, "A+"),
        ("Design of Machine Elements", 4, "A+")
    ]

    gpa=calculate_cgpa(sem4_courses)
    print(f"Projected Sem 4 GPA: {gpa}")