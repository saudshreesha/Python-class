#SET is unordered collection of unique elements wihout duplicate.

# s1 = {20, 10, 40, 40, 30, 20}
# print('Set ', s1)
#print(s1[4])

#add multiple data in set
# st = {"ram", "laxman", 2}
# for i in range(0,4):
#     st.add(i)

# print('Added data in set...', st)

# s3 = {1, 2, 3}
# if 3 in s3:
#     print(s3)
# else:
#     print('No element found')

#operations
# s3 = {5, 6, 7, 8}
# s4 = {7, 8, 8}
# print(s4.issubset(s3))
# if s4.issubset(s3):
#     for i in s4:
#         print(i)

#issuperset(s) #if s1 is a subset of s2 and s1 is not equal to s2, then s2 is superset.
# s2 = {1, 2, 3, 4, 4}
# s1 = {1, 2, 2}
# print(s1.issubset(s2))
# if s1.issubset(s2):
#     for i in s1:
#      print(i)

s1={1, 2, 3, 4, 6}
s2={2, 5, 7, 8}
un = s1.union(s2)
print(un)

res2=s1.intersection(s2)