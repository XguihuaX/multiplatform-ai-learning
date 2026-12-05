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
for typ in ['video','audio']:
 streams=d['data']['dash'][typ]
 s=min(streams,key=lambda s:s.get('bandwidth',0)); urls=[s.get('baseUrl') or s['base_url']]+(s.get('backupUrl') or s.get('backup_url') or [])
 dst=root/f'{a.bvid}-{typ}.m4s';ok=False
 for i,url in enumerate(urls):
  cfg=root/f'{a.bvid}-{typ}.curl';cfg.write_text('url = '+json.dumps(url)+'\n');cfg.chmod(0o600)
  r=subprocess.run(['curl','--http1.1','--range','0-','--fail','-L','--connect-timeout','10','--max-time','120','-A',h['User-Agent'],'-e',h['Referer'],'-K',str(cfg),'-o',str(dst)],capture_output=True)
  print(typ,'candidate',i,'result',r.returncode,flush=True)
  if r.returncode==0:ok=True;break
 if not ok:raise SystemExit('All supplied '+typ+' endpoints failed')
 files.append(dst)
output=root/f'{a.bvid}.mp4'
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',str(files[0]),'-i',str(files[1]),'-c','copy',str(output)],check=True)
print('Saved',output)
