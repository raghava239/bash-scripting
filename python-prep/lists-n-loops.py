salaries = [25000, 45000, 60000, 35000, 80000]
count = 0

for salary in salaries:
    if salary > 40000:
        count += 1
        print(salary)
print("Number of employees with salary greater than 40000:", count)
# Count how many employees have salaries greater than 40000.
