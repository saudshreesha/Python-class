# class Student:
#     name = 'Ram'
#     age = 20
#     fee = '950000'

#     def detail(self):
#         print('Name:', self.name)
#         print('Age', self.age)

#     def total_fee(self):
#         total = self.fee + 20000
#         print('Total fee:', total)


# s = Student()
# print('Name:', s.name)
# s.total_fee()
# s.detail()

class Student:

    def __init__(self, name, age, fee):
        self.name = name
        self.age = age 
        self.fee = fee

    def detail(self):
        print('Name:', self.name)
        print('Age:' , self.age)

    def total_fee(self):
        total = self.fee + 200000
        print('Total Fee:', total)

s = Student('Rakesh', 30, 200000)
s.detail()
s.total_fee()
print('Name:', s.name)