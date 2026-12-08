
def analyze_log(filename):
    error_count = 0
    warning_count = 0

    with open(filename, "r") as file:
        for line in file:
            link = line.strip().lower()

            if "error" in link:
                error_count += 1

            if "warning" in link:
                warning_count += 1

    print("Total number of errors:", error_count)
    print("Total number of warnings:", warning_count)

analyze_log("app.log")