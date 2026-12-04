from collections import Counter
from functools import reduce

numbers = []

for i in open("input", "r"):
    numbers.append(int(i.strip()))


cnt = Counter(numbers)
print(cnt)
print(reduce(lambda acc, curr: acc * curr[0], cnt.most_common(3), 1))


print(reduce(lambda acc, curr: acc * curr[0], cnt.most_common()[-1:-4:-1], 1))
