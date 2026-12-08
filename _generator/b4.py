# -*- coding: utf-8 -*-
from b3 import *
def tag(title,amt,per,items,note=""):
    return f'<div class="tagwrap" data-r><span class="ptag__tw" aria-hidden="true"></span><article class="ptag"><span class="per">{per}</span><h3>{title}</h3><p class="amt">{amt}</p><ul>{"".join(f"<li>{i}</li>" for i in items)}</ul>{f"<p class=note>{note}</p>" if note else ""}</article></div>'
OPTS=[("rental","Venue rental",RENTAL,"The bridge, the barn, the bridal suite, a parking attendant and a one-hour rehearsal.",True,True),
("package","Furniture package",PACKAGE,"Wooden ceremony benches plus wooden tables and chairs for your reception.",True,False),
("coord","Day-of coordination",(COORD,COORD),"Rehearsal and ceremony coordination, vendor logistics, decorating help and clean-up.",False,False)]
def rng(a,b): return money(a) if a==b else f"{money(a)} – {money(b)}"
opts="".join(f'<label class="opt"><input type="checkbox" value="{k}" data-lo="{lo}" data-hi="{hi}" data-name="{n}"{" checked" if on else ""}{" disabled" if req else ""}><span><b>{n}</b><span>{d}</span><br><em>{rng(lo,hi)}</em>{" · always included" if req else ""}</span></label>' for k,n,(lo,hi),d,on,req in OPTS)
lines="".join(f'<div class="rline" data-k="{k}"><span>{n}</span><span>{rng(lo,hi)}</span></div>' for k,n,(lo,hi),d,on,req in OPTS)
pr=phero("pricing.html","Packages &amp; pricing",'Packages ','&amp; pricing',
 "Simple, transparent pricing for a covered bridge ceremony and red barn reception. Start with the venue, then add what makes your day easier.","table-sage")
pr+=f'''<section class="sec sec--linen"><div class="wrap">{sh("The essentials",'Three simple <span class="script">tags</span>',"Venue rental varies with the day of the week and your guest count; packages vary with guest count.",True)}
<div class="tags">{tag("Venue rental",rng(*RENTAL),"Per event",RENTAL_INCL,"Rate depends on the day of the week and guest count.")}{tag("Furniture package",rng(*PACKAGE),"Per event",PACKAGE_INCL,"Rate depends on guest count.")}{tag("Day-of coordination",money(COORD),"Optional add-on",COORD_INCL)}</div>
<p class="center fine" style="margin-top:50px" data-r>Pricing is subject to change. Please confirm current rates and availability with the venue.</p></div></section>
<section class="sec"><div class="wrap">{sh("Build your day",'See your <span class="script">estimate</span>',"Tick what you’d like, see the range, then send it to us with your date.")}
<div class="builder" id="builder"><div>{opts}</div>
<div class="receipt" aria-live="polite"><h3>Your Keeler estimate</h3>{lines}<div class="rtot"><span>Estimated range</span><b id="rtot">{rng(RENTAL[0]+PACKAGE[0],RENTAL[1]+PACKAGE[1])}</b></div>
<p class="rdep" id="rdep"></p><a class="btn" id="rsend" href="visit.html#inquire" style="width:100%">Send this with my date</a>
<p class="fine" style="margin-top:14px">Your exact rate depends on your date and guest count. Pricing is subject to change; confirm current rates with the venue.</p></div></div></div></section>
<section class="sec sec--ivory"><div class="wrap">{sh("Good to know",'Booking <span class="script">&amp; policies</span>')}
<ul class="incl"><li data-r>One-third reserves your date<small>The remaining balance is due 30 days before your event.</small></li><li data-r>Bring your own vendors<small>As long as they’re properly licensed and insured.</small></li><li data-r>Bring your own alcohol<small>Caterers can typically provide bar service.</small></li><li data-r>Decorate your way<small>You’re more than welcome to decorate as you see fit.</small></li><li data-r>Amplified music<small>Allowed indoors and outdoors.</small></li><li data-r>Wedding hours<small>Fri &amp; Sat 11 a.m.–11 p.m. · Sun 12–10 p.m.</small></li><li data-r>Date availability<small>Call for date availability at (904) 535-7127.</small></li></ul></div></section>'''
pr+=cta("barn-first-dance","Let’s talk dates","Check your date","Tell us your date and guest count and we’ll confirm your exact rate. Call for date availability.")
offers={"makesOffer":[{"@type":"Offer","name":n,"priceCurrency":"USD","priceSpecification":{"@type":"PriceSpecification","minPrice":lo,"maxPrice":hi,"priceCurrency":"USD"}} for k,n,(lo,hi),d,on,req in OPTS]}
page("pricing.html","Wedding Packages &amp; Pricing | The Keeler Property, Jacksonville FL",
 "The Keeler Property pricing: venue rental $3,500–$5,000 per event, furniture packages $1,000–$3,000 and optional day-of coordination for $650. Build your estimate.",pr,lds=[venue_ld(offers)])
# ---------- events
EV=[("Corporate gatherings","barn-lights","corporate","Work hard and play in style. The Keeler Property is the perfect venue for annual meetings, parties and team building events.",["Annual meetings","Business functions","Team building","Company parties"]),
("Holiday parties","chandelier","holiday","Celebrate the season with your team, friends or family under the chandeliers and string lights.",["Holiday parties","End-of-year celebrations","Family gatherings"]),
("Milestones","pavilion","party","Get the party started! Our venue has enough space for custom events of all kinds.",["Anniversaries","Birthdays","Retirements"]),
("The wedding weekend","sweetheart","wedding","Keep the whole celebration in one beautiful place, from the engagement party to the rehearsal dinner.",["Engagement parties","Bridal showers","Rehearsal dinners","Elopements"])]
evs="".join(f'<article class="ev" data-r><figure>{img(p,sizes="(max-width:560px) 92vw, 280px")}</figure><div class="ev__t"><h3>{n}</h3><p>{t}</p><ul>{"".join(f"<li>{x}</li>" for x in li)}</ul><a class="card__more" href="visit.html?type={k}#inquire">Plan this event</a></div></article>' for n,p,k,t,li in EV)
ev=phero("events.html","Parties · corporate · celebrations",'More than ','just weddings',
 "We host a variety of events, including anniversaries, corporate gatherings, birthdays, retirements and more. Contact us today to learn about the endless possibilities.","barn-hall")
ev+=f'''<section class="sec"><div class="wrap">{sh("Celebrate here",'Events of <span class="script">every kind</span>',None,True)}<div class="evs">{evs}</div></div></section>
<section class="sec sec--linen"><div class="wrap">{sh("Why Keeler",'A day in <span class="script">the country</span>',None,True)}
<ul class="incl"><li data-r>Up to 300 guests<small>Seated in the 9,500 sq ft barn or outdoors.</small></li><li data-r>30 minutes from downtown<small>Easy access from I-10 and I-295, with hotels within 15 minutes.</small></li><li data-r>Bring your own caterer &amp; bar<small>Licensed and insured vendors welcome; BYO alcohol.</small></li></ul></div></section>
<section class="sec pq"><div class="wrap">{FLOUR}<blockquote class="split">“{html.escape(REVIEWS[0][2])}”</blockquote><cite>{REVIEWS[0][0]} · Google review</cite></div></section>'''
ev+=cta("sparklers","Treat your guests","A drive in the country","Only 30 minutes from downtown Jacksonville, yet it feels a world apart. Tell us what you’re planning.")
page("events.html","Corporate Events, Parties &amp; Celebrations | The Keeler Property",
 "Host corporate meetings, team building, holiday parties, anniversaries, birthdays, retirements and showers at The Keeler Property, a 40-acre estate in Jacksonville, FL.",ev,lds=[venue_ld()])
# ---------- gallery
GAL=[("bridge-aisle","bridge"),("barn-draped","barn"),("dress-door","details barn"),("bridge-dusk","bridge lake"),("pines-couple","couples"),
("barn-first-dance","barn couples"),("table-sage","details"),("bridge-ceremony","bridge"),("lake-golden","lake couples"),("barn-lights","barn"),("table-lavender","details"),
("dock","lake"),("processional","bridge couples"),("reception-table","details"),("lake-redbarn","lake barn"),("barn-kiss","barn couples"),("bridge-pines","bridge"),
("aisle-jars","bridge details"),("fence-couple","couples"),("bridge-blue","bridge"),("sweetheart","details"),("misty-pines","lake"),("red-barn-door","barn couples"),
("bridge-benches-hd","bridge"),("lawn-bridge","couples bridge"),("barn-hall","barn details"),("bridge-lake2","bridge lake"),("pines-bride","couples"),
("barn-doors-drapes","barn"),("chandelier","barn details"),("redbarn-lake","lake barn"),("bridge-drapes-ww","couples"),("bridge-front","bridge"),("pavilion","barn"),
("pines-bw","couples"),("bridal-party","lake couples"),("bridge-pavers","bridge"),("sparklers","couples"),("lake-blue","lake"),("fence-bride","couples")]
chips=[("all","All"),("bridge","Covered bridge"),("barn","Red barn"),("lake","Lake &amp; grounds"),("couples","Couples"),("details","Details")]
ch="".join(f'<button type="button" class="tab" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{l}</button>' for k,l in chips)
gi="".join(f'<figure data-cat="{c}"><button type="button" data-full="img/{n}.webp" data-alt="{html.escape(alt(n),quote=True)}" aria-label="Enlarge: {html.escape(alt(n),quote=True)}">{img(n,sizes="(max-width:700px) 92vw, 400px",lazy=i>5)}</button></figure>' for i,(n,c) in enumerate(GAL))
gal=phero("gallery.html","The album",'The ','gallery',"Real weddings and celebrations at The Keeler Property: the covered bridge, the red barn, the lake and the little details in between.","bridge-sky",ctas=False)
gal+=realweddings(RWALL,head=("Real weddings",'Happy couples, <span class="script">happy days</span>',"Past weddings and celebrations at The Keeler Property, shared by the venue and its couples."),more=False)
gal+=f'''<section class="sec" data-lbscope><div class="wrap"><div class="chips" role="group" aria-label="Filter photos">{ch}</div><div class="gal">{gi}</div>
<p class="credit">Photography by The Capps.co, Sydney Hodges Photography, Tonya Beaver Photography and our couples and guests.</p></div></section>'''
gal+=cta("lake-couple","Picture yourself here","Your photos are next","Come see the light on the lake and the bridge for yourself. Tours are by appointment.")+LB
page("gallery.html","Wedding Photo Gallery | The Keeler Property, Jacksonville FL",
 "Photos of weddings at The Keeler Property in Jacksonville, FL: covered bridge ceremonies, red barn receptions, lakeside portraits and details.",gal,lds=[venue_ld()],og="og.jpg")
