from collections import Counter
from itertools import islice

total = 1
with open("input.txt", "r") as f:
    data = f.read().splitlines()
    temp = data
    str_list = [int(x) for x in temp]

    temp1 = Counter(str_list)
    temp2 = dict(sorted(temp1.items(), key=lambda item: item[1],reverse=True))
    for key in islice(temp2, 3):
        total = total * key
    print(total)