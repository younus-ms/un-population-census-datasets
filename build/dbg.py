import json
D = json.load(open('.'))
S = D['series']
names = {c['c']: c['en'] for c in D['countries']}
for k in sorted(S):
    print(k, "|", ", ".join(f"{names.get(c,c)}:{len(S[k][c])}" for c in sorted(S[k])))
print()
print("marbase EG:", D.get('marbase', {}).get('EG'))
print("age countries:", sorted(D['age'].keys()))
