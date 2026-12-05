from pathlib import Path
import numpy as np
fs=250
t=np.arange(0,12,1/fs)
r=np.array([0.7,1.5,2.4,3.15,4.15,4.95,5.85,6.6,7.6,8.4,9.3,10.05,11.05])
y=np.zeros_like(t)
for i,p in enumerate(r):
    for offset,width,amplitude in [(-.18,.035,.12),(-.035,.012,-.15),(0,.015,1+.08*np.sin(i)),(.04,.015,-.25),(.24,.06,.26)]:
        y+=amplitude*np.exp(-.5*((t-p-offset)/width)**2)
y+=.20*np.sin(2*np.pi*.2*t)+.07*np.sin(2*np.pi*50*t)+.05*np.sin(2*np.pi*110*t)+np.random.default_rng(22).normal(0,.025,t.size)
np.savetxt(Path(__file__).with_name("raw_signal.txt"),y,fmt="%.8f")
np.savetxt(Path(__file__).with_name("reference_r.txt"),np.rint(r*fs).astype(int),fmt="%d")
