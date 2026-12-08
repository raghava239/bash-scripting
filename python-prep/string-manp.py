message = "Google Cloud Platform"

print(message.upper())  # Output: GOOGLE CLOUD PLATFORM
print(message.lower())
print(len(message))

# Checks whether "Cloud" exists in the string.

if "cloud" in message.lower():
    print("Found")
else:
    print("Not Found")