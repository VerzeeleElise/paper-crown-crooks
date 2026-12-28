"""Voice-over: python3 ../../kit/tts.py  (run in a story folder; reads story.json, writes v1.wav/v1.json ...)"""
import json,os,re,sys,urllib.request,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
C=os.path.expanduser('~/.cache/kokoro');os.makedirs(C,exist_ok=True)
for f in('kokoro-v1.0.onnx','voices-v1.0.bin'):
    if not os.path.exists(f'{C}/{f}'):
        urllib.request.urlretrieve('https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'+f,f'{C}/{f}.part');os.rename(f'{C}/{f}.part',f'{C}/{f}')
k=Kokoro(f'{C}/kokoro-v1.0.onnx',f'{C}/voices-v1.0.bin');J=json.load(open('story.json'))
SUB=['Zorbin','Plimtok','Grastin','Welbrun','Fandrik','Morvell']  # nonsense stand-ins, swapped for the phonemes in "say"
def phon(x):
    use=[]
    for (w,p),z in zip(J.get('say',{}).items(),SUB,strict=False):
        if w in x: x=x.replace(w,z);use.append((k.tokenizer.phonemize(z,'en-us').strip(),p))
    x=J.get('spoken',{}).get(x,x);x=re.sub(r'\b1[78]\d\d\b',lambda y:{'17':'seventeen','18':'eighteen'}[y[0][:2]]+' '+num(int(y[0][2:])),x);x=re.sub(r'\b\d{1,3}\b',lambda y:num(int(y[0])),x)
    ph=k.tokenizer.phonemize(x,'en-us')
    for z,p in use: assert z in ph,(z,ph);ph=ph.replace(z,p)
    return ph
def num(n):
    a='zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split();b='_ _ twenty thirty forty fifty sixty seventy eighty ninety'.split()
    if n<20:return a[n]
    if n<100:return b[n//10]+('-'+a[n%10] if n%10 else '')
    return a[n//100]+' hundred'+(' and '+num(n%100) if n%100 else '')
assert num(250)=='two hundred and fifty' and num(17)=='seventeen'
for ep in sys.argv[1:] or J['parts']:
    out=[np.zeros(3600)];t=.15;meta=[]
    for s,p in J['parts'][ep]:
        a,sr=k.create(phon(s),voice='am_michael',speed=1.04,lang='en-us',is_phonemes=True)
        nz=np.where(np.abs(a)>.01)[0];a=a[max(0,nz[0]-400):nz[-1]+1200]
        meta.append(dict(text=s,start=t,end=t+len(a)/sr));out+=[a,np.zeros(int(sr*p))];t+=len(a)/sr+p
    sf.write(f'v{ep}.wav',np.concatenate(out),24000);json.dump(meta,open(f'v{ep}.json','w'))
    print(ep,round(t,1),[(i,round(m['start'],2),round(m['end'],2)) for i,m in enumerate(meta)])
