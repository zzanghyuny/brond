import json, pickle, math
S=json.load(open('/home/claude/work/r1/data/rank2025.json')); R={(s['sido'],s['name']):s for s in S}
POLY=pickle.load(open('/home/claude/work/r1/geo/poly.pkl','rb')); K=math.cos(math.radians(36.3))
NAT=4647
PH={1:'서초_08',2:'강남_00',3:'용산_06',4:'과천_05',5:'송파_04',6:'성남_04',7:'성동_02',8:'서울중구_14',9:'마포_19',10:'종로_06','이천':'이천_10'}
META=json.load(open('/home/claude/work/r1/ph/meta.json'))
def cred(k):
    m=META[f'ph/{PH[k]}.jpg']; return f'{m[0]} · 한국관광공사 {m[3]}' if m[3] and '한국관광공사' not in m[3] else f'{m[0]} · 한국관광공사'
TOP=S[:10]
SRC='국세청 국세통계 4-2-15 근로소득 연말정산(주소지), 2025년 귀속'
