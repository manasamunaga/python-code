name = "kiran reddy"

for ch in name:
    if ch != ' ' and name.index(ch) == name.find(ch):
        count = 0

        for x in name:
            if x == ch:
                count += 1

        print(ch, ":", count)