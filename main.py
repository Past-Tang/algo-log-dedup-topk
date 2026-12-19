import os
from collections import Counter
for name in os.listdir('/input'):
    counts = Counter(open('/input/' + name).read().split('\n'))
    open('/output/' + name[:-2] + 'out', 'w').write('\n'.join(f'{value} {-count}' for count, value in sorted((-count, value) for value, count in counts.items() if value)[:10]))