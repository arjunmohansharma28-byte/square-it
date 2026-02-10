list_square = list(range(1, int(input("Enter a number to generate a list of squared numbers, they will also be devided into odd and even numbers: "))))
list_square = [input**2 for input in list_square]
print("List of squared numbers: ", list_square)
odd = [input for input in list_square if input % 2 != 0]
print("List of odd numbers from the list of squared numbers: ", odd)
even = [input for input in list_square if input % 2 == 0]
print("List of even numbers from the list of squared numbers: ", even)