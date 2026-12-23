import asyncio,edge_tts,ssl,os,subprocess,wave,edge_tts.communicate as EC,json
ca='/root/.ccr/ca-bundle.crt'
if os.path.exists(ca): EC._SSL_CTX=EC.SSL_CTX=ssl.create_default_context(cafile=ca)
N={'hook':'직장인 연봉이 가장 높은 동네, 어디일까요?',
'10':'10위, 서울 종로구. 오천구백이십오만 원.','9':'9위, 마포구. 오천구백사십만 원.','8':'8위, 서울 중구. 육천사십사만 원.','7':'7위, 성동구. 육천백이십일만 원.',
'6':'6위, 경기 성남시. 육천이백이십일만 원. 인구 오십만 넘는 시 중에는 일등입니다.','5':'5위, 송파구. 육천사백이만 원.',
'4':'4위, 경기 과천시. 칠천이백십삼만 원. 서울 밖에서 일등입니다.','3':'3위, 용산구. 팔천삼백십사만 원.','2':'2위, 강남구. 구천삼백십일만 원.',
'1':'1위는, 서초구입니다. 구천사백십일만 원. 전국 평균의 두 배가 넘습니다.',
'sum':'그런데, 이건 사는 곳 기준입니다.','twist':'회사가 있는 곳으로 따지면, 일등은 경기 이천시. 팔천사백만 원입니다. 서초구는 십위로 밀려납니다.',
'end':'우리 동네는 무슨 색일까요? 댓글에 동네 이름을 남겨 주세요.'}
for k,t in N.items():
    asyncio.run(edge_tts.Communicate(t,'ko-KR-InJoonNeural',rate='+39%',pitch='-3Hz').save(f'tts/{k}.mp3'))
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f'tts/{k}.mp3','-af','silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse','-ar','44100','-ac','1',f'tts/{k}.wav'],check=True)
    with wave.open(f'tts/{k}.wav') as w: print(k,round(w.getnframes()/44100,2))
