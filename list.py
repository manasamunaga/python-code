list1 = [1, 4, 5, 1, 2, 3, 5, 6]

duplicate = False

for i in list1:
    if list1.count(i) > 1:
        duplicate = True
        break

print(duplicate)