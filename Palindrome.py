def reverse_string(string):
    return string[::-1]


string = input("Enter a string to check if it's a palindrome: ")
reversed_string = reverse_string(string)
print(f"Reversed string: {reversed_string}")
if string == reversed_string:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")