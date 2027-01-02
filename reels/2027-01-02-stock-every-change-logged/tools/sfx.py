# local tick + message pop (soft, synthesised)
import numpy as np, wave
SR=48000
def env(n,k): t=np.arange(n)/SR; return t,np.exp(-t*k)
n=int(SR*0.06); t,e=env(n,90); tick=(0.6*np.sin(2*np.pi*2400*t)+0.4*np.sin(2*np.pi*3600*t))*e
n=int(SR*0.12); t,e=env(n,40); f=900+1400*np.minimum(t/0.03,1); pop=np.sin(2*np.pi*np.cumsum(f)/SR)*e
for name,s in (('tick',tick),('pop',pop)):
    s=s/np.max(np.abs(s))*0.7; d=(np.stack([s,s],1)*32767).astype("<i2"); w=wave.open(f"assets/audio/sfx_{name}.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
print('ok')
