import os
from collections import Counter
x, = os.listdir('/input')
counts = Counter(sorted(filter(None, open('/input/' + x).read().split('\n'))))
rows = open('/output/' + x[:-2] + 'out', 'x')
for value, count in counts.most_common(10):
    print(value, count, file = rows)