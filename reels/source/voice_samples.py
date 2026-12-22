import numpy as np, soundfile as sf, os, subprocess
from kokoro_onnx import Kokoro
from misaki import zh
D=os.path.dirname(os.path.abspath(__file__)); OUT='/home/user/UOWbonuskit/reels/voice-samples'
g2p=zh.ZHG2P(); k=Kokoro(os.path.join(D,'kokoro-v1.0.onnx'),os.path.join(D,'voices-v1.0.bin'))
voices=[v for v in k.get_voices() if v[:3] in ('zf_','zm_')]; print(voices)
LINES=['大脑最需要的十件事，一分钱都不用花！','第一，起床先喝水，不要一醒来就滑手机哦！','第六，傍晚也出去走一走，跟大脑说：放工啰！']
ph=[ (lambda p: p[0] if isinstance(p,tuple) else p)(g2p(t)) for t in LINES]
NAMES={'zf_xiaobei':'female-1-xiaobei','zf_xiaoni':'female-2-xiaoni','zf_xiaoxiao':'female-3-xiaoxiao-current','zf_xiaoyi':'female-4-xiaoyi',
       'zm_yunjian':'male-1-yunjian','zm_yunxi':'male-2-yunxi','zm_yunxia':'male-3-yunxia','zm_yunyang':'male-4-yunyang'}
allp=[]
for v in voices:
    parts=[]
    for p in ph:
        a,sr=k.create(p,voice=v,speed=1.05,is_phonemes=True); parts+= [a/np.max(np.abs(a))*0.9, np.zeros(int(sr*0.5))]
    x=np.concatenate(parts); name=NAMES.get(v,v)
    sf.write('/tmp/_s.wav',x,sr)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/_s.wav','-af','loudnorm=I=-16:TP=-1.5','-c:a','libmp3lame','-b:a','128k',f'{OUT}/{name}.mp3'],check=True)
    print(name, round(len(x)/sr,1),'s')
