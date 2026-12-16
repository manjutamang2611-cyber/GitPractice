info = {
    "name": "Ram",
    "age": 30,
    "address": "KTM",
    "hobbies": ["reading", "writing", "gaming", "hiking", "travelling", "painting"]
}

# Print introduction
print("My name is", info["name"])
print("I am", info["age"], "years old.")
print("I live in", info["address"])

# Print all hobbies
print("\nHobbies:")
print(info["hobbies"])

# Print each hobby in each line
print("\nEach Hobby:")
print(*info["hobbies"], sep="\n")

# Print reading
print("\nReading:")
print(info["hobbies"][0])

# Print travelling
print("\nTravelling:")
print(info["hobbies"][4])

# Print read
print("\nRead:")
print(info["hobbies"][0][:4])

# Print travel
print("\nTravel:")
print(info["hobbies"][4][:6])

# Print hobbies in even index using slicing
print("\nHobbies in Even Index:")
print(info["hobbies"][::2])

# Print hobbies in odd index using slicing
print("\nHobbies in Odd Index:")
print(info["hobbies"][1::2])