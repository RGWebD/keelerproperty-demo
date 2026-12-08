#!/usr/bin/env python3
"""Curate + export real photos of The Keeler Property to webp (2 sizes) + panos."""
import os, json, numpy as np
from PIL import Image, ImageOps
R="/workspace/keeler-web19/photos"; OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),"site_img")
os.makedirs(OUT,exist_ok=True)
H=lambda n:f"{R}/hctg/20230425KeelerPropertyThe{n}.jpg"
FBL=[l.split(':',1)[1].strip() for l in open('/workspace/keeler-web19/sheets/fb_index.txt')]
F=lambda k:'/workspace/keeler-web19/'+FBL[k]
# name: (path, source, alt)
P={
"bridge-aisle":(H("25"),"HCTG","Inside the covered bridge: wooden benches line a green-garland aisle beneath iron chandeliers"),
"bridge-ceremony":(H("04"),"HCTG","Guests seated inside the covered bridge for a ceremony, framed by its weathered timber entrance"),
"bridge-vows":(H("20"),"HCTG","A ceremony under the covered bridge seen from the back row of guests"),
"vows-portrait":(H("31"),"HCTG","A couple exchanging vows on the covered bridge"),
"lake-couple":(H("09"),"HCTG","Newlyweds on the lawn beside the lake with the covered bridge behind them at golden hour"),
"lake-golden":(H("07"),"HCTG","A couple walking along the lake shore in golden evening light"),
"barn-first-dance":(H("02"),"HCTG","First dance under string lights in the red barn with hay-bale seating"),
"barn-dance-wide":(H("05"),"HCTG","A couple dancing in the open barn under string lights and a crystal chandelier"),
"barn-kiss":(H("08"),"HCTG","A kiss under warm string lights at the reception"),
"reception-table":(H("14"),"HCTG","A reception table set with ivory linen, gold chargers and greenery"),
"getting-ready":(H("15"),"HCTG","A bride and her bridesmaids in matching robes in the bridal suite"),
"red-barn-door":(H("17"),"HCTG","A couple beside the red barn and its white X-braced doors"),
"bridal-party":(H("18"),"HCTG","A bridal party in rust and navy on the lawn by the lake"),
"sparklers":(H("23"),"HCTG","A sparkler send-off for the newlyweds at night"),
"pines-couple":(H("28"),"HCTG","A couple embracing among the tall pines"),
"bridge-front":(f"{R}/hctg/WD20211014TheKeelerProperty02.jpg","HCTG","The covered bridge set for a ceremony with the red barn in the distance"),
"processional":(f"{R}/hctg/WD20211014TheKeelerProperty03.jpg","HCTG","A bride and her father walking down the covered-bridge aisle"),
"pines-bride":(f"{R}/hctg/WD20211014TheKeelerProperty11.jpg","HCTG","A couple walking a path through the pines"),
"lake-redbarn":(f"{R}/g/g05_big.jpg","Google","The red barn across the lake beneath a wide sky"),
"barn-draped":(f"{R}/g/g08_big.jpg","Google","The barn dressed with ivory ceiling drapes, chandeliers and round tables"),
"window-bride":(f"{R}/g/g06_big.jpg","Google","A bride sitting in a rustic wooden window frame holding red roses"),
"fence-couple":(f"{R}/g/g01_big.jpg","Google","Newlyweds leaning on the white ranch fence"),
"fence-bride":(f"{R}/g/g13_big.jpg","Google","A bride with a long train by the white fence under the oaks"),
"lawn-bridge":(f"{R}/ww/img-8078_51_446888.jpg","WeddingWire","A couple on the lawn with the covered bridge and white fence behind them"),
"bridge-drapes-ww":(f"{R}/ww/1486178103947-img0193.jpg","WeddingWire","A couple inside the lantern-lit covered bridge"),
"pines-bw":(f"{R}/ww/1486178121369-img0237.jpg","WeddingWire","Black-and-white portrait of a couple beneath the pines"),
"sweetheart":(F(9),"Facebook","A sweetheart table with Mr & Mrs letters and a purple floral arrangement"),
"lake-blue":(F(22),"Facebook","Blue sky and pines reflected in the lake"),
"bridge-lawn":(F(26),"Facebook","The covered bridge seen across the green lawn"),
"dress-door":(F(29),"Facebook","A wedding gown hanging on the red barn's white X-braced door"),
"bridge-lake2":(F(31),"Facebook","The covered bridge and its reflection framed by trees"),
"bridge-pines":(F(32),"Facebook","The covered bridge among the pines"),
"misty-pines":(F(33),"Facebook","Morning fog in the pines"),
"barn-lights":(F(36),"Facebook","String lights over round tables and wooden chairs in the barn"),
"bridge-benches":(F(40),"Facebook","Wooden benches inside the covered bridge looking out to the lawn"),
"bridge-blue":(F(41),"Facebook","The covered bridge interior washed in soft blue uplighting"),
"barn-doors-drapes":(F(43),"Facebook","Barn doors framed with sheer drapes, opening onto the lawn"),
"bridge-facade":(F(44),"Facebook","The covered bridge's timber gable entrance"),
"barn-tables-blue":(F(45),"Facebook","Reception tables in the barn under string lights"),
"vanity":(F(49),"Facebook","The bridal suite vanity wall with a lit mirror"),
"dock":(F(52),"Facebook","A white-railed dock reaching into the lake at sunset"),
"barn-empty":(F(54),"Facebook","The open barn hall with a crystal chandelier and string lights"),
"bridge-pavers":(F(56),"Facebook","Paver walkway through the open covered bridge"),
"bridge-evening":(F(57),"Facebook","The covered bridge in evening light"),
"drive":(F(64),"Facebook","The tree-lined drive leading to the red barn"),
"redbarn-lake":(F(68),"Facebook","The red barn across the lake on a clear day"),
}
SH="/workspace/keeler-web19/photos/showcase"
P.update({
"bridge-sky":(f"{SH}/fb-pick11-bridge-sky.jpg","Facebook","The covered bridge mirrored in the still lake under a bright blue sky"),
"bridge-dusk":(f"{SH}/g14-dusk.jpg","Google","The covered bridge glowing at dusk with the red barn across the lake"),
"table-sage":(f"{SH}/g03-sage.jpg","Google","A round reception table with a hydrangea centerpiece, moss runner and sage napkins"),
"bridge-benches-hd":(f"{SH}/g20-benches.jpg","Google","Rows of wooden benches inside the covered bridge beneath a chandelier"),
"table-lavender":(f"{SH}/g21-lavender.jpg","Google","Lavender napkins and florals on a white-linen reception table in the barn"),
"aisle-jars":(f"{SH}/g24-jars.jpg","Google","Mason jars of baby's breath on wooden chairs lining a ceremony aisle"),
"chandelier":(f"{SH}/g27-chandelier.jpg","Google","An iron candle chandelier hanging in the barn rafters"),
"barn-hall":(f"{SH}/g34-hall.jpg","Google","The barn set with round tables under long rows of string lights"),
"pavilion":(f"{SH}/g31-pavilion.jpg","Google","The open-air pavilion with round tables and the field beyond"),
"rw-navy-walk":(f"{SH}/fb13.jpg","Facebook","A bride and her groom in dress whites walking hand in hand by the red barn"),
"rw-bw-dance":(f"{SH}/fb14.jpg","Facebook","A black-and-white slow dance under string lights"),
"rw-puppy":(f"{SH}/fb15.jpg","Facebook","A groom in dress whites kisses his bride, who holds their dog in a flag bow tie"),
"rw-sparkler-walk":(f"{SH}/fb01.jpg","Facebook","A bride and groom walking through cheering guests with raised hands"),
"rw-party-barn":(f"{SH}/fb04.jpg","Facebook","A wedding party lined up in the open barn doorway"),
"rw-party-wide":(f"{SH}/fb05.jpg","Facebook","The whole wedding party posed in the barn doorway"),
"rw-family-steps":(f"{SH}/fb06.jpg","Facebook","A bride, groom and flower girls with family on the chapel steps"),
"rw-ceremony-wide":(f"{SH}/fb07.jpg","Facebook","A ceremony beneath the bridge with guests seated and pines beyond"),
"rw-altar":(f"{SH}/fb08.jpg","Facebook","A couple at the altar with their officiant under a candle chandelier"),
"rw-aisle-dad":(f"{SH}/fb09.jpg","Facebook","A bride on her father's arm walking the aisle as guests watch"),
"rw-bridesmaids":(f"{SH}/fb17.jpg","Facebook","A bride with her bridesmaids in red and two flower girls"),
"rw-bride-mom":(f"{SH}/fb18.jpg","Facebook","A bride laughing with her mother in soft window light"),
"rw-suite":(f"{SH}/fb20.jpg","Facebook","Bridesmaids and the bride getting ready at the lit vanity in the bridal suite"),
})
def trim_bars(im):
    a=np.asarray(im.convert('L')).astype(float); h=a.shape[0]
    rows=a.mean(1); sd=a.std(1)
    top=0
    while top<h*0.4 and rows[top]<14 and sd[top]<10: top+=1
    bot=h
    while bot>h*0.6 and rows[bot-1]<14 and sd[bot-1]<10: bot-=1
    return im.crop((0,top,im.width,bot)) if (top>4 or h-bot>4) else im
def trim_white_bottom(im):
    a=np.asarray(im.convert('L')).astype(float); h=a.shape[0]; bot=h
    while bot>h*0.7 and a[bot-1].mean()>235: bot-=1
    return im.crop((0,0,im.width,bot-2)) if h-bot>6 else im
dims={}
for n,(p,src,alt) in P.items():
    im=ImageOps.exif_transpose(Image.open(p)).convert("RGB")
    if n=="aisle-jars": im=im.crop((58,94,1222,864))
    im=trim_bars(im)
    if src=="WeddingWire": im=trim_white_bottom(im)
    W,Hh=im.size
    big=min(W,2400)
    a=im.resize((big,round(Hh*big/W)),Image.LANCZOS) if W>big else im
    a.save(f"{OUT}/{n}.webp","WEBP",quality=74,method=6)
    sm=None
    if a.width>900:
        s=a.resize((800,round(a.height*800/a.width)),Image.LANCZOS); s.save(f"{OUT}/{n}-sm.webp","WEBP",quality=74,method=6); sm=[800,s.height]
    dims[n]={"w":a.width,"h":a.height,"sm":sm,"src":src,"alt":alt,"orig":[W,Hh]}
# panos: crop middle band for cylindrical drag strip
for n,p in [("pano-bridge",f"{R}/g/g25_big.jpg"),("pano-barn",f"{R}/g/g20_big.jpg"),("pano-suite",f"{R}/g/g15_big.jpg")]:
    im=Image.open(p).convert("RGB"); W,Hh=im.size
    c=im.crop((0,int(Hh*0.24),W,int(Hh*0.76))).resize((4000,round(4000*(Hh*0.52)/W)),Image.LANCZOS)
    c.save(f"{OUT}/{n}.webp","WEBP",quality=72,method=6); dims[n]={"w":c.width,"h":c.height,"sm":None,"src":"Google 360","alt":"","orig":[W,Hh]}
og=Image.open(H("25")).convert("RGB"); w,h=og.size; th=round(w/1.91); og=og.crop((0,(h-th)//2,w,(h-th)//2+th)).resize((1200,628),Image.LANCZOS); og.save(f"{OUT}/og.jpg",quality=84)
json.dump(dims,open(f"{OUT}/dims.json","w"),indent=1)
print(len(dims),"images", sum(1 for d in dims.values() if d['src']=='Facebook'),"fb")
