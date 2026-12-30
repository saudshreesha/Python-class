# List is a data type which is used to adopt dynamic nature
# It is denoted by pair of square bracket. 
# data are stored in order.
# l = [1, 2, 3, 4, 5]
# print(type(l))
# print(l)
# print(l[0])
# print(l[2])

# for i in l:
#     print(i)

#Create a string list to store 5 subjects name.

# sub = ["java", "python", "c", "dsa", "c++"]
# print(type(sub))
# print(sub)
# print(sub[0])
# print(sub[2])
# for i in sub:
#     print(i)

# mylist = ['apple', 'orange', 'banana', 200]
# print(mylist)
# print(type(mylist))
# print(mylist[1])
# print(len(mylist))

# ls = [10, 20, 30, 40, 50]
# print(len(ls))
# print(max(ls))
# print(min(ls))
# print(sum(ls))

#Pass list to a function
# def display(list):
#      print('List is', list)
#      list = ['Rita', 'Sita', 'Mita', 'Kita']
#      display(list)

# def avg_sum(lst):
#     print('list is', lst)
#     print('sum is', sum(lst))
#     avg=sum(lst)/len(lst)
#     print('avg is', avg)

# lst=[10, 20, 30]
# avg_sum(lst)

#Return list from a function
def countries():
    ctry = ['Nepal', 'India', 'China', 'Bangladesh']
    return ctry 

lst = countries()
print(len(lst))
for C in lst:
    print('Asian Country : ', C)



