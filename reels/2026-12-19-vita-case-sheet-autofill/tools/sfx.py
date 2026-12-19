import numpy as np, soundfile as sf
SR=48000
def tick():
    n=int(SR*0.06); t=np.arange(n)/SR
    return (0.6*np.sin(2*np.pi*2400*t)+0.4*np.sin(2*np.pi*3600*t))*np.exp(-t*90)
s=tick(); sf.write('assets/audio/sfx_tick.wav',np.stack([s,s],1).astype(np.float32)/np.max(np.abs(s))*0.7,SR); print('ok')
