# Question2

from datetime import date


def analyze_age(dob_tuple):
    """
    dob_tuple = (day, month, year)
    Returns a detailed age report.
    """

    # Hardcoded today's date
    today = date(2026, 6, 21)

    day, month, year = dob_tuple

    birth_date = date(year, month, day)

    # Calculate years
    years = today.year - birth_date.year

    if (today.month, today.day) < (birth_date.month, birth_date.day):
        years -= 1

    # Calculate months and days
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    if days < 0:
        months -= 1

        # Days in previous month
        previous_month = today.month - 1
        previous_year = today.year

        if previous_month == 0:
            previous_month = 12
            previous_year -= 1

        days_in_prev_month = (
            date(previous_year, previous_month % 12 + 1, 1)
            - date(previous_year, previous_month, 1)
        ).days

        days += days_in_prev_month

    if months < 0:
        months += 12

    # Determine life stage
    if years <= 12:
        stage = "Child"
    elif years <= 19:
        stage = "Teen"
    elif years <= 35:
        stage = "Young Adult"
    elif years <= 59:
        stage = "Adult"
    else:
        stage = "Senior"

    report = (
        f"Date of Birth: {day:02d}/{month:02d}/{year}\n"
        f"Age: {years} years, {months} months, {days} days\n"
        f"Life Stage: {stage}"
    )

    return report


def compare_ages(person_list):
    """
    person_list = [(name, dob_tuple), ...]
    Finds oldest and youngest person.
    """

    oldest_name, oldest_dob = person_list[0]
    youngest_name, youngest_dob = person_list[0]

    for name, dob in person_list:

        # Earlier DOB means older person
        if dob[2] < oldest_dob[2] or (
            dob[2] == oldest_dob[2]
            and (dob[1], dob[0]) < (oldest_dob[1], oldest_dob[0])
        ):
            oldest_name = name
            oldest_dob = dob

        # Later DOB means younger person
        if dob[2] > youngest_dob[2] or (
            dob[2] == youngest_dob[2]
            and (dob[1], dob[0]) > (youngest_dob[1], youngest_dob[0])
        ):
            youngest_name = name
            youngest_dob = dob

    return oldest_name, youngest_name


# ==========================
# Test with 5 family members
# ==========================

family = [
    ("Father", (12, 3, 1965)),
    ("Mother", (5, 8, 1970)),
    ("Brother", (22, 1, 1998)),
    ("Sister", (15, 9, 2005)),
    ("Cousin", (30, 11, 2015))
]

print("=" * 50)
print("FAMILY AGE REPORTS")
print("=" * 50)

for name, dob in family:
    print(f"\n{name}")
    print("-" * 30)
    print(analyze_age(dob))

oldest, youngest = compare_ages(family)

print("\n" + "=" * 50)
print("AGE COMPARISON")
print("=" * 50)
print(f"Oldest Person  : {oldest}")
print(f"Youngest Person: {youngest}")


#    Question 1

def encrypt_name(full_name, key):
    encrypted = ""

    for char in full_name:
        if char.isalpha():
            if char.isupper():
                start = ord('A')
                encrypted += chr((ord(char) - start + key) % 26 + start)
            else:
                start = ord('a')
                encrypted += chr((ord(char) - start + key) % 26 + start)
        else:
            encrypted += char


    # Reverse if key is even
    if key % 2 == 0:
        encrypted = encrypted[::-1]

    return encrypted


def decrypt_name(encrypted_text, key):
    # Undo reverse first if key is even
    if key % 2 == 0:
        encrypted_text = encrypted_text[::-1]

    decrypted = ""

    for char in encrypted_text:
        if char.isalpha():
            if char.isupper():
                start = ord('A')
                decrypted += chr((ord(char) - start - key) % 26 + start)
            else:
                start = ord('a')
                decrypted += chr((ord(char) - start - key) % 26 + start)
        else:
            decrypted += char

    return decrypted


# Main Program
full_name = "Elijah Blessing"

# Key = length of first name
first_name = full_name.split()[0]
key = len(first_name)

encrypted = encrypt_name(full_name, key)
decrypted = decrypt_name(encrypted, key)

print("Original :", full_name)
print("Key      :", key)
print("Encrypted:", encrypted)
print("Decrypted:", decrypted)


# Question 3

def calculate_average(scores_list):
    """
    Returns the average score.
    """
    total = 0

    for score in scores_list:
        total += score

    average = total / len(scores_list)

    return average


def get_grade(average):
    """
    Returns letter grade and remark.
    """

    if average >= 90:
        return "A", "Excellent"

    elif average >= 80:
        return "B", "Very Good"

    elif average >= 70:
        return "C", "Good"

    elif average >= 60:
        return "D", "Fair"

    elif average >= 50:
        return "E", "Pass"

    else:
        return "F", "Fail"


def rank_students(student_data):
    """
    student_data:
    [
        ("John", [80, 75, 90, 85]),
        ("Mary", [95, 88, 92, 91])
    ]
    """

    results = []

    # Calculate average and grade
    for name, scores in student_data:

        avg = calculate_average(scores)

        grade, remark = get_grade(avg)

        results.append([name, avg, grade, remark])

    # Sort descending using nested loops (Bubble Sort)
    n = len(results)

    for i in range(n):

        for j in range(n - 1 - i):

            if results[j][1] < results[j + 1][1]:
                results[j], results[j + 1] = (
                    results[j + 1],
                    results[j]
                )

    # Print ranked table
    print("=" * 70)
    print(
        f"{'Pos':<5}{'Name':<15}"
        f"{'Average':<12}{'Grade':<8}{'Remark':<15}"
    )
    print("=" * 70)

    position = 1

    for student in results:

        name, avg, grade, remark = student

        print(
            f"{position:<5}"
            f"{name:<15}"
            f"{avg:<12.2f}"
            f"{grade:<8}"
            f"{remark:<15}"
        )

        position += 1


# ==================================
# TEST DATA
# ==================================

students = [
    ("Francis", [85, 90, 78, 88]),
    ("Chinedu", [95, 92, 89, 94]),
    ("Amaka", [70, 75, 72, 78]),
    ("Grace", [88, 84, 90, 86]),
    ("David", [60, 65, 58, 62]),
    ("John", [98, 96, 99, 97])
]

rank_students(students)

# Question4

def validate_credentials(username, password):
    """
    Returns a dictionary containing validation results.
    """

    result = {
        "username_valid": True,
        "password_valid": True,
        "username_errors": [],
        "password_errors": []
    }

    # =========================
    # Username Validation
    # =========================

    if len(username) < 6:
        result["username_valid"] = False
        result["username_errors"].append(
            "Username must be at least 6 characters long."
        )

    if " " in username:
        result["username_valid"] = False
        result["username_errors"].append(
            "Username must not contain spaces."
        )

    if len(username) > 0:
        if not username[0].isalpha():
            result["username_valid"] = False
            result["username_errors"].append(
                "Username must start with a letter."
            )
    else:
        result["username_valid"] = False
        result["username_errors"].append(
            "Username cannot be empty."
        )

    # =========================
    # Password Validation
    # =========================

    uppercase_count = 0
    lowercase_count = 0
    digit_count = 0
    special_count = 0

    special_chars = "!@#$%^&*()-_=+[]{}|\\:;\"'<>,.?/"

    for char in password:

        if char.isupper():
            uppercase_count += 1

        elif char.islower():
            lowercase_count += 1

        elif char.isdigit():
            digit_count += 1

        else:
            if char in special_chars:
                special_count += 1

    if len(password) < 8:
        result["password_valid"] = False
        result["password_errors"].append(
            "Password must be at least 8 characters long."
        )

    if uppercase_count == 0:
        result["password_valid"] = False
        result["password_errors"].append(
            "Password must contain an uppercase letter."
        )

    if lowercase_count == 0:
        result["password_valid"] = False
        result["password_errors"].append(
            "Password must contain a lowercase letter."
        )

    if digit_count == 0:
        result["password_valid"] = False
        result["password_errors"].append(
            "Password must contain a digit."
        )

    if special_count == 0:
        result["password_valid"] = False
        result["password_errors"].append(
            "Password must contain a special character."
        )

    result["valid"] = (
        result["username_valid"] and
        result["password_valid"]
    )

    return result


def generate_suggestions(password):
    """
    Returns a list of suggestions for improving password strength.
    """

    suggestions = []

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False

    for char in password:

        if char.isupper():
            has_upper = True

        elif char.islower():
            has_lower = True

        elif char.isdigit():
            has_digit = True

        else:
            has_special = True

    if len(password) < 8:
        suggestions.append(
            "Increase password length to at least 8 characters."
        )

    if not has_upper:
        suggestions.append(
            "Add at least one uppercase letter."
        )

    if not has_lower:
        suggestions.append(
            "Add at least one lowercase letter."
        )

    if not has_digit:
        suggestions.append(
            "Add at least one digit."
        )

    if not has_special:
        suggestions.append(
            "Add at least one special character."
        )

    if not suggestions:
        suggestions.append(
            "Password is strong."
        )

    return suggestions


# ==========================================
# TEST CASES (6 combinations)
# ==========================================

test_cases = [
    ("john", "abc123"),               # invalid
    ("john doe", "Password1!"),       # invalid username
    ("1francis", "Password1!"),       # invalid username
    ("Francis", "password1"),         # missing uppercase & special
    ("Charles", "PASSWORD1!"),        # missing lowercase
    ("Avoaja12", "StrongPass1!")      # valid
]

for i, (username, password) in enumerate(test_cases, start=1):

    print("\n" + "=" * 60)
    print(f"TEST CASE {i}")
    print("=" * 60)

    print("Username:", username)
    print("Password:", password)

    result = validate_credentials(username, password)

    print("\nValidation Result")
    print("-----------------")
    print(result)

    print("\nSuggestions")
    print("-----------")

    for suggestion in generate_suggestions(password):
        print("-", suggestion)


