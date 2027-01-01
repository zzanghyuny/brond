import asyncio,edge_tts,subprocess,json,os
import edge_tts.communicate as c; c.SSL_CTX.load_verify_locations(os.path.expanduser('~/.ccr/ca-bundle.crt'))
N=dict(hook='2027년, 바뀌는 제도가 350가지예요. 내 돈과 집에 관련된 것만 골랐어요.',
rent='월세 사는 분, 세액공제 한도가 1,400만 원으로 늘어요. 청년이 월세 120만 원을 내면, 최대 238만 원을 돌려받아요.',
home='집 한 채에 직접 사는 분은, 종부세 공제가 14억 원이 돼요. 안 살면 12억, 그대로예요.',
first='마흔 전에 첫 집을 사면, 취득세를 최대 300만 원까지 깎아 줘요.',
pay='최저시급은 10,700원. 한 달이면 약 8만 원 올라요. 그런데 국민연금도, 10퍼센트로 올라요.',
baby='혼인신고를 하면, 부부에게 100만 원을 줘요. 7월부터는 아이를 낳으면, 첫째도 천만 원부터 받아요.',
loss='사라지는 것도 있어요. 대중교통비 40퍼센트 공제, 올해 쓴 돈부터는 없어요.',
sub='서른 넘은 자녀를 넣어 청약하는 분은, 11월 25일을 꼭 기억하세요. 같이 산 기간이 3년으로 늘어요.',
end='나는 몇 개나 해당되나요? 댓글로 알려 주세요.')
async def m():
    for k,t in N.items(): await edge_tts.Communicate(t,'ko-KR-InJoonNeural',rate='+25%',pitch='-3Hz').save(f'tts/{k}.mp3')
asyncio.run(m()); D={}
for k in N:
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'tts/{k}.mp3','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','1',f'tts/{k}.wav'],check=True)
    D[k]=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'tts/{k}.wav']))
json.dump(D,open('tts/dur.json','w')); print(D,sum(D.values()))
