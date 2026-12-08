# 1. Write new lines to sample.txt ("w" overwrites existing content)
with open("output.txt", "w") as file:
    file.write("Python automation is useful for Cloud Engineers\n")

# 2. Read and print each line after writing completes
with open("output.txt", "r") as file:
    for line in file:
        appended_line = line.strip() + "\nPython is useful for cloud automation."
        print(appended_line)