#Collection module is build in module that provides specialized container data types as alternatives to ordinary list tupples dictionary.
# from collections import Counter
# data = "banana"
# result = Counter(data)
# print(result)
# print(type(result))

# numbers = [10, 20, 10, 30, 20, 10, 40]
# result = Counter(numbers)
# print(result)
# print(result[10])
# print(result[20])

# from collections import defaultdict

# students = defaultdict(int)
# students["Ram"] += 1
# students["Hari"] += 1
# students["Ram"] += 1
# print(dict(students))

from collections import namedtuple

Student = namedtuple("Student", ["name", "age", "marks"])
s1 = Student("Ram", 22, 85)
print(s1.name)
print(s1.age)
print(s1.marks)
print(s1[0])


