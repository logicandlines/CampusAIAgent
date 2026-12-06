
# Tool 1: Grade Calculator

def calculate_average(marks):
    total = sum(marks)
    count = len(marks)
    average = total / count
    return average


# Tool 2: College Fees Enquiry

def get_college_fees(course):

    college_fees = {
        "ai": 5000,
        "computer science": 4500,
        "mba": 6000,
        "data science": 5500
    }

    course = course.lower()

    return college_fees.get(course, "Course not found")
