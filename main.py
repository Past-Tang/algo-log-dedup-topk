import os
from collections import Counter
e = os.environ.get
for name in os.listdir(i := e('MAKEFUN_INPUT_DIR', '/input')):
    open(e('MAKEFUN_OUTPUT_DIR', '/output') + '/' + name[:-2] + 'out', 'w', encoding='utf-8').write('\n'.join(f'{key} {-count}' for count, key in sorted((-count, key) for key, count in Counter(filter(None, open(i + '/' + name, encoding='utf-8').read().split('\n'))).items())[:10]))
