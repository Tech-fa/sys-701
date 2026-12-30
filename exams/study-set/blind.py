import json,sys,random
# strips keys: usage blind.py part.json > out.txt
qs=json.load(open(sys.argv[1])); r=random.Random(5)
for q in qs:
    print(f"\n### {q['id']} [{q['objective']}] {q['type']} {q.get('kind','')}\n{q['stem']}")
    for e in q.get('exhibits',[]): print(f"--{e['title']}--\n{e['text']}")
    if q['type']=='mc':
        c=q['choices'][:]; r.shuffle(c)
        for l,x in zip('ABCDE',c): print(f"{l}. {x['text']}")
    elif q['kind']=='fields':
        for row in q['rows']:
            print('*',row['label'],'|',' | '.join(f"{c}: {sorted(x['options'])}" for c,x in zip(q['columns'],row['cells'])))
    elif q['kind']=='order':
        s=q['steps'][:]; r.shuffle(s); print('ORDER:',*['\n- '+x['text'] for x in s])
    else:
        print('PICK',q['pick'],*['\n%d) %s'%(i+1,x['text']) for i,x in enumerate(q['lines'])])
