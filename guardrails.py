
# ==========================================
# GUARDRAILS FOR COLLEGE AI AGENT
# ==========================================


def validate_marks(marks):

    # 1. Check whether marks is a list
    if not isinstance(marks, list):
        return False, "Marks must be provided as a list."

    # 2. Check whether the list is empty
    if not marks:
        return False, "Please provide your marks."

    # 3. Validate each mark
    for mark in marks:

        # Check data type
        if type(mark) not in (int, float):
            return False, "All marks must be numbers."

        # Check valid range
        if not 0 <= mark <= 100:
            return False, "Marks must be between 0 and 100."

    # All validations passed
    return True, "Valid marks."


# ==========================================
# INDEPENDENT TESTING
# ==========================================

if __name__ == "__main__":

    test_cases = [
        [80, 90, 70],
        [-10, 200, 500],
        [90, 80, "apple"],
        [],
        [0, 100],
        [75.5, 89.5],
        "hello"
    ]

    for marks in test_cases:

        is_valid, message = validate_marks(marks)

        print("\nInput:", marks)
        print("Valid:", is_valid)
        print("Message:", message)