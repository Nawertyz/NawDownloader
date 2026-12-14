import {createHash} from 'node:crypto';
import {buildZip} from './photo-download.mjs';
import {prepareVideoDownload} from './video-download.mjs';
import {resolveShareLink} from './share-links.mjs';

// The client sends successive pairs. Keep the media in memory only for this request.
export async function videoPair(lines,classify,prepare=prepareVideoDownload,resolve=resolveShareLink){
  if(typeof lines!=='string')return null;
  const urls=lines.trim().split(/\r?\n/);
  if(!lines.trim()||urls.length>2)return null;
  const resolved=await Promise.allSettled(urls.map(async value=>{
    if(!/^https:\/\/[^\s]+$/i.test(value))throw Error('INVALID_URL');
    const {platform,url}=classify(value);
    if(!['tiktok','douyin'].includes(platform))throw Error('UNSUPPORTED');
    const link=await resolve(url,platform);
    if(!link.ok||link.detectedType!=='video')throw Error('NOT_VIDEO');
    return {platform,url,link};
  }));
  const unique=new Set();
  const outcomes=await Promise.allSettled(resolved.map(async result=>{
    if(result.status!=='fulfilled')throw Error('INVALID');
    const {url,platform,link}=result.value;
    if(unique.has(link.url))throw Error('DUPLICATE');
    unique.add(link.url);
    const {data,mime}=await prepare(url,platform,{resolve:async()=>link});
    if(mime!=='video/mp4'||!Buffer.isBuffer(data)||data.length<512||
        data.length>35*1024*1024||data.toString('ascii',4,8)!=='ftyp'||
        !data.includes(Buffer.from('moov'))||!data.includes(Buffer.from('mdat')))throw Error('INVALID_MP4');
    return data;
  }));
  const hashes=new Set(),files=[];
  for(const [i,result] of outcomes.entries()){
    if(result.status!=='fulfilled')continue;
    const hash=createHash('sha256').update(result.value).digest('hex');
    if(hashes.has(hash))continue;
    hashes.add(hash);
    files.push({name:'Naw-'+(i+1)+'-'+hash.slice(0,16)+'.mp4',data:result.value});
  }
  return {saved:files.length,zip:files.length?buildZip(files):null};
}
