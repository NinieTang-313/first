"""Istanbul mini vlog. Shot: nama, fail, mula, tempoh, laju, (audio, fail, mula), teks [(offset, tempoh, baris...)]"""
AIR="2026-07-08-015508383"; HIL="2026-06-19-185643548"; TAK="2026-07-05-143531121"; KEK="2026-06-21-203850080"
def S(n,f,a,d,tx=(),k="alam",sp=1): return (n,f,a,d,sp,(k,f,a),list(tx))
SHOTS=[
 S("sampai",AIR,.5,6.15,[(0,2.45,"so we just touched down","in Istanbul"),(2.45,2.5,"and now we're going","to get our luggage"),(4.95,1.2,"luggage first, okay")],"suara"),
 S("laut","VID_20260619_120312",2,1.6),
 S("biru","VID_20260619_121225",1,1.5),
 S("camar","VID_20260619_132739",10,1.8,sp=.8),
 S("galata",HIL,13.4,1.6,[(0,1.6,"off to Galata Tower")],"suara"),
 S("jalan",HIL,15.6,2.35,[(0,2.35,"this is what walking","in Turkey is like, guys")],"suara"),
 S("bukit",HIL,20.3,1.25,[(0,1.25,"so many hills")],"suara"),
 S("bukit2",HIL,39.6,3.8,[(0,1.9,"because I will be","walking a lot"),(1.9,1.9,"Turkey has so many hills")],"suara"),
 ("kasut","VID_20260620_143424",1.0,2.85,1,("suara","VID_20260620_143424",9.3),[(0,2.85,"but so far, these shoes","are insanely comfy")]),
 S("kumpir1","VID_20260620_154546",16,1.5),
 S("kumpir2","VID_20260620_154546",60.1,1.5),
 S("kumpir3","VID_20260620_154820",.6,1.9,[(0,1.9,"kumpir!")]),
 S("taksim",TAK,.45,4.5,[(0,2.1,"we are currently in Taksim"),(2.1,2.4,"and it's a windy day")],"suara"),
 S("angin",TAK,10.8,1.7,[(0,1.7,"it keeps puffing up, right?")],"suara"),
 S("taksim2",TAK,26.2,1.5),
 S("tram","VID_20260622_170935",18.9,1.6),
 S("tren","VID_20260621_182957",.7,1.5),
 S("kucing","VID_20260621_190502",8,2.0,[(0,2,"made a friend")]),
 S("dessert","VID_20260621_202124",.5,1.7),
 S("kek1",KEK,0,5.72,[(0,2.1,"then we wanted cheesecake"),(2.1,1.9,"near Galata Tower"),(4.0,1.72,"I forgot the shop's name")],"suara"),
 S("kek2",KEK,10.7,2.1),
 S("teksi","VID_20260629_201656",.9,1.9),
 S("akhir","2026-06-22-204046359",.3,4.1,[(1.0,3.1,"see you in the next one")]),
]
t=0;T=[]
for s in SHOTS:
    d=round(s[3]*30)/30; T.append((round(t,4),d)); t+=d
TOTAL=round(t,4)
