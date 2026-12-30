#Dictionary is a data-typenused to store key value pair, key are imutable object and denoted by {}
d1 = {"name": "rakesh", "course": "python", "price": 3000}
print(d1)

name = d1["name"]
print(name)

for k,v in d1.items():
    print(k ,'...', v)

for v in d1.values():
    print(v)

for k in d1.keys():
    print(k)

