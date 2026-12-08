# -*- coding: utf-8 -*-
from b2 import *
def space(id_,no,eye,title,paras,facts,a,b,flip=False,posa=None,posb=None):
    ps="".join(f"<p data-r>{p}</p>" for p in paras)
    fs="".join(f"<li>{f}</li>" for f in facts)
    return f'''<section class="sec{' sec--linen' if flip else ''}" id="{id_}"><div class="wrap space{' space--flip' if flip else ''}">
<div class="space__ph" data-r><figure class="a">{img(a,sizes="(max-width:900px) 55vw, 340px",pos=posa)}</figure><figure class="b">{img(b,sizes="(max-width:900px) 40vw, 240px",pos=posb)}</figure></div>
<div><p class="card__no">{no}</p>{sh(eye,title)}{ps}<ul class="facts" data-r>{fs}</ul></div></div></section>'''
PANOS=[("pano-bridge","The covered bridge","A 360-degree view inside the covered bridge, with benches on either side and the lawn through the open end"),
("pano-barn","The red barn","A 360-degree view of the empty red barn hall with its wood walls and open doors"),
("pano-suite","The bridal suite","A 360-degree view of the bridal suite with a sofa, sliding barn door and vanity")]
pano_tabs="".join(f'<button class="tab" role="tab" id="pt{i}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}" data-src="img/{n}.webp" data-label="{l}" data-alt="{a}">{l}</button>' for i,(n,l,a) in enumerate(PANOS))
prop=phero("property.html","40 acres · Jacksonville, Florida",'The property ','bridge, barn &amp; lake',
 "A breathtaking 40-acre private country estate with a covered bridge, a lakeside red barn, a bridal suite and room for up to 300 guests.","bridge-dusk",pos="50% 50%")
prop+=space("bridge","No. 01","The covered bridge",'Say “I do” <span class="script">under the timbers</span>',
 ["Our covered bridge is where most Keeler couples say their vows. Weathered timbers rise overhead, wooden benches line the aisle, iron chandeliers hang from the rafters, and the open far end frames the lawn and pines behind you.",
  "Because the bridge is so beautiful on its own, classic, simple touches look splendid: a runner, a few flowers, maybe lanterns at the entrance. Guests are covered from the sun, and the photo opportunities are endless."],
 ["Ceremonies","Wooden benches","Covered outdoor space"],"bridge-benches-hd","aisle-jars")
prop+=f'''<section class="sec sec--ink"><div class="wrap">{sh("Walk the property",'Look around <span class="script">in 360°</span>',"Drag the view, or use the arrow keys, to stand inside the bridge, the barn and the bridal suite.",True)}
<div class="tabs__list" role="tablist" aria-label="Choose a 360 view" id="panotabs" style="justify-content:center">{pano_tabs}</div>
<div class="pano" tabindex="0" role="img" data-tabs="panotabs" aria-label="360 view"><div class="pano__strip"></div><span class="pano__lb"></span><span class="pano__hint">← Drag to look around →</span></div></div></section>'''
prop+=space("barn","No. 02","The red barn",'Room for everyone <span class="script">you love</span>',
 ["Our 9,500 square-foot barn welcomes up to 300 guests, and its large wooden doors open to the field so the party can spill outside. Warm wood walls, string lights and chandeliers set the mood, with plenty of space for dining, dancing and games.",
  "Keep it simple or dress it to the rafters. The barn is minimally decorated on purpose, a blank canvas for your colors, florals and draping."],
 ["Up to 300 guests","9,500 sq ft","Doors open to the field"],"red-barn-door","chandelier",flip=True,posa="35% 50%")
prop+=f'''<section class="sec"><div class="wrap"><div class="dress">{sh("Make it yours",'One barn, <span class="script">many moods</span>',None,True)}
<div class="center"><div class="seg" role="group" aria-label="Show the barn">
<button type="button" aria-pressed="true" data-cap="Ready for you: wide-open space with the field just beyond.">Ready for you</button>
<button type="button" aria-pressed="false" data-cap="Set for dinner: round tables, ivory linens and lavender florals.">Set for dinner</button>
<button type="button" aria-pressed="false" data-cap="Dressed for a reception: ivory ceiling drapes and chandeliers.">Fully dressed</button></div></div>
<div class="dress__stage" data-r>{img("pavilion",sizes="(max-width:1200px) 92vw, 1200px",cls="on",pos="50% 55%")}{img("table-lavender",sizes="(max-width:1200px) 92vw, 1200px",pos="50% 55%")}{img("barn-draped",sizes="(max-width:1200px) 92vw, 1200px",pos="50% 40%")}</div>
<p class="dress__cap center" aria-live="polite">Ready for you: wide-open space with the field just beyond.</p></div></div></section>'''
prop+=space("lake","No. 03","The lake",'Still water, <span class="script">golden light</span>',
 ["The barn sits right on the lake, and on calm evenings the water mirrors the pines, the bridge and the barn. A white-railed dock reaches out over the water, made for portraits at sunset.",
  "Between the lake, the white ranch fence and the tall pines, there’s a new backdrop around every corner of the property."],
 ["Lakeside portraits","Dock","Sunset views"],"dock","redbarn-lake")
prop+=space("suite","No. 04","The bridal suite",'Getting ready, <span class="script">together</span>',
 ["Our bridal suite has a vanity wall and a relaxation area with plenty of room for the wedding party to get ready, so the morning feels as easy as the evening."],
 ["Vanity wall","Relaxation area","Room for the whole party"],"vanity","getting-ready",flip=True)
prop+=space("grounds","No. 05","The grounds",'Forty acres <span class="script">of country</span>',
 ["A tree-lined drive leads guests in from Normandy Boulevard to 40 acres of lawn, fields and pines. It feels a world apart, yet it’s only 30 minutes from downtown Jacksonville and easily reached from I-10 and I-295.",
  "Plenty of parking (with an attendant directing guests), spacious restrooms and wheelchair access make the day comfortable for everyone.",
  "Owner Jennifer fell in love with this estate while searching for her own wedding venue, and she and the team would love to welcome you for a tour."],
 ["Parking attendant","Restrooms","Wheelchair accessible"],"drive","fence-bride")
prop+=cta("bridge-ceremony","Come walk it with us","See it in person","Photos are lovely, but nothing beats standing on the bridge. Tours are by appointment.")
page("property.html","The Property: Covered Bridge, Red Barn &amp; Lake | The Keeler Property",
 "Tour The Keeler Property: a covered bridge ceremony site, a 9,500 sq ft red barn for up to 300 guests, a lake with a dock, a bridal suite and 40 acres in Jacksonville, FL.",prop,lds=[venue_ld()],og="og.jpg")
# ---------- weddings
SETS=[("Covered bridge","bridge-vows","The classic Keeler ceremony: benches under the timbers and the lawn glowing through the far end. Covered from the sun, and stunning in photos."),
("The open field","lawn-bridge","The field can be the setting for your ceremony or your cocktail hour, with the bridge and the white fence behind you and the Florida sky overhead."),
("The red barn","barn-doors-drapes","The barn can host your ceremony as well as your reception, with its big doors thrown open to the lawn and draped in sheer fabric.")]
st_tabs="".join(f'<button class="tab" role="tab" id="st{i}" aria-controls="sp{i}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}">{n}</button>' for i,(n,_,_) in enumerate(SETS))
st_pan="".join(f'<div class="tpanel" role="tabpanel" id="sp{i}" aria-labelledby="st{i}"{" hidden" if i else ""}><figure>{img(p,sizes="(max-width:860px) 92vw, 640px",lazy=i>0)}</figure><div><h3>{n}</h3><p>{t}</p></div></div>' for i,(n,p,t) in enumerate(SETS))
DAY=[("Get ready","window-bride","Start the morning in the bridal suite, with the vanity wall, the relaxation area and your favorite people."),
("Cross the bridge","processional","Walk down the aisle beneath the timbers while your guests turn on the wooden benches to watch you arrive."),
("Lakeside portraits","lake-golden","Slip away for golden-hour portraits by the lake, the dock and the white ranch fence."),
("Under the string lights","barn-kiss","Your reception in the red barn: dinner, toasts and dancing beneath strands of warm light."),
("Raise a toast","table-sage","Take your seats at tables dressed in your colors and florals, then raise a glass with your people."),
("Sparkler send-off","sparklers","End the night walking through a tunnel of sparklers and cheers.")]
tl="".join(f'<div class="tl__s"><figure>{img(p,sizes="(max-width:800px) 86vw, 520px")}</figure><div><span class="tl__n" aria-hidden="true">{i+1}</span><h3>{t}</h3><p>{x}</p></div></div>' for i,(t,p,x) in enumerate(DAY))
vend="".join(f'<div><h3>{c}</h3><ul>{"".join(f"<li>{v}</li>" for v in vs)}</ul></div>' for c,vs in VENDORS)
wed=phero("weddings.html","Weddings at Keeler",'Your wedding, ','your way',
 "When it comes to weddings, the venue is everything. It’s easy to find a venue, but you want <em>the</em> venue: the perfect place to celebrate the one-of-a-kind love you share.","vows-portrait",pos="50% 35%")
wed+=f'''<section class="sec"><div class="wrap">{sh("Where will you say “I do”?",'Choose your <span class="script">ceremony setting</span>')}
<div class="tabs__list" role="tablist" aria-label="Ceremony settings">{st_tabs}</div>{st_pan}</div></section>
<section class="sec sec--linen"><div class="wrap">{sh("Your day at Keeler",'Plank by plank, <span class="script">moment by moment</span>',"Here’s how a day here usually unfolds, from the first curl to the last sparkler.",True)}
<div class="tl"><div class="tl__rail" aria-hidden="true"><i></i></div>{tl}</div></div></section>
<section class="sec"><div class="wrap">{sh("What’s included",'Everything you need <span class="script">to begin</span>',"Your venue rental covers the essentials. Add a furniture package and day-of coordination to make it effortless.",True)}
<ul class="incl">{"".join(f'<li data-r>{x}</li>' for x in RENTAL_INCL)}<li data-r>Lighting and sound<small>So the barn glows and every toast is heard.</small></li></ul>
<div class="center" style="margin-top:40px"><a class="btn" href="pricing.html">See packages &amp; pricing</a></div></div></section>
<section class="sec sec--ink"><div class="wrap space"><div class="space__ph" data-r><figure class="a">{img("table-lavender",sizes="(max-width:900px) 55vw, 340px")}</figure><figure class="b">{img("sweetheart",sizes="(max-width:900px) 40vw, 240px")}</figure></div>
<div>{sh("Day-of coordination",'We’re here <span class="script">to help</span>')}
<p data-r>Planning a wedding isn’t the most stress-free experience in life. Our optional day-of coordination package ({money(COORD)}) takes the to-dos off your family’s plate, so everyone can enjoy the day while we take care of the details.</p>
<ul class="ticks" data-r>{"".join(f"<li>{x}</li>" for x in COORD_INCL)}</ul>
<p data-r>Our coordinator can also answer questions and recommend services ranging from hair stylists to caterers.</p></div></div></section>
<section class="sec sec--ivory"><div class="wrap">{sh("Preferred vendors",'Friends of <span class="script">the property</span>',"Bring your own licensed and insured vendors, or start with companies we recommend.")}
<div class="vend" data-r>{vend}</div></div></section>
<section class="sec"><div class="wrap">{sh("From the guest book",'Couples <span class="script">say it best</span>',None,True)}{gbook([REVIEWS[4],REVIEWS[3],REVIEWS[7]])}</div></section>'''
wed+=realweddings(["rw-party-wide","rw-aisle-dad","rw-altar","rw-family-steps","rw-suite","rw-bridesmaids"],head=("Past celebrations",'Real weddings <span class="script">at Keeler</span>',"A few of the couples and families who have celebrated here."))
wed+=cta("lake-redbarn","Your date is waiting","Let’s plan your day","Send us your date and guest count, and we’ll set up a time to walk the bridge and the barn together.")+LB
page("weddings.html","Weddings at The Keeler Property | Covered Bridge Ceremonies, Jacksonville FL",
 "Plan a covered bridge ceremony and red barn reception at The Keeler Property in Jacksonville, FL: ceremony settings, a day timeline, what’s included, day-of coordination and preferred vendors.",wed,lds=[venue_ld()])
