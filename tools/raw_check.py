"""Compare a new raw VO recording against the Nov 26 reference (REC00084) before running RX + Logic.
Usage: python3 tools/raw_check.py NEW.wav [REF.wav]   (run on the Mac shell in ~/mygamerfeed/Audio/Pre)
FAIL if the tone drifted: bass, boxiness or air more than 2.5 dB off, or speech level more than 3 dB off.
Nov 30 lesson: REC00085 was 4 dB hotter, +3.5 dB boxy mids, -5 dB air vs REC00084 and sounded 'cheap mic, too loud'.
"""
import sys, subprocess, numpy as np
def prof(p, start=60, dur=120):
    x = np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(start),'-t',str(dur),'-i',p,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout, np.float32)
    fr = x[:len(x)//4800*4800].reshape(-1,4800); db = 20*np.log10(np.sqrt((fr**2).mean(1))+1e-9)
    sp = fr[db > np.percentile(db,75)]
    S = np.abs(np.fft.rfft(sp*np.hanning(4800),axis=1)).mean(0); f = np.fft.rfftfreq(4800,1/48000)
    b = lambda a,c: 20*np.log10(S[(f>=a)&(f<c)].mean()+1e-12)
    m = b(200,800)
    return dict(level=np.percentile(db,90), bass=b(100,200)-m, presence=b(2000,5000)-m, air=b(8000,12000)-m, clip=int((np.abs(x)>=0.99).sum()))
new = sys.argv[1]; ref = sys.argv[2] if len(sys.argv) > 2 else 'REC00084.wav'
n, r = prof(new), prof(ref); bad = []
for k, lim in [('level',3),('bass',2.5),('presence',2.5),('air',2.5)]:
    d = n[k]-r[k]; print(f'{k:9s} new {n[k]:6.1f}  ref {r[k]:6.1f}  diff {d:+.1f}')
    if abs(d) > lim: bad.append(k)
if n['clip']: bad.append('clipping')
print('FAIL: ' + ', '.join(bad) + ' drifted. Ask Tyler to re-record before processing.' if bad else 'PASS')
