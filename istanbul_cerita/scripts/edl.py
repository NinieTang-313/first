"""Jalan cerita. Setiap shot: nama, fail, mula, tempoh, laju, audio, teks
audio: (jenis, fail, mula) jenis = suara / asal / None.  teks: [(offset, tempoh, baris...)]"""
CAM="2026-06-21-164747514"; SIM="VID_20260622_175410"; CAT="VID_20260628_193433"
V=lambda a,f=CAM:("suara",f,a)
SHOTS=[
 ("cam1",CAM,1.40,1.70,1,V(1.40),[(0,1.7,"I *noticed* something.")]),
 ("pasport","VID_20260621_105705",0.9,1.60,1,V(3.10),[(0,1.6,"whether it's *Malaysia*")]),
 ("kota","VID_20260619_085204",12.2,1.35,1,V(4.90),[(0,1.35,"or *Istanbul,*")]),
 ("cam2",CAM,6.24,2.40,1,V(6.24),[(0,2.4,"people are *the same.*")]),
 ("roti","VID_20260622_175232",6.4,1.00,1,V(8.70),[(0,2.35,"there are *kind* ones.")]),
 ("simit1",SIM,0.0,1.40,1,("asal",SIM,0.0),[]),
 ("simit2","VID_20260622_175232",8.2,1.90,1,("asal",SIM,3.75),[(0,1.9,"*thank you* so much!")]),
 ("simit3",SIM,12.7,4.45,1,V(11.60,SIM),[(0,2.6,"I swear, such a *kind man*."),(2.6,1.85,"he gave us one *for free.*")]),
 ("cam3",CAM,9.72,1.84,1,V(9.72),[(0,1.84,"there are *weird* ones.")]),
 ("topeng","2026-07-08-015338650",2.5,1.70,1,None,[(.3,1.4,"(me)")]),
 ("peti","2026-06-25-124753014",4.8,1.80,1,None,[(.3,1.5,"(also me)")]),
 ("kucing1",CAT,12.0,1.60,1,("asal",CAT,6.0),[(0,1.6,"omg, *so cute*")]),
 ("kucing2",CAT,13.65,3.25,1,("asal",CAT,13.65),[(0,1.2,"bye bye")]),
 ("tingkap","VID_20260618_181251",35.5,.63,1,V(13.16),[(0,1.9,"the location *changes,*")]),
 ("taksim","2026-07-05-143531121",27.3,.63,1,V(13.79),[]),
 ("metro","VID_20260621_182746",1.0,.64,1,V(14.42),[]),
 ("camar","VID_20260619_132739",10.0,1.70,.7,("alam","VID_20260619_132739",8.0),[]),
 ("laut","VID_20260619_145246",0.4,1.50,.8,("alam","VID_20260619_132739",9.7),[]),
 ("masjid","VID-20260706-WA0046",11.7,1.50,1,("alam","VID_20260619_132739",11.2),[]),
 ("senyum","2026-07-05-143531121",12.2,1.50,1,("alam","VID_20260619_132739",12.7),[]),
 ("cam4",CAM,15.04,3.90,1,V(15.04),[(0,2.0,"but *human behavior*"),(2.0,1.9,"doesn't *really change.*")]),
 ("akhir","2026-06-22-204046359",0.3,5.0,.92,None,[(1.5,3.5,"same people,","*different sky.*")]),
]
t=0;T=[]
for s in SHOTS:
    d=round(s[3]*30)/30; T.append((round(t,4),d)); t+=d
TOTAL=round(t,4)
