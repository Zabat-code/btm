const fs=require('fs'),vm=require('vm'),assert=require('assert'),{createHash}=require('crypto');
global.window=global;global.document={baseURI:'https://example.test/jugar/'};
const timers=global.setTimeout;global.setTimeout=(fn,ms)=>timers(fn,ms===30000?30000:1);
const data=[Buffer.from('primera-parte'),Buffer.from('segunda-parte')];
const parts=data.map((b,i)=>({url:'part'+i,bytes:b.length,sha256:createHash('sha256').update(b).digest('hex')}));
let cacheMap=new Map(),calls=[0,0],failed=false;
global.caches={open:async()=>({match:async k=>cacheMap.has(k)?new Response(cacheMap.get(k)):undefined,put:async(k,r)=>{cacheMap.set(k,Buffer.from(await r.arrayBuffer()))},delete:async k=>cacheMap.delete(k)})};
global.fetch=async(url)=>{const i=Number(new URL(url).pathname.slice(-1));calls[i]++;
 if(i===1&&!failed){failed=true;return new Response(new ReadableStream({start(c){c.enqueue(data[i].subarray(0,3));c.error(new Error('network error injected'))}}))}
 return new Response(data[i]);};
function memoryFS(){const m=Buffer.alloc(128);return {m,open:()=>({}),close:()=>{},write:(f,b,o,n,pos)=>{Buffer.from(b).copy(m,pos,o,o+n);return n},read:(f,b,o,n,pos)=>{b.set(m.subarray(pos,pos+n),o);return n}}}
vm.runInThisContext(fs.readFileSync('/media/gerardo/1C02208A02206ACA/Braviestale-entregas-20261012/publicacion-auditoria-v017/docs/jugar/archive-transport.js','utf8'));
(async()=>{let F=memoryFS(),n=await downloadGameArchive(F,parts,'test-archive',()=>{},()=>{});
assert.equal(n,data[0].length+data[1].length);assert.deepEqual(F.m.subarray(0,n),Buffer.concat(data));assert.deepEqual(calls,[1,2]);
let F2=memoryFS();await downloadGameArchive(F2,parts,'test-archive',()=>{},()=>{});assert.deepEqual(calls,[1,2]);assert.deepEqual(F2.m.subarray(0,n),Buffer.concat(data));
// Corrupt persisted part must be removed and fetched again.
const key=[...cacheMap.keys()][0];cacheMap.set(key,Buffer.from('bad'));await downloadGameArchive(memoryFS(),parts,'test-archive',()=>{},()=>{});assert.deepEqual(calls,[2,2]);
// Exhausted network errors must reject, never signal a ready archive.
cacheMap.clear();let errors=0;global.fetch=async()=>{errors++;throw Error('network error')};await assert.rejects(downloadGameArchive(memoryFS(),parts,'other',()=>{},()=>{}));assert.equal(errors,4);
console.log('PASS: partial retry, exact bytes, persisted resume, corrupt-cache recovery, bounded failure');})();
