# 2026-W50: VO take 1 (ElevenLabs eleven_v4, Amit) split at its silences onto the cut grid; ElevenLabs music (ducked) + ElevenLabs SFX (tick, whoosh, chime) + local pop
import subprocess
A='assets/audio/'
VO=[(0.10,1.60,0.05),(1.95,2.67,1.75),(3.07,4.27,2.9),(4.60,6.37,4.3),(6.58,7.98,6.25),(8.20,10.97,8.1),(11.21,12.22,10.95),(12.37,13.71,12.15),(13.91,16.55,13.65),(16.78,20.43,16.8),(20.82,21.55,20.8),(21.68,22.76,21.75),(22.84,24.08,23.3),(24.30,27.65,26.05)]
SFX=[('tick',t,0.35) for t in (0.04,0.33,12.34,12.74,17.69,18.09,18.59,18.99,21.0)]+[('whoosh',t,0.5) for t in (2.55,7.8,11.85,16.5,20.55)]+[('whoosh',t,0.3) for t in (22.9,25.8)]+\
    [('pop',t,0.4) for t in (10.98,19.89)]+[('chime',21.45,0.3),('chime',26.0,0.4)]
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
f.append("[1:a]atrim=0:30,volume=0.5[mus]")
f.append("[mus][vosc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[duck]")
f.append("[duck][vo][sfx]amix=inputs=3:normalize=0:weights=1 1.25 0.8,afade=t=out:st=29.4:d=0.6[pre]")
f.append("[pre]loudnorm=I=-14:TP=-2.2:LRA=11[out]")
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[out]','-ar','48000','-ac','2','-t','30',A+'mix.wav'],check=True)
r=subprocess.run(['ffmpeg','-i',A+'mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print('\n'.join(l for l in r.splitlines()[-14:] if any(k in l for k in ('I:','Peak','LRA:'))))
