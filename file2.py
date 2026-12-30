rf = open('data.txt','r')
print(rf)
print(rf.read())

print('............')

with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())

#3.append file:
ap = open('data.txt', 'a')
ap.write('\nNear the office we have Bagmati bridge.\n')
ap.close()

print('appended..........')

with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())