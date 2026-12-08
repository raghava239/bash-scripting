

def check_salary(salary):
    if salary >= 50000:
        return "Eligible"
    else:
        return "Not Eligible"

check_result = check_salary(4500)
print("Salary Check Result:", check_result)