import re
p = '.'
lines = open(p, encoding='utf-8').read().split('\n')
out = []
for ln in lines:
    out.append(ln)
    m = re.match(r'^(\s*)for c in sorted\(S\["(\w+)"\]\):\s*$', ln)
    if m:
        out.append(m.group(1) + '    CUR[0] = c')
open(p, 'w', encoding='utf-8').write('\n'.join(out))
print(open(p, encoding='utf-8').read().count('CUR[0] = c'))
