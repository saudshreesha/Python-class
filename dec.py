#Decorator is a function that modifies or extends the behaviour another function without changing its original source code or in other words we can say decorator adds extra functionality to the function.
# def my_decorator(func):
#     def wrapper():
#         print("Before the function is executed.")
#         func()
#         print("After the function is executed.")
#     return wrapper

# @my_decorator
# def say_hello():
#     name = 'Rakesh'
#     age = 25
#     print(f"Hello, my name is {name} and I am {age} years old.")
#     print(f"Hello, tomorrow is holiday, so I will be free to meet you.")

# say_hello()

def my_decorator(func):
    def wrapper():
        print("Before the function is executed.")
        func()
        print("After the function is executed.")
    return wrapper

@my_decorator
def say_SI():
    Principal = 50000
    Time = 5
    Rate = 2.35
    SI = (Principal * Time * Rate) / 100
    print("Simple Interest:", SI)
say_SI()