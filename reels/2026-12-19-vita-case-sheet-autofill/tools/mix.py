# 2026-W51: VO take 1 (ElevenLabs eleven_v4, Amit) split by phrase onto the beat grid; ElevenLabs music ducked; ElevenLabs whoosh/chime + local tick
import subprocess
A='assets/audio/'
# (src_start, src_end, reel_at, tempo)
VO=[(0.00,3.68,2.5,1),(3.92,6.72,6.95,1),(7.04,10.08,10.05,1),(10.20,12.24,13.35,1),(12.36,13.60,15.55,1),(13.76,16.72,17.0,1),(16.88,18.16,21.6,1),(18.56,24.96,23.75,1.08)]
SFX=[('tick',t,0.3) for t in (0.0,0.16,0.32,0.48,1.42,8.8,13.85,16.25,16.4,16.55,18.95,19.25,19.55,20.1)]+\
    [('whoosh',t,0.55) for t in (2.2,6.83,10.3,14.33,18.37)]+[('whoosh',t,0.3) for t in (21.25,23.56)]+\
    [('chime',1.62,0.22),('chime',16.35,0.3),('chime',23.9,0.4)]
inp=['-i',A+'vo_take1.mp3','-i',A+'music.wav']+sum([['-i',A+f'sfx_{n}.wav'] for n in ('tick','whoosh','chime')],[])
idx={'tick':2,'whoosh':3,'chime':4}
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
f.append("[1:a]atrim=0:30,volume=0.5[mus]")
f.append("[mus][vosc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[duck]")
f.append("[duck][vo][sfx]amix=inputs=3:normalize=0:weights=1 1.25 0.8,afade=t=out:st=29.5:d=0.5[pre]")
f.append("[pre]loudnorm=I=-14:TP=-2.8:LRA=11[out]")
subprocess.run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',';'.join(f),'-map','[out]','-ar','48000','-ac','2','-t','30',A+'mix.wav'],check=True)
r=subprocess.run(['ffmpeg','-i',A+'mix.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
print('\n'.join(l for l in r.splitlines()[-14:] if any(k in l for k in ('I:','Peak','LRA:'))))
