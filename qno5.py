'''6. Write a function student_profile(**kwargs) that prints the key-value pairs passed (e.g., name, age,
grade). Call it with at least three named arguments.'''
def student_profile(**kwargs):
    print("Student Profile:")
    for key, value in kwargs.items():
        print(f"{key}: {value}")
student_profile(name="Ram", age=18, grade="12th")