"""Builds index.html and sw.js from src/. Run: python3 build.py"""
import json,os,hashlib
os.chdir(os.path.dirname(os.path.abspath(__file__)))
rd=lambda f:open('src/'+f,encoding='utf8').read().strip()
t=rd('template.html')
for k,f in(('__WORDS__','words.txt'),('__TEST__','test-words.txt'),('__LESSON__','lesson17.txt'),('__CASES__','cases.txt'),('__RULES__','rules.js')):
    assert t.count(k)==1,k;t=t.replace(k,rd(f))
open('index.html','w',encoding='utf8').write(t+'\n')
core=['./','index.html','manifest.webmanifest','nunito.woff2','icon-180.png','icon-192.png','icon-512.png']
aud=['audio/'+a for a in sorted(os.listdir('audio'))]
h=hashlib.sha1()
for f in core[1:]+aud:h.update(open(f,'rb').read())
s=rd('sw.js').replace('__V__',h.hexdigest()[:10]).replace('__CORE__',json.dumps(core)).replace('__AUDIO__',json.dumps(aud))
open('sw.js','w',encoding='utf8').write(s+'\n')
print('built',len(aud),'clips')
