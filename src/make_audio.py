"""Records missing clips. Run: python3 src/make_audio.py path/to/de_DE-thorsten-high.onnx"""
import io,os,re,subprocess,sys,wave
from concurrent.futures import ThreadPoolExecutor
from piper import PiperVoice,SynthesisConfig
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def slug(s):
    s=s.lower()
    for a,b in(('ä','ae'),('ö','oe'),('ü','ue'),('ß','ss'),(' ','-')):s=s.replace(a,b)
    return re.sub('[^a-z-]','',s)
rows=lambda f:[l.rstrip('\n').split('|') for l in open(f'{root}/src/{f}',encoding='utf8') if l.strip()]
G={};jobs=[]
for f in('words.txt','test-words.txt','lesson17.txt'):
    for w,a,*_ in rows(f):G[w]=a;jobs.append((slug(a+' '+w),f'{a} {w}.'))
G.update(Drucker='der',Supermarkt='der',Schuhe='pl',Tomaten='pl',Kinder='pl')
def form(k,g,c):
    if k=='d':return('den' if c=='a' else 'der') if g=='der' else 'das' if g=='das' else 'die'
    return('k' if k=='k' else '')+('einen' if g=='der' and c=='a' else 'eine' if g in('die','pl') else 'ein')
for i,(s,k,n,c,v,e) in enumerate(rows('cases.txt'),1):
    f=form(k,G[n],c);f=f.capitalize() if s.startswith('_') else f
    jobs.append((f'c{i:03d}',s.replace('_',f)))
    if '--list' in sys.argv:print(jobs[-1][1])
if '--list' in sys.argv:sys.exit()
voice=PiperVoice.load(sys.argv[1]);cfg=SynthesisConfig(length_scale=1.55,noise_scale=.33,noise_w_scale=.33)
def enc(j):
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','wav','-i','-','-af','silenceremove=start_periods=1:start_threshold=-50dB,loudnorm=I=-16:TP=-1.5','-ac','1','-ar','22050','-codec:a','libmp3lame','-b:a','48k',f'{root}/audio/{j[0]}.mp3'],input=j[1],check=True)
with ThreadPoolExecutor(3) as ex:
    fs=[]
    for name,text in jobs:
        if os.path.exists(f'{root}/audio/{name}.mp3'):continue
        b=io.BytesIO()
        with wave.open(b,'wb') as w:voice.synthesize_wav(text,w,syn_config=cfg)
        fs.append(ex.submit(enc,(name,b.getvalue())))
    for f in fs:f.result()
print('new clips',len(fs))
