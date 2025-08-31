from school_system import School

def main():
    subjects = ["Tamil", "English", "Maths", "Science", "Social"]
    school = School(subjects)

    num_classes = int(input("How many classes? "))
    for _ in range(num_classes):
        class_name = input("Enter class name (e.g., class_10A): ")
        school.add_class(class_name)
        num_students = int(input(f"How many students in {class_name}? "))
        for _ in range(num_students):
            school.add_student_to_class(class_name)

    for class_name in school.classes:
        school.display_class_leaderboard(class_name)

    nested_data = school.export_all_data()
    print("\nNested School Data Structure:")
    print(nested_data)

if __name__ == "__main__":
    main()
