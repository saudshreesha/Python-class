# x = 10
# y = 10
# c = x/y
# print(c)


# try:
#     x = 10
#     y = 0
#     c = x/y
#     print(c)
# except ZeroDivisionError as e:
#     print("Error occurred :", e)
# else:
#     print("No error occurred")
#     print('We are performing division operation')
# finally:
#     print('This is finally block')
#     print('This runs to save other app from getting hampered')

# print('last line')

# try:
#     name = 'shreesha'
#     print(name)
#     print(names)
#     x = 10
#     y = 10
#     c = x/y
#     print(c)
# except ZeroDivisionError as e:
#     print('Error occurred:....',e)
# except NameError as e:
#     print('variable is not defined:....', e)

def divide(x, y):
    try:
        c = x/y
        print(c)
        return c
    except ZeroDivisionError as e:
        print('Error occurred:....', e)
    except NameError as e:
        print('variable is not defined:....', e)

a=10
b=5
val = divide(a,b)
print('Division value is:', val)