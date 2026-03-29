def reverse_string(string):
    return string[::-1]


string = input("Enter a string to reverse: ")
reversed_string = reverse_string(string)
print(f"Reversed string: {reversed_string}")