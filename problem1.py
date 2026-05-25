def calculate_sum(numbers):
    return sum(numbers)


user_input = input("Enter numbers separated by spaces: ")

numbers = list(map(int, user_input.split()))

total = calculate_sum(numbers)

print("Sum of all elements in the list:", total)