import test from 'node:test';
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
const html=readFileSync(new URL('../public/preview.html',import.meta.url),'utf8');
const source=html.slice(html.indexOf('async function fetchWithBackoff'),html.indexOf("form.addEventListener('submit'"));
for(const [codes,delays] of [[[429,200],[3000]],[[429,429,429],[3000,3000]],[[500],[]]]){
 test('Retry preview '+codes.join(' → '),async()=>{
  const waits=[], requests=[];
  const retry=vm.runInNewContext(source+';fetchWithBackoff',{status:{},setTimeout(fn,n){waits.push(n);fn()},async fetch(url,options){
   requests.push([url,options.body]);return new Response(null,{status:codes[requests.length-1],headers:{'retry-after':'3'}});
  }});
  const response=await retry('/api/download/image',{body:'same image'});
  assert.equal(response.status,codes.at(-1));
  assert.deepEqual(waits,delays);
  assert.deepEqual(requests,codes.map(()=>['/api/download/image','same image']));
 });
}
