# Program 1: Print each line without extra blank lines
with open("sample.txt", "r") as file:
    for line in file:
        print(line.strip())

# Program 2: Count total lines in the file
line_count = 0
with open("sample.txt", "r") as file:
    for line in file:
        line_count += 1

print("Total number of lines:", line_count)