
def remove_duplicates(text):
    unique = ""
    for char in text:
        if char not in unique:
            unique += char
    return unique


if __name__ == "__main__":
    user_input = input("Enter a string: ")
    result = remove_duplicates(user_input)
    print("Unique string:", result)
