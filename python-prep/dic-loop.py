employees = [
    {"name": "Raghu", "salary": 50000},
    {"name": "Arjun", "salary": 35000},
    {"name": "Priya", "salary": 65000},
    {"name": "Kiran", "salary": 40000}
]

count = 0

for employee in employees:
    print(employee["name"], employee["salary"])

    if employee["salary"] > 45000:
        count += 1

print("Number of employees with salary greater than 45000:", count)
