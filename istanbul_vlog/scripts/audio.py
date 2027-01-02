"""audio.py <folder asal>: adun suara + bunyi asal + laut"""
import subprocess,sys,numpy as np
sys.path.insert(0,'scripts')
from edl import *
SR=48000;src=sys.argv[1]
def load(f,a,d,af):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f'{src}/{f}.mp4','-t',str(d),'-vn','-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    return np.frombuffer(b,np.float32).copy()
def lvl(x,db):
    w=SR//20; r=np.array([np.sqrt(np.mean(x[i:i+w]**2)) for i in range(0,max(1,len(x)-w),w)]); a=np.sqrt(np.mean(np.sort(r)[len(r)//2:]**2))
    return x*min(10**(db/20)/(a+1e-9),12)
def fade(x,n):
    n=min(n,len(x)//2); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); return x
N=int(TOTAL*SR); mix=np.zeros(N+SR)
VC='highpass=f=110,afftdn=nr=12:nf=-35,equalizer=f=3000:t=q:w=1:g=2'
# gabung suara bersambung supaya tak terputus antara shot
i=0
while i<len(SHOTS):
    au=SHOTS[i][5]; st=T[i][0]
    if not au: i+=1; continue
    j=i; d=T[i][1]
    while j+1<len(SHOTS) and SHOTS[j+1][5] and SHOTS[j+1][5][:2]==au[:2] and abs(SHOTS[j+1][5][2]-(au[2]+d))<.05: j+=1; d+=T[j][1]
    k=au[0]
    x=load(au[1],au[2],d+(.35 if k=='alam' else 0),VC if k=='suara' else 'highpass=f=180,afftdn=nr=8:nf=-30' if k=='asal' else 'highpass=f=250')
    x=fade(lvl(x,{'suara':-18,'asal':-20,'alam':-25}[k]),int(SR*(.35 if k=='alam' else .025)))
    p=int(st*SR); mix[p:p+len(x)]+=x; i=j+1
# laut perlahan sepanjang video, naik waktu akhir
sea=load('VID_20260619_120312',0,11,'highpass=f=250,lowpass=f=6000'); sea=lvl(sea,0)
L=SR; loop=sea[:10*SR].copy(); loop[:L]=loop[:L]*np.linspace(0,1,L)+sea[10*SR:11*SR][:L]*np.linspace(1,0,L) if len(sea)>=11*SR else loop[:L]
bed=np.tile(loop,int(TOTAL/10)+2)[:N]
e=T[-1][0]; tt=np.arange(N)/SR
g=10**(np.interp(tt,[0,e-.5,e+.8,TOTAL-1.2,TOTAL],[-44,-44,-29,-29,-70])/20)
mix=mix[:N]+bed*g
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','acompressor=threshold=-16dB:ratio=3:attack=5:release=120,volume=11dB,alimiter=limit=0.78:level=false','-ac','2','-c:a','aac','-b:a','256k','assets/audio.m4a'],input=mix.astype(np.float32).tobytes(),check=True)
