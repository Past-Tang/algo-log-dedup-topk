import glob
from collections import Counter
line = open(glob.glob('/input/*')[0].replace('in','out'),'a')
counts = Counter(sorted(filter(len, open(glob.glob('/input/*')[0]).read().split('\n'))))
for value, count in counts.most_common(10): print(value, count, file = line)