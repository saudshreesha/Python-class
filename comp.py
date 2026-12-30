# #List comprehensions are consile way to create new list, dictionaries, sets from a distinct sequences or iterable objects.
# numbers = [1, 2, 3, 4, 5, 6]
# # for i in numbers:
# #     print(i**2)
# sq = [i*i for i in numbers]
# print(sq)
# for s in sq:
#     print(s)
# numbers = [ 1, 2, 3, 4, 5, 6, 7, 8]
# even_numbers = [x for x in numbers if x % 2 == 0]
# print(f'even nums are {even_numbers}') #f for printing variable

# #Find even numbers from the given list using normal formula.
# numbers = [1, 2, 3, 4, 5, 6, 7, 8]
# for i in numbers:
#     if i % 2 == 0:
#         print("Even numbers:", i)

# names = ["rakesh", "dipika", "rohan"]
# upper_names = [name.upper() for name in names]
# print(upper_names)

# names = ["RAKESH", "DIPIKA", "ROHAN"]
# lower_names = [name.lower() for name in names]
# print(lower_names)

# numbers = [1, 2, 3, 4, 5]
# squares = {x:x * x for x in numbers}
# print(squares)

# for k,v in squares.items():
#     print(k ,'...', v)

numbers = [1, 2, 2, 3, 3, 4, 5, 5]
unique_numbers = {x for x in numbers}
print(unique_numbers)