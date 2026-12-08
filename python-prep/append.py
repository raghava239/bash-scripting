
# Step 1: Create a file and write initial content
with open("output.txt", "w") as file:
    file.write("Python automation is useful for Cloud Engineers.\n")

# Step 2: Append a new sentence
with open("output.txt", "a") as file:
    file.write("Python is useful for cloud automation.\n")

# Step 3: Read the complete file
with open("output.txt", "r") as file:
    content = file.read()

print("File contents:")
print(content)
