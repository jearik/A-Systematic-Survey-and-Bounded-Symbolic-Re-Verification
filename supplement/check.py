"""Reproduce counts and validate the study, figure and table data."""
import csv, json
from pathlib import Path
from collections import Counter
base=Path(__file__).resolve().parent
def read(name):
    with (base/name).open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f))
rows=read('StudyMap.csv')
selection=read('Selection.csv')
t=json.loads((base/'origin_export.json').read_text(encoding='utf8'))
# 两批次分别复算，关联记录不重复计数。
assert len(rows)==len({x['Reference'] for x in rows})==len({x['ID'] for x in rows})==125
assert len(selection)==len({x['ID'] for x in selection})==202
assert {x['ID'] for x in selection if x['Disposition']=='Included'}=={x['ID'] for x in rows}
assert Counter(x['Disposition'] for x in selection if x['Round']=='1')==dict(Included=101,Background=14,Excluded=15)
assert Counter(x['Disposition'] for x in selection if x['Round']=='2')==dict(Included=24,Background=1,Excluded=45,Linked=2)
def count(group):
    return [str(sum(x['Evidence']==k for x in group)) for k in 'ABCDE']
# 逐行核对矩阵、账本分组和附录引用编号。
for name,*nums in t['Fig6Matrix'][1:]:
    g=[x for x in rows if name=='Total' or x['Mechanism']==name]
    assert count(g)+[str(len(g))]==nums
for row in t['T5Ledger'][1:]:
    name,n,*nums=row
    g=[x for x in rows if name=='Total' or ('Primary evidence' if x['Mechanism']=='Ledger-mediated' else {'Yes':'Other mechanism primary','No':'No ledger','Unclear':'Unclear'}[x['Ledger']])==name]
    assert len(g)==int(n) and count(g)==nums
assert Counter(x['Ledger'] for x in rows)==dict(Yes=109,No=15,Unclear=1)
for name,k,n,refs in t['Index125'][1:]:
    g={x['Reference'] for x in rows if x['Mechanism']==name and x['Evidence']==k}
    assert len(g)==int(n) and g==set(refs.strip('[]').split(', '))
codes='AN Replay Rev MA SK MITM Imp UL PFS KCI'.split()
for key,row in zip(codes,t['T6Claims'][1:],strict=True):
    n=sum(key in x['Properties'].split(';') for x in rows)
    assert row[1:]==[str(n),f'{100*n/125:.1f}%']
    print(key,row[0],n)
assert sum(bool(x['Properties']) for x in rows)==122
# 采用同一单位复算图7的六组时延。
for name,ms,rate in [('LAN',.5,100),('Wi-Fi',3,50),('5G',10,100),('LTE-M',100,1),('NB-IoT',1600,.06),('GEO',550,10)]:
    print(name,round(3*ms+8*1036/(rate*1000)+.247993,4),'ms')

# 从匿名配对频数复算四项一致性；不把共识结果当作原始配对。
def agreement(pairs,expected):
    n=len(pairs)
    a,b=map(Counter,zip(*pairs))
    match=sum(x==y for x,y in pairs)
    pe=sum(a[k]*b[k] for k in a)/n**2
    k=(match/n-pe)/(1-pe)
    assert (n,match,round(k,3))==expected
    print('Agreement:',match,n,round(k,6))
s=[(r['first'],r['second']) for r in read('ScreeningAgreement.csv') for _ in range(int(r['n']))]
agreement(s,(131,122,.807))
agreement([(x=='include',y=='include') for x,y in s],(131,123,.814))
coded=[r for r in read('CodingAgreement.csv') for _ in range(int(r['Count']))]
for key,expected in [('Method',(100,79,.683)),('Evidence',(100,74,.667))]:
    agreement([(r[key+'1'],r[key+'2']) for r in coded],expected)
assert sum(r['Method1']!=r['Method2'] or r['Evidence1']!=r['Evidence2'] for r in coded)==41
# 检查文献与筛选记录的关联及非纳入项的去向。
non=read('NonInclusions.csv')
assert len(non)==77 and {r['ID'] for r in non}=={r['ID'] for r in selection if r['Disposition']!='Included'}
assert all(r['Reason'] and 'undefined' not in r['Reason'] for r in non)
for key,entry in zip(codes,t['T7Joint'][1:],strict=True):
    g=[r for r in rows if key in r['Properties'].split(';')]
    assert entry[1:]==[str(len(g))]+count(g)
assert sum('AN' in r['Properties'].split(';') and 'UL' not in r['Properties'].split(';') for r in rows)==61
# 证据与属性互相独立；逐项验算图件、年度分组和跨表合计。
assert all(set(r['Properties'].split(';'))<=set(codes+['']) for r in rows)
assert len(t['Index125'])==1+len(set((x['Mechanism'],x['Evidence']) for x in rows))
assert sum(int(r[2]) for r in t['Index125'][1:])==len(rows)
assert sum('MA' in x['Properties'].split(';') and x['Evidence']=='A' for x in rows)==23
for label,n in t['Fig4Mechanisms'][1:]:
    assert sum(r['Mechanism'].replace('-','')==label.replace('-','') for r in rows)==int(n)
for k,line,n in zip('ABCDE',t['Fig5Evidence'][1:],count(rows),strict=True):
    assert line[0].startswith(k) and line[1:]==[n,f'{100*int(n)/125:.1f}%']
# 书目年份只供描述；不代替资格判定中的首次发表日。
years={r['ID']:r['BibliographicYear'] for r in read('SourcePointers.csv')}
assert len(years)==125
for group in ['ByYear','ByRound']:
    for label,*vals in t[group][1:]:
        g=[r for r in rows if (years[r['ID']] if group=='ByYear' else r['Round'])==label]
        assert vals==[str(len(g))]+count(g)+[str(sum(r['Ledger']=='Yes' for r in g)),str(sum(r['Mechanism']=='Ledger-mediated' for r in g))]
for lo,hi in [(2021,2023),(2024,2025),(2026,2026)]:
    g=[r for r in rows if lo<=int(years[r['ID']])<=hi]
    print(lo,hi,len(g),count(g),sum(r['Mechanism']=='Ledger-mediated' for r in g))
print('OK: 202 records, 125 studies, property matrix, round/year totals and agreement.')
