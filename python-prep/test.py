

error_count = 0
warning_count = 0

with open("app.log", "r") as file:
    for line in file:
        link = line.strip()

        if "ERROR" in link:
            error_count += 1
        if "WARNING" in link:
            warning_count += 1

        print("Total number of errors:", error_count)
        print("Total number of warnings:", warning_count)