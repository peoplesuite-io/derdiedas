// Offline support. Page: network first so updates show at once. Everything else: cache first.
const C='ddd-__V__',CORE=__CORE__,AUDIO=__AUDIO__;
// One missing clip must not stop the app working offline, so clips are fetched separately.
async function clips(){const c=await caches.open(C);const q=AUDIO.slice();
 await Promise.all([1,2,3,4,5,6].map(async()=>{while(q.length){const u=q.pop();try{await c.add(u)}catch(e){}}}))}
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)).then(clips));self.skipWaiting()});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('ddd-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
// Safari asks for audio in byte ranges and rejects a full response, so cut the range out ourselves.
async function part(res,range){const m=/bytes=(\d*)-(\d*)/.exec(range),b=await res.arrayBuffer(),n=b.byteLength;
 let s=m&&m[1]?+m[1]:0,e=m&&m[2]?Math.min(+m[2],n-1):n-1;if(m&&!m[1]&&m[2]){s=Math.max(0,n-m[2]);e=n-1}
 if(!m||s>e)return new Response(null,{status:416,headers:{'Content-Range':'bytes */'+n}});
 return new Response(b.slice(s,e+1),{status:206,headers:{'Content-Type':'audio/mpeg','Accept-Ranges':'bytes','Content-Range':`bytes ${s}-${e}/${n}`,'Content-Length':String(e-s+1)}})}
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
 if(r.mode==='navigate'){e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put('index.html',cp))}return res}).catch(()=>caches.match('index.html')));return}
 const range=r.headers.get('range');
 e.respondWith(caches.match(r.url).then(hit=>hit?(range?part(hit,range):hit):fetch(r)))});
