#raising error

age = int(input('Enter your age: '))
try:
    if age < 18:
        raise ValueError('Age must be greater than 18')
    else:
        print('Age is valid/you are eligible for voting')
except ValueError as e:
    print('Error occurred while checking age:', e)



