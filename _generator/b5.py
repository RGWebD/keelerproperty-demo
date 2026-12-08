# -*- coding: utf-8 -*-
from b4 import *
RT=[("Google",RATING,RCOUNT,GMAPS),("WeddingWire",4.5,18,WW),("The Knot",4.5,14,KNOT)]
rts="".join(f'<a class="rate" href="{u}" rel="noopener" target="_blank" data-r><b>{r}</b>{stars(r)}<span>{c} reviews on {n}</span></a>' for n,r,c,u in RT)
rv=phero("reviews.html","The guest book",'Kind words ','from our couples',"Over the years, couples and guests have filled our guest book with memories of the bridge, the barn and the people who made their day easy.","barn-dance-wide")
rv+=f'''<section class="sec sec--linen"><div class="wrap"><div class="ratings">{rts}</div>{sh("Signed with love",'Our <span class="script">guest book</span>',None,True)}{gbook(REVIEWS)}
<div class="center" style="margin-top:50px"><a class="btn btn--ghost" href="{GMAPS}" rel="noopener" target="_blank">Read more on Google</a></div></div></section>'''
rv+=cta("bridge-aisle","Write your own chapter","Come see why","Book a tour, stand on the bridge and picture your day.")
rld={"review":[{"@type":"Review","author":{"@type":"Person","name":a},"reviewBody":t} for a,src,t,ti in REVIEWS]}
page("reviews.html","Reviews | The Keeler Property Wedding Venue, Jacksonville FL",
 "Read reviews of The Keeler Property: 4.8 stars from 83 Google reviews. Couples love the covered bridge ceremonies, the red barn and the helpful staff.",rv,lds=[venue_ld(rld)])
# ---------- faq
def slug(s): return re.sub(r'[^a-z]+','-',s.lower().replace('&amp;','and')).strip('-')
jump="".join(f'<a href="#{slug(g)}">{g}</a>' for g,_ in FAQ)
grp="".join(f'<div class="faqgrp" id="{slug(g)}"><h2>{g}</h2><div class="faq">{"".join(f"<details class=qa><summary>{q}</summary><div><p>{a}</p></div></details>" for q,a in qs)}</div></div>' for g,qs in FAQ)
fq=phero("faq.html","Questions &amp; answers",'Frequently ','asked',"Round tables or square ones? What time should your event begin? We specialize in events and are here to answer any and all of your questions. Here are a few to get you started.","bridge-vows")
fq+=f'<section class="sec"><div class="narrow"><nav class="jump" aria-label="FAQ topics">{jump}</nav>{grp}</div></section>'
fq+=cta("bridge-ceremony","Still wondering?","Ask us anything","Call or send a note, and we’ll be happy to help.")
fld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":html.unescape(q),"acceptedAnswer":{"@type":"Answer","text":html.unescape(a)}} for g,qs in FAQ for q,a in qs]}
page("faq.html","FAQ | The Keeler Property Wedding &amp; Event Venue, Jacksonville FL",
 "Answers about The Keeler Property: capacity (300), pricing, what’s included, bridal suite, vendors, alcohol, music, hours, payment policy and tours.",fq,lds=[venue_ld(),fld])
# ---------- visit
types=[("wedding","Wedding"),("elopement","Elopement"),("rehearsal","Rehearsal dinner"),("shower","Bridal shower or engagement party"),("party","Birthday, anniversary or retirement"),("corporate","Corporate event"),("holiday","Holiday party"),("other","Something else")]
opt="".join(f'<option value="{l}">{l}</option>' for k,l in types)
vs=phero("visit.html","Plan a visit",'Come see ','the bridge',"Tours are by appointment. Send us your date and guest count, or give us a call, and we’ll find a time to walk the property with you.","drive",ctas=False)
vs+=f'''<section class="sec sec--linen" id="inquire"><div class="wrap visit"><div>{sh("Inquire or book a tour",'Tell us <span class="script">about your day</span>')}
<form class="form" id="inq" data-to="{EMAIL}" novalidate>
<label>Your name(s)<input name="name" autocomplete="name" required></label>
<label>Email<input name="email" type="email" autocomplete="email" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel"></label>
<label>Event type<select name="type">{opt}</select></label>
<label>Event date<input name="date" type="date"></label>
<label>Guest count<select name="guests"><option>Under 50</option><option>50–100</option><option selected>100–150</option><option>150–200</option><option>200–250</option><option>250–300</option></select></label>
<fieldset><legend>Spaces you love</legend><div class="checks"><label><input type="checkbox" name="space" value="Covered bridge"> Covered bridge</label><label><input type="checkbox" name="space" value="Red barn"> Red barn</label><label><input type="checkbox" name="space" value="Lakeside"> Lakeside</label><label><input type="checkbox" name="space" value="Open field"> Open field</label><label><input type="checkbox" name="space" value="Bridal suite"> Bridal suite</label></div></fieldset>
<label class="full" style="flex-direction:row;display:flex;align-items:center;gap:10px;text-transform:none;letter-spacing:0;font-size:.95rem"><input type="checkbox" name="flex" value="1" style="width:auto;accent-color:var(--red)"> Our date is flexible</label>
<label>I’d like to<select name="want"><option>Book a tour</option><option>Check my date</option><option>Get a quote</option></select></label>
<label class="full">Message<textarea name="msg" placeholder="Tell us about your plans…"></textarea></label>
<div class="full"><button class="btn" type="submit">Send my inquiry</button><p class="formnote">This opens a pre-filled email to {EMAIL}. Prefer to talk? Call <a href="{TEL}">{PHONE}</a>.</p><p class="formnote" id="inqdone" hidden role="status">Your email app should open with everything filled in. Just press send!</p></div>
</form></div>
<aside class="vcard" data-r><h3>The Keeler Property</h3><a class="bigtel" href="{TEL}">{PHONE}</a>
<dl><dt>Address</dt><dd>{ADDR1}<br>{CITY}, {ST} {ZIP}</dd><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd><dt>Tours</dt><dd>By appointment</dd><dt>Dates</dt><dd>Call for date availability</dd><dt>Getting here</dt><dd>30 minutes from downtown Jacksonville, with easy access from I-10 and I-295. Several hotels are within 15 minutes.</dd></dl>
<div class="ctas"><a class="btn btn--sm" href="{DIRS}" rel="noopener" target="_blank">Get directions</a><a class="btn btn--ghost btn--sm" href="{FB}" rel="noopener" target="_blank">Facebook</a></div>
<iframe class="map" title="Map to The Keeler Property, 17255 Normandy Blvd, Jacksonville FL" src="{MAPEMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></aside></div></section>'''
vs+=cta("lake-redbarn","See you soon","We’ll leave the doors open","Treat your guests to a drive in the country, just 30 minutes from downtown Jacksonville.",btn2=(DIRS,"Get directions"))
page("visit.html","Plan a Visit &amp; Book a Tour | The Keeler Property, Jacksonville FL",
 "Book a tour of The Keeler Property, 17255 Normandy Blvd, Jacksonville FL 32234. Call (904) 535-7127 or send your date and guest count. Tours by appointment.",vs,lds=[venue_ld()])
