import wave, numpy as np, sys, json
for f in sys.argv[1:]:
    w=wave.open(f); a=np.frombuffer(w.readframes(w.getnframes()),dtype=np.int16).astype(np.float32)/32768
    hop=8000
    r=[20*np.log10(np.sqrt(np.mean(a[i:i+hop]**2))+1e-9) for i in range(0,len(a)-hop,hop)]
    r=np.array(r)
    print(f, "p10 %.1f p50 %.1f p90 %.1f max %.1f"%(np.percentile(r,10),np.percentile(r,50),np.percentile(r,90),r.max()))
    # print loud stretches > p50+8
    th=np.percentile(r,50)+8
    s=None
    for i,v in enumerate(list(r)+[-99]):
        if v>th and s is None: s=i
        if v<=th and s is not None:
            if i-s>=2: print("   loud %.1f-%.1f peak %.1f"%(s*0.5,i*0.5,r[s:i].max()))
            s=None
