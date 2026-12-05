# VO take 1 (ElevenLabs eleven_v4, Amit) split into phrases on the cut grid; ElevenLabs music (ducked) + ElevenLabs SFX (tick, whoosh, chime) + local pop
import subprocess
A='assets/audio/'
VO=[(0.0,1.55,0.05),(1.91,2.51,1.62),(2.91,7.05,2.75),(7.28,10.57,7.2),(10.80,13.54,11.6),(13.91,17.38,15.5),(17.68,19.21,19.3),(19.59,20.66,22.2),(20.86,24.39,25.35)]
SFX=[('tick',t,0.35) for t in (0.03,0.30,0.57,0.84,1.11,9.55,13.85,19.83,20.17,20.5)]+[('whoosh',t,0.5) for t in (2.1,6.85,11.35,15.3,18.85)]+[('whoosh',21.45,0.3)]+\
    [('pop',t,0.4) for t in (9.75,15.74,16.54,17.24)]+[('chime',17.5,0.3),('chime',25.0,0.45)]
inp=['-i',A+'vo_take1.mp3','-i',A+'music.wav']+sum([['-i',A+f'sfx_{n}.wav'] for n in ('tick','whoosh','chime','pop')],[])
idx={'tick':2,'whoosh':3,'chime':4,'pop':5}
f=[]
for i,(a,b,at) in enumerate(VO):
    a2=max(0,a-0.03); b2=b+0.06; d=int(at*1000)
    f.append(f"[0:a]atrim={a2}:{b2},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={b2-a2-0.05:.3f}:d=0.05,aresample=48000,aformat=channel_layouts=stereo,adelay={d}|{d}[v{i}]")
f.append(''.join(f'[v{i}]' for i in range(len(VO)))+f"amix=inputs={len(VO)}:normalize=0,apad=whole_dur=30,atrim=0:30,asplit=2[vo][vosc]")
cnt={}
for n,t,g in SFX: cnt[idx[n]]=cnt.get(idx[n],0)+1
for k,c in cnt.items(): f.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,asplit={c}"+''.join(f'[x{k}_{i}]' for i in range(c)))
use={k:0 for k in idx.values()}; outs=[]
for j,(n,t,g) in enumerate(SFX):
    k=idx[n]; i=use[k]; use[k]+=1; d=int(t*1000)
    f.append(f"[x{k}_{i}]volume={g},adelay={d}|{d}[s{j}]"); outs.append(f'[s{j}]')
f.append(''.join(outs)+f"amix=inputs={len(outs)}:normalize=0,apad=whole_dur=30,atrim=0:30[sfx]")
f.append("[1:a]adelay=30|30,atrim=0:30,volume=0.5[mus]")
f.append("[mus][vosc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[duck]")
f.append("[duck][vo][sfx]amix=inputs=3:normalize=0:weights=1 1.25 0.8,afade=t=out:st=29.4:d=0.6[pre]")
f.append("[pre]loudnorm=I=-14:TP=-1.5:LRA=11[out]")
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[out]','-ar','48000','-ac','2','-t','30',A+'mix.wav'],check=True)
r=subprocess.run(['ffmpeg','-i',A+'mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print('\n'.join(l for l in r.splitlines()[-14:] if any(k in l for k in ('I:','Peak','LRA:'))))
