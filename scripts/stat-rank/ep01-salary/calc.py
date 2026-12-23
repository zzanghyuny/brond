import json
R=[r.split('|') for r in open('raw2025.txt').read().replace('\n','').split(';') if r]
tot={r[0]:(int(r[2]),int(r[3])) for r in R if not r[1]}
S=[dict(name=r[0].replace('미추홀구(남구)','미추홀구'),sido=r[1],n=int(r[2]),amt=int(r[3])) for r in R if r[1]]
S.append(dict(name='세종시',sido='세종',n=tot['세종'][0],amt=tot['세종'][1]))
for s in S: s['avg']=s['amt']/s['n']*100   # 만원
S.sort(key=lambda s:-s['avg'])
for i,s in enumerate(S,1): s['rank']=i
if __name__=='__main__':
    print(len(S),'전국',tot['전국'][1]/tot['전국'][0]*100)
    for sd in {s['sido'] for s in S}:
        a=sum(s['n'] for s in S if s['sido']==sd);b=sum(s['amt'] for s in S if s['sido']==sd)
        if (a,b)!=tot[sd]: print('합계 불일치',sd,a,b,tot[sd])
    for s in S[:30]+S[-10:]: print(s['rank'],s['sido'],s['name'],round(s['avg'],1),s['n'])
    print('비수도권',[(s['rank'],s['sido'],s['name'],round(s['avg'])) for s in S if s['sido'] not in('서울','경기','인천')][:8])
    print('전국평균 초과',sum(s['avg']>tot['전국'][1]/tot['전국'][0]*100 for s in S))
    json.dump(S,open('rank2025.json','w'),ensure_ascii=False,indent=0)
