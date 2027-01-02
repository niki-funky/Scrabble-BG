const CACHE='slovo-1.46';
const FILES=['./','./index.html','./dictionary.txt.gz','./manifest.webmanifest','./icon-192.png','./icon-512.png'];
const OPTIONAL=['./meanings.json.gz'];
self.addEventListener('install',e=>e.waitUntil((async()=>{const cache=await caches.open(CACHE);await cache.addAll(FILES);await Promise.allSettled(OPTIONAL.map(f=>cache.add(f)))})()));
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('slovo-')&&k!==CACHE)await caches.delete(k);await self.clients.claim()})()));
self.addEventListener('fetch',e=>{
 if(e.request.method!=='GET'||new URL(e.request.url).origin!==self.location.origin)return;
 const url=new URL(e.request.url),optional=OPTIONAL.some(f=>new URL(f,self.registration.scope).pathname===url.pathname);
 if(!optional&&!FILES.some(f=>new URL(f,self.registration.scope).pathname===url.pathname)&&e.request.mode!=='navigate')return;
 e.respondWith((async()=>{const cache=await caches.open(CACHE);const cached=await cache.match(e.request,{ignoreSearch:true});if(cached)return cached;
 try{const response=await fetch(e.request);if(optional&&response.ok)await cache.put(e.request,response.clone());return response}catch(err){if(e.request.mode==='navigate')return await cache.match('./index.html');throw err}})());
});
