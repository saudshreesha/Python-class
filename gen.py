# #Generator is a special type of function that returns values one at a time instead of returning odd
# #values. It uses special keywprd called yield. 

# def my_generator():
#     yield 10
#     yield 20
#     yield 30
#     yield 40
#     yield 50

# result = my_generator()
# print(next(result)) #output : 10
# print(next(result)) #output : 20
# print(next(result)) #output : 30
# print(next(result)) #output : 40
# print(next(result)) #output : 50
# #print(next(result)) #Raises StopIteration

def generate_numbers():
    for i in range(1, 6):
        print("Before yield", i)
        yield i
        print("After yield", i)

numbers = generate_numbers()
print(next(numbers))
print(next(numbers))

