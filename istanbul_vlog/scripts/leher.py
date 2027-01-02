"""leher.py <klip masuk> <klip keluar> <face_landmarker.task> <had cerah kain> [pisah: tudung sewarna kulit]
Tutup leher yang nampak bawah rahang dengan warna kain sekeliling. Dalam garis muka tak disentuh."""
import sys,subprocess,cv2,numpy as np,mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
src,dst,model=sys.argv[1:4]; TH=float(sys.argv[4]); PISAH=len(sys.argv)>5
v=cv2.VideoCapture(src);F=[];P=[]
det=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=model),running_mode=vision.RunningMode.VIDEO,num_faces=3))
while 1:
    ok,f=v.read()
    if not ok: break
    r=det.detect_for_video(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(f[:,:,::-1])),int(len(F)*1000/30))
    q=[np.array([[p.x*1080,p.y*1920] for p in l]) for l in r.face_landmarks]
    b=max(q,key=lambda a:np.ptp(a[:,0])) if q else None
    P.append(b if b is not None and np.ptp(b[:,0])>250 else None); F.append(f)
ix=[i for i,p in enumerate(P) if p is not None]; print(len(F),'frame, tak dikesan',len(F)-len(ix))
A=np.stack([P[min(ix,key=lambda j:abs(j-i))] for i in range(len(F))])
E_=np.pad(A,((1,1),(0,0),(0,0)),'edge'); A=.25*E_[:-2]+.5*E_[1:-1]+.25*E_[2:]
OV=[10,338,297,332,284,251,389,356,454,323,361,288,397,365,379,378,400,377,152,148,176,149,150,136,172,58,132,93,234,127,162,21,54,103,67,109]
out=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=out_range=tv:flags=accurate_rnd+full_chroma_int+full_chroma_inp,setparams=range=tv:color_primaries=bt470bg:color_trc=smpte170m','-color_range','tv','-color_primaries','bt470bg','-color_trc','smpte170m','-c:v','libx264','-crf','14','-preset','fast','-g','15','-pix_fmt','yuv420p','-movflags','+faststart',dst],stdin=subprocess.PIPE)
ss=lambda x,a,b: (lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
for f,p in zip(F,A):
    w=np.linalg.norm(p[454]-p[234]); D=.15*max(w,520); ch=p[152]; jl=p[58]
    x0=int(max(0,jl[0]-2*D)); x1=int(min(1080,ch[0]+2.2*D)); y0=int(max(0,jl[1]-D)); y1=int(min(1920,ch[1]+2.2*D))
    R=f[y0:y1,x0:x1].astype(np.float32)
    m=np.full(R.shape[:2],255,np.uint8); cv2.fillPoly(m,[(p[OV]-[x0,y0]).round().astype(np.int32)],0)
    d=cv2.distanceTransform(m,cv2.DIST_L2,5)
    yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32)
    # dari sudut rahang kiri sampai bawah dagu sahaja
    z=ss(yy,jl[1]-.1*D,jl[1]+.35*D)*(1-ss(xx,ch[0]+.1*D,ch[0]+.9*D))
    L=cv2.cvtColor(R.astype(np.uint8),cv2.COLOR_BGR2LAB).astype(np.float32)
    # kulit = terang, kekuningan, dan bersambung dengan garis rahang
    kulit=((L[...,0]>TH)&(L[...,2]>132)&(d>0)&(d<D*1.1)&(z>.25)).astype(np.uint8)
    if PISAH: # setiap lajur: dari garis rahang ke bawah, kulit hanya jika ia berakhir pada kain gelap
        h,wd=m.shape; G=cv2.GaussianBlur(L[...,0],(0,0),1.5)>=TH; run=np.zeros(wd); top=np.full(wd,-1)
        for x in range(wd):
            q=np.flatnonzero(m[:,x]==0)
            if not len(q): continue
            t=q[-1]+1; top[x]=t; e=min(h,int(t+1.0*D)); dk=np.flatnonzero(~G[t:e,x])
            if len(dk) and (~G[t+dk[0]:t+dk[0]+14,x]).mean()>.9: run[x]=dk[0]
        kz=31; pad=np.pad(run,kz//2,'edge'); run=np.maximum(np.median(np.lib.stride_tricks.sliding_window_view(pad,kz),1),0)
        ys=np.arange(h)[:,None]; kulit=((top>=0)&(ys>=top)&(ys<top+run+2)&(run>1)&(d>0)&(z>.02)).astype(np.uint8)
    n,lab=cv2.connectedComponents(kulit,connectivity=4)
    ok=np.unique(lab[(d>0)&(d<7)&(kulit>0)]); sk=np.isin(lab,ok[ok>0]).astype(np.uint8)
    sk=cv2.dilate(sk,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11)))
    kain=((sk==0)&(d>2)&(L[...,0]<TH)).astype(np.float32); k=(0,0); num=den=0
    for sg,wt in((9,1),(26,.03),(70,.0005)):
        num=num+wt*cv2.GaussianBlur(R*kain[...,None],k,sg); den=den+wt*cv2.GaussianBlur(kain,k,sg)
    fill=num/(den[...,None]+1e-9)
    al=cv2.GaussianBlur(sk.astype(np.float32),k,3)*ss(d,3,10)*ss(z,0,.6)
    R=R*(1-al[...,None])+fill*al[...,None]
    g=f.copy(); g[y0:y1,x0:x1]=np.clip(R,0,255).astype(np.uint8); out.stdin.write(g.tobytes())
out.stdin.close(); out.wait()
