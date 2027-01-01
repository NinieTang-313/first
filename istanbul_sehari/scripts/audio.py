import subprocess,sys,numpy as np
sys.path.insert(0,'scripts')
from edl import *
SR=48000;src=sys.argv[1];X=.4
N=int(TOTAL*SR);mix=np.zeros(N+2*SR);i=0
while i<len(SHOTS):
    k=SHOTS[i][8];st=T[i][0];d=0
    while i<len(SHOTS) and SHOTS[i][8]==k: d+=T[i][1];i+=1
    f,a=BUNYI[k];n=int((d+X)*SR)
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-i',f'{src}/{f}.mp4','-t',str(d+X),'-vn','-af','highpass=f=180,lowpass=f=9000','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(b,np.float32).reshape(-1,2).mean(1).copy()
    if len(x)<n: # gelung lembut kalau sumber pendek
        h=int(.5*SR);r=np.linspace(0,1,h);y=x.copy()
        while len(y)<n: y=np.concatenate([y[:-h],y[-h:]*(1-r)+x[:h]*r,x[h:]])
        x=y
    x=x[:n]; x*=10**(-24/20)/(np.sqrt(np.mean(x**2))+1e-9)
    m=int(X*SR);x[:m]*=np.sqrt(np.linspace(0,1,m));x[-m:]*=np.sqrt(np.linspace(1,0,m))
    p=int(st*SR);mix[p:p+n]+=x
mix=mix[:N];m=int(1.4*SR);mix[-m:]*=np.linspace(1,0,m)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','volume=5dB,alimiter=limit=0.8:level=false','-ac','2','-c:a','aac','-b:a','256k','assets/audio.m4a'],input=mix.astype(np.float32).tobytes(),check=True)
