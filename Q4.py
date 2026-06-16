class InvalidAgeError(Exception):
    pass

class InvalidMarksError(Exception):
    pass

 try:
    name = input("Enter a name")
    age = int(input("Enter a age"))
    marks = int(input("Enter a marks"))

    if age < 15 or age > 30:
        raise InvalidAgeError("InvalidAge")
    
    if marks < 0 or marks > 100:
        raise InvalidMarksError("InvalidMarks")
    
    print("student registered")

    except()
    





    
