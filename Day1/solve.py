from collections import Counter
from functools import reduce
import operator

ids = Counter(open("input.txt", "r").read().strip().splitlines())
#Part 1 print(reduce(operator.mul, map(lambda x: int(x[0]), ids.most_common(3)), 1))

print(reduce(operator.mul, map(lambda x: int(x[0]), ids.most_common()[-3:]), 1))