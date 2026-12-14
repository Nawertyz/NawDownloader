"""Live Render benchmark. Supply only a public post you have permission to save."""
import argparse
import hashlib
import io
import json
import time
import urllib.error
import urllib.request
import zipfile

def post(path,**fields):
    req=urllib.request.Request('https://naw-downloader-api.onrender.com/api/'+path,
        data=json.dumps(fields).encode(),headers={'Content-Type':'application/json'})
    start=time.monotonic()
    try:
        with urllib.request.urlopen(req,timeout=90) as r:
            mime=r.headers.get_content_type()
            body=r.read()
    except urllib.error.HTTPError as error:
        print(path,error.code,round(time.monotonic()-start,3))
        raise SystemExit('API rejected request') from None
    print(path,mime,len(body),round(time.monotonic()-start,3))
    return mime,body

def check(url,compare):
    args={'url':url}
    mime,raw=post('inspect',**args)
    assert mime=='application/json'
    data=json.loads(raw)
    assert data['ok'] is True and data['snapshotId'] and data['items']
    args['snapshotId']=data['snapshotId']
    assert data['detectedType']=='image'
    assert all(i.get('downloadable') is True and i.get('kind')=='image' for i in data['items'])
    ids=[i['index'] for i in data['items']]
    assert all(type(i) is int and i>0 for i in ids) and len(ids)==len(set(ids))
    def single(i):
        mime,b=post('download/image',index=i,**args)
        assert mime in ('image/jpeg','image/webp','image/png')
        return b
    base=[single(i) for i in ids[:3]] if compare and len(ids)>=3 else []
    hashes=set()
    for n in range(0,len(ids),3):
        group=ids[n:n+3]
        if len(group)==1:
            files=[single(group[0])]
        else:
            mime,b=post('download/images',indices=group,**args)
            assert mime=='application/zip'
            with zipfile.ZipFile(io.BytesIO(b)) as z:
                assert len(z.infolist())==len(group)
                assert all(f.file_size<=8388608 for f in z.infolist())
                files=[z.read(f) for f in z.infolist()]
        if n==0 and base:assert files==base
        for b in files:
            assert b.startswith((b'\xff\xd8\xff',b'\x89PNG\r\n\x1a\n')) or (b[:4]==b'RIFF' and b[8:12]==b'WEBP')
            hashes.add(hashlib.sha256(b).digest())
    print(len(ids),'requested,',len(hashes),'unique')
    assert len(ids)==len(hashes)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('url')
    p.add_argument('--compare',action='store_true',help='also fetch the first three individually')
    options=p.parse_args()
    check(options.url,options.compare)
