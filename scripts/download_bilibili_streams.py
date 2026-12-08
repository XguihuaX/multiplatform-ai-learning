#!/usr/bin/env python3
"""Download public Bilibili DASH streams, trying server-provided backups.
Temporary signed URL configs stay in the private output cache.
"""
import argparse,json,pathlib,subprocess,urllib.request,os
p=argparse.ArgumentParser();p.add_argument('bvid');p.add_argument('cid');p.add_argument('--out',default='.cache/video-retry');a=p.parse_args()
root=pathlib.Path(a.out);root.mkdir(parents=True,exist_ok=True)
h={'User-Agent':'Mozilla/5.0','Referer':f'https://www.bilibili.com/video/{a.bvid}/'}
u=f'https://api.bilibili.com/x/player/playurl?bvid={a.bvid}&cid={a.cid}&qn=32&fnval=16'
d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers=h),timeout=30))
if d['code']!=0:raise SystemExit('Playback API error '+str(d['code']))
files=[]
data=d['data']
if data.get('dash'):
 selected=[(typ,min(data['dash'][typ],key=lambda s:s.get('bandwidth',0))) for typ in ['video','audio']]
elif len(data.get('durl',[]))==1:
 selected=[('muxed',data['durl'][0])]
else:
 raise SystemExit('Unsupported playback format or multiple progressive segments')
for typ,s in selected:
 urls=[s.get('baseUrl') or s.get('base_url') or s['url']]+(s.get('backupUrl') or s.get('backup_url') or [])
 dst=root/f'{a.bvid}-{typ}.m4s';ok=False
 for i,url in enumerate(urls):
  cfg=root/f'{a.bvid}-{typ}.curl';cfg.write_text('url = '+json.dumps(url)+'\n');cfg.chmod(0o600)
  r=subprocess.run(['curl','--http1.1','--range','0-','--fail','-L','--connect-timeout','10','--max-time','120','-A',h['User-Agent'],'-e',h['Referer'],'-K',str(cfg),'-o',str(dst)],capture_output=True)
  print(typ,'candidate',i,'result',r.returncode,flush=True)
  if r.returncode==0:ok=True;break
  # Bounded byte ranges also work when the CDN rejects an open-ended range.
  try:
   offset=0;total=None
   with dst.open('wb') as target:
    while total is None or offset<total:
     end=offset+1048575 if total is None else min(offset+1048575,total-1)
     req=urllib.request.Request(url,headers={**h,'Range':f'bytes={offset}-{end}'})
     with urllib.request.urlopen(req,timeout=30) as response:
      cr=response.headers.get('Content-Range','')
      if response.status!=206 or not cr.startswith(f'bytes {offset}-'):
       raise ValueError('Unexpected range response')
      interval,size=cr[6:].split('/');lo,hi=map(int,interval.split('-'))
      if total is not None and total!=int(size):raise ValueError('Size changed')
      total=int(size);chunk=response.read()
      if len(chunk)!=hi-lo+1 or hi>end:raise ValueError('Incomplete range')
      target.write(chunk);offset+=len(chunk)
   if total and offset==total:
    print(typ,'candidate',i,'bounded ranges saved',total,flush=True)
    ok=True;break
  except Exception as exc:
   print(typ,'candidate',i,'ranges failed',type(exc).__name__,flush=True)
 if not ok:raise SystemExit('All supplied '+typ+' endpoints failed')
 files.append(dst)
output=root/f'{a.bvid}.mp4'
inputs=[arg for f in files for arg in ['-i',str(f)]]
subprocess.run(['ffmpeg','-loglevel','error','-y',*inputs,'-c','copy',str(output)],check=True)
print('Saved',output)
