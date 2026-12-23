import asyncio,edge_tts,json,subprocess,os,sys
import edge_tts.communicate as _c
_c._SSL_CTX.load_verify_locations(os.path.expanduser('~/.ccr/ca-bundle.crt'))
L=[('hook','공공기관 174곳이, 수도권을 떠납니다.'),
('move','직원만 약 3만 5천 명. 이르면 내년 하반기부터 움직여요.'),
('sejong','가장 많이 받는 곳은 세종, 스물일곱 곳. 한국은행도 세종으로 가요. 단, 법을 고쳐야 해서 시기는 아직 안 정해졌어요.'),
('daejeon','2위 대전은 열아홉 곳. 한국과학기술연구원, 키스트가 내려가요.'),
('gangwon','3위 강원은 열여덟 곳. 보건과 생명 기관이 한데 모여요.'),
('jeonbuk','전북엔 돈을 굴리는 기관이 모여요. 농협중앙회와 한국투자공사, 공제회만 아홉 곳이에요.'),
('busan','부산은 코트라와 서울보증보험, 경북 영천은 한국마사회.'),
('rank','우리 지역은 몇 곳일까요? 가장 적은 곳은 제주, 단 한 곳이에요.'),
('twist','그런데 이번엔 빠진 게 있어요. 1차 때 직원들이 받던, 아파트 특별공급이에요.'),
('seoul','떠난 자리는요? 규모가 큰 땅은, 수도권 주택 용지로 쓰는 걸 먼저 검토해요.'),
('end','우리 지역, 많이 받은 걸까요? 댓글로 알려 주세요.')]
os.makedirs('tts',exist_ok=True)
async def f(k,t):
    await edge_tts.Communicate(t,'ko-KR-InJoonNeural',rate='+25%').save(f'tts/{k}.mp3')
async def main():
    for k,t in L: await f(k,t)
asyncio.run(main()); D={}
for k,t in L:
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'tts/{k}.mp3','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','48000','-ac','1',f'tts/{k}.wav'])
    D[k]=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'tts/{k}.wav']))
    print(k,round(D[k],2))
json.dump(D,open('tts/dur.json','w')); print(sum(D.values()))
