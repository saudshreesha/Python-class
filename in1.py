# # # # class Parent:
# # # #     pname = 'Ram'
# # # #     def parent_detail(self):
# # # #         print('Parent Name:', self.pname)

# # # # class Child(Parent):
# # # #     cname = 'Love'
# # # #     def child_detail(self):
# # # #         print('Child Name:', self.cname)

# # # #     def child_details(self, course):
# # # #         print('Child Name:', course)
        
# # # # c = Child()
# # # # c.parent_detail()
# # # # c.child_detail()
# # # # c.child_details('python')

# # # class Shape:
# # #     def area(self):
# # #         raise NotImplementedError

# # # class Rectangle(Shape):
# # #     def __init__(self, w, h):
# # #         self.w, self.h = w, h

# # #     def area(self):
# # #         return self.w*self.h

# # # class Circle(Shape):
# # #     def __init__(self, r):
# # #         self.r = r

# # #     def area(self):
# # #         return 3.14 * self.r ** 2

# # # shapes = [Rectangle(4, 5), Circle(3)]
# # # for s in shapes:
# # #     print(s.area())

        

# # class BankAccount:
# #     def __init__(self, owner, balance):
# #         self.owner = owner              #Public attribute
# #         self.__balance = balance        #Private attribute (encapsulated)

# # #Public method is ro safely modify private data
# #     def deposit(self, amount):
# #         if amount > 0:
# #             self.__balance += amount
# #             print(f"Deposited ${amount}")
# #         else:
# #             print("invalid deposit amount.")

# #     def get_balance(self):
# #         return self.__balance

# # a = BankAccount("Sita", 1000)
# # print(a.owner)
# # a.deposit(500)
# # print(a.get_balance()) #Accessing the private attribute through a public method
# # #print(a._balance) #This will raise an AttributeError because balance is private

# class Book:
#     #init : dunder method
#     def __init__(self, title, pages):
#         self.title = title
#         self.pages = pages

#     def __str__(self): #print(book)
#         return f"{self.title} ({self.pages} pages)"

#     def __repr__(self): #debugging/developer view
#         return f"Book('{self.title}', {self.pages})"

#     def __len__(self): #len(book)
#         return self.pages

# a = Book("Python Pro", 900)
# print(f'printing object: {a}')
# print(str(a))
# print(repr(a))
# print(len(a))

## @dataclass
#@dataclass
class Student:
    #1
    name:str
    age:int
    course:str#2
    def detail(self):
        print(f'name: {self.name}, age : {self.age}')

#Creating objects
s1 = Student("Ram", 22, "Python")
s2 = Student("Sita", 23, "Data Science")
print(s1)
print(s2)
#Accessing attributes
print(s1.name)
print(s1.age)
