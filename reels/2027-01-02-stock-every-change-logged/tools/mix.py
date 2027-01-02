# 2026-W53: VO take 1 (ElevenLabs eleven_v4, Amit) placed by phrase on the 104 BPM beat grid; ElevenLabs music ducked; ElevenLabs whoosh/chime + local tick/pop; loudnorm -14 LUFS
import subprocess
A='assets/audio/'
VO=[(0.0,3.67,2.45,1),(4.08,7.35,7.05,1),(7.62,9.88,10.4,1),(10.23,14.31,12.85,1),(14.62,18.37,17.45,1),(18.72,20.28,21.45,1),(20.54,21.72,23.15,1),(22.15,24.36,24.95,1),(26.79,28.0,27.35,1)]
SFX=[('tick',t,0.28) for t in (0.05,0.5,8.085,9.245,10.405,12.75,13.33,13.91,17.9,21.935)]+\
    [('pop',t,0.3) for t in (0.55,10.75,18.45)]+\
    [('whoosh',t,0.5) for t in (2.2,6.83,12.6,17.22)]+[('whoosh',t,0.3) for t in (21.26,22.98,24.72)]+\
    [('chime',10.78,0.2),('chime',21.95,0.25),('chime',24.95,0.35)]
names=('tick','pop','whoosh','chime')
inp=['-i',A+'vo_take1.mp3','-i',A+'music.wav']+sum([['-i',A+f'sfx_{n}.wav'] for n in names],[])
idx={n:i+2 for i,n in enumerate(names)}
f=[]
for i,(a,b,at,tp) in enumerate(VO):
    a2=max(0,a-0.03); b2=b+0.08; d=int(at*1000); L=(b2-a2)/tp
    tem=f",atempo={tp}" if tp!=1 else ""
    f.append(f"[0:a]atrim={a2}:{b2},asetpts=PTS-STARTPTS{tem},afade=t=in:d=0.02,afade=t=out:st={L-0.06:.3f}:d=0.06,aresample=48000,aformat=channel_layouts=stereo,adelay={d}|{d}[v{i}]")
f.append(''.join(f'[v{i}]' for i in range(len(VO)))+f"amix=inputs={len(VO)}:normalize=0,apad=whole_dur=30,atrim=0:30,asplit=2[vo][vosc]")
cnt={}
for n,t,g in SFX: cnt[idx[n]]=cnt.get(idx[n],0)+1
for k,c in cnt.items(): f.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,asplit={c}"+''.join(f'[x{k}_{i}]' for i in range(c)))
use={k:0 for k in idx.values()}; outs=[]
for j,(n,t,g) in enumerate(SFX):
    k=idx[n]; i=use[k]; use[k]+=1; d=int(t*1000)
    f.append(f"[x{k}_{i}]volume={g},adelay={d}|{d}[s{j}]"); outs.append(f'[s{j}]')
f.append(''.join(outs)+f"amix=inputs={len(outs)}:normalize=0,apad=whole_dur=30,atrim=0:30[sfx]")
f.append("[1:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:30,volume=0.5[mus]")
f.append("[mus][vosc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[duck]")
f.append("[duck][vo][sfx]amix=inputs=3:normalize=0:weights=1 1.25 0.8,afade=t=out:st=29.65:d=0.35[pre]")
f.append("[pre]loudnorm=I=-14:TP=-1.5:LRA=11[out]")
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[out]','-ar','48000','-ac','2','-t','30',A+'mix.wav'],check=True)
r=subprocess.run(['ffmpeg','-i',A+'mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print('\n'.join(l for l in r.splitlines()[-14:] if any(k in l for k in ('I:','Peak','LRA:'))))
