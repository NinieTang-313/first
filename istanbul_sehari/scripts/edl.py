"""Sehari di Istanbul. nama, fail, mula, laju, tempoh, jam, teks, warna latar, bunyi latar"""
SHOTS=[
 ("pagi","VID_20260619_085204",6.3,1,2.4,"8:52 am","a day in Istanbul","#f3ead9","laut"),
 ("jeti","VID_20260619_115422",39.9,1,2.0,"11:54 am","waiting for the ferry","#f1ecdf","laut"),
 ("feri","VID_20260619_120312",2.0,1,2.0,"12:03 pm","best seat on board","#e9eeea","laut"),
 ("biru","VID_20260619_121225",1.0,1,2.0,"12:12 pm","hello, Blue Mosque","#e6ecec","laut"),
 ("camar","VID_20260619_132739",12.3,.7,1.8,"1:27 pm","lunch for the seagulls","#e6ecec","camar"),
 ("pantul","VID_20260620_135448",0.0,.8,1.7,"1:54 pm","found my reflection","#efe8da","jalan"),
 ("hati","VID_20260627_142014",0.1,1,2.0,"2:20 pm","a little paper heart","#f3e2da","jalan"),
 ("matahari","2026-07-05-143531121",22.88,1,1.9,"2:35 pm","sun on my face","#f4e5cf","jalan"),
 ("kumpir","VID_20260620_154820",0.8,1,1.9,"3:48 pm","kumpir, fully loaded","#f4dfc0","jalan"),
 ("bukit","VID_20260627_155309",1.2,1,1.7,"3:53 pm","uphill, again","#f4dab2","jalan"),
 ("tram","VID_20260622_170935",18.9,1,1.8,"5:09 pm","following the tram tracks","#f2d0a0","jalan"),
 ("tren","VID_20260621_182957",0.7,1,1.8,"6:29 pm","golden hour by train","#efc48e","tren"),
 ("kucing","VID_20260621_190502",8.0,1,2.0,"7:05 pm","made a friend","#ebb684","petang"),
 ("cermin","VID_20260628_191057",10.6,1,2.0,"7:10 pm","outfit check","#e6aa80","petang"),
 ("cahaya","VID_20260618_194745",4.7,1,1.9,"7:47 pm","last light","#dd9c7c","petang"),
 ("teksi","VID_20260629_201656",1.0,1,2.2,"8:16 pm","one more street","#c48f88","petang"),
 ("kek","2026-06-21-203850080",27.2,1,2.2,"8:38 pm","dessert, obviously","#4a4f6c","kafe"),
 ("malam","2026-06-22-204046359",0.3,.9,4.6,"8:40 pm","goodnight, Istanbul","#2b3350","malam"),
]
BUNYI={"laut":("VID_20260619_120312",0.3),"camar":("VID_20260619_132739",8),"jalan":("VID_20260622_170935",11.5),"tren":("VID_20260621_182957",.3),"petang":("VID_20260629_201656",0),"kafe":("VID_20260621_202124",.5),"malam":("VID_20260619_120312",3)}
t=0;T=[]
for s in SHOTS:
    d=round(s[4]*30)/30; T.append((round(t,4),d)); t+=d
TOTAL=round(t,4)
