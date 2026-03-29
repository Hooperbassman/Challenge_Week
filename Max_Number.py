numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
print(numbers)

max_num = numbers[0]

for num in numbers:
    if num > max_num:
        max_num = num

print("Maximum number:", max_num)