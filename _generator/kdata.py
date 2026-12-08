# -*- coding: utf-8 -*-
"""All facts for The Keeler Property demo. Sources live in ../notes.md (never on the page)."""
NAME="The Keeler Property"
ADDR1="17255 Normandy Blvd"; CITY="Jacksonville"; ST="FL"; ZIP="32234"
ADDR=f"{ADDR1}, {CITY}, {ST} {ZIP}"
LAT,LNG=30.2066364,-81.9873886
PHONE="(904) 535-7127"; TEL="tel:+19045357127"
EMAIL="jenniferakr@gmail.com"
CID=int("86caf0993c82cf28",16)
GMAPS=f"https://maps.google.com/?cid={CID}"
DIRS="https://www.google.com/maps/dir/?api=1&amp;destination=The+Keeler+Property%2C+17255+Normandy+Blvd%2C+Jacksonville%2C+FL+32234"
MAPEMBED=f"https://maps.google.com/maps?q={LAT},{LNG}&amp;z=15&amp;output=embed"
FB="https://www.facebook.com/TheKeelerProperty"
WW="https://www.weddingwire.com/biz/the-keeler-property-jacksonville/6ef13e8e6cc67544.html"
KNOT="https://www.theknot.com/marketplace/the-keeler-property-jacksonville-fl-490202"
HCTG="https://www.herecomestheguide.com/wedding-venues/florida/the-keeler-property"
RATING=4.8; RCOUNT=83
EVENTS=["Weddings","Elopements","Rehearsal dinners","Bridal showers","Engagement parties","Anniversaries","Birthdays","Retirements","Corporate gatherings","Holiday parties","Team building"]
# verbatim reviews (author, source, text, title or None)
REVIEWS=[
("Sheena Salmon","Google review","The keeler property is a beautiful place to get married or have any celebration honestly. It has that great southern chic style and lots of space for guests. Parking is convenient and you can easily get to the bridge or the main hall.",None),
("Tom Crow","Google review","The Keeler Property is such an amazing venue for a wedding.  The covered bridge is perfect for the ceremony and the barn is great for the reception.   Such a picturesque place for all the photo ops and then some.…",None),
("Estory Visuals","Google review","We captured photo and video for Destiny and Colt’s wedding at The Keeler Property, and it was such a great time. The venue offers a blend of rustic charm and spacious outdoor areas, giving us plenty of spots to film and photograph…",None),
("Courtney","WeddingWire","The Keeer property is absolutely beautiful! The staff is wonderful, helpful and easy to work with. The barn is perfect in case of weather, the bridal suite is great for getting ready and all the tables and chairs are provided. The covered bridge is perfect for beautiful photos!","Beautiful property, best staff!"),
("Kayla B.","The Knot","This venue is beautiful! It is what I hoped for in a venue and is what gave my day that special something. People say theres always something that goes wrong on your wedding day, but nothing did thanks to the staff. the bridge is gorgeous for the ceremony and photos. There's plenty of space at the reception barn for dancing, seating and games. Thank you to the Keeler property staff for making my wedding day perfect!",None),
("Erin","WeddingWire","I honestly can say we had the most amazingly beautiful wedding and that is all I have been hearing from our guests as well!!! The venue is so spacious and grounds are just majestic!!! Staff is very sweet as well♥️♥️♥️","I absolutely loved the venue and couldn’t be happier !!!"),
("Savannah J.","The Knot","My wedding was beautiful and everything I wanted it to be! I am still getting compliments from my guests in how beautiful my venue was and how much they enjoyed themselves. My pictures are gorgeous with the property. The Keeler Property team was amazing to work with! They were so helpful and accommodating throughout the whole process.",None),
("Lauren W.","The Knot","We fell in love with this property the second we drove onto it. It was a bit of a drive to get out there but it is definitely worth it! The bridge provided a romantic, natural setting for the ceremony and it didn't need a lot of extra decor. We were unable to use the barn for our reception but a tent by the lake was perfect! There was a beautiful breeze and the view was fantastic!",None),
("Leann M.","Married here, 2014","We got married on Sunday April 13th 2014 and we had a blast. All of our guests loved The Keeler Property and commented about how beautiful and unique the venue was! The staff at The Keeler Property was extremely helpful and easy to work with as well!",None),
("Julie E.","The Knot","Beautiful venue! Our wedding was gorgeous. If you’re looking for a southern, yet classy place to get married, visit the Keeler Property!",None),
("Felicia A.","The Knot","Beautiful venue! The staff was so sweet and made sure that everything ended up working out in the end.",None),
("Dottie","WeddingWire","This venue beautiful and affordable!",None),
]
RENTAL=(3500,5000); PACKAGE=(1000,3000); COORD=650
RENTAL_INCL=["The covered bridge for your ceremony","The red barn for your reception","The bridal suite","A parking attendant","A one-hour rehearsal"]
PACKAGE_INCL=["Wooden ceremony benches","Wooden tables and chairs for your reception"]
COORD_INCL=["Coordinating the rehearsal and the ceremony","Working with your vendors on arrival times and logistics","Help with ceremony and reception decorations","Clean-up"]
VENDORS=[("Event planning",["Southern Charm Weddings and Event"]),
("Caterers &amp; bakeries",["Anthony’s Gourmet Catering","Biscotti’s","Bono’s Bistro","Catering by Liz","PJ’s Catering"]),
("Bartending",["Catered Cocktails","PJ’s Catering"]),
("Rentals &amp; supplies",["Anything with Plants","Beachview Event Rentals","Emerson Nursery &amp; Rental Plants","First Coast Rentals","Southern Charm Vintage Rentals"]),
("Hotels",["Fairfield Inn &amp; Suites Jacksonville West/Chaffee Point"]),
("Florists",["Rose of Sharon"]),
("Photography",["Christy Whitehead Photography","Erin Nicole Photography","Footstone Photography","K2 Media &amp; Photography","Oaks Photo Booth","Tin Can Photo Lounge"]),
("Stationery",["To &amp; From with Love"]),
("Videography",["Drawn In Media","K2 Media &amp; Photography"]),
("Music",["K2 Media &amp; Photography","Mojo Roux (band)","Rivertown Entertainment (DJ)"]),
("Bridal party",["Bella Bridesmaid"])]
FAQ=[
("The property",[
 ("How many guests can The Keeler Property hold?","Up to 300 guests, seated, in the red barn or outdoors. With 40 acres to spread out, more than 300 guests can enjoy the property at once."),
 ("What spaces are on the property?","A weathered covered bridge for ceremonies, a 9,500 square-foot red barn for receptions, a lake with a white-railed dock, a bridal suite and 40 acres of lawn, fields and pines."),
 ("Is there a bridal suite?","Yes. Our bridal suite has a vanity wall and a relaxation area with plenty of room for the wedding party to get ready."),
 ("Do you have indoor and outdoor options?","Both. Choose from indoor space in the barn, covered outdoor space on the bridge and open-air settings across the grounds."),
 ("Does the property have restrooms?","Yes, we have spacious, charming restrooms to accommodate large events."),
 ("Is the venue wheelchair accessible?","Yes, the venue is wheelchair accessible."),
]),
("Weddings",[
 ("Can we have the ceremony and reception here?","Yes. Most couples say their vows on the covered bridge, then celebrate in the red barn. The field can also host your ceremony or cocktail hour, and the barn can host ceremonies too."),
 ("Is there a wedding coordinator?","Yes, there is an optional day-of coordination package ($650). Our coordinator can help with the rehearsal, ceremony and decorating, along with other personal requests, so you can enjoy a stress-free celebration."),
 ("Will someone from the property be there throughout the day?","Yes, The Keeler Property staff will be present the day of your event. They also take care of directing parking."),
 ("Is a rehearsal included?","Yes, a one-hour rehearsal is included with the venue rental."),
 ("Can we decorate ourselves?","Yes, you are more than welcome to decorate the way you see fit for your event. The bridge and the barn are minimally decorated, leaving plenty of room for your own creativity."),
 ("What kinds of ceremonies do you host?","Religious, non-religious, interfaith, civil union and commitment ceremonies, and elopements."),
]),
("Pricing &amp; booking",[
 ("How much does a wedding at The Keeler Property cost?","Venue rental is $3,500 to $5,000 per event, depending on the day of the week and your guest count. Furniture packages run $1,000 to $3,000 depending on guest count, and day-of coordination is an optional $650. Pricing is subject to change, so please confirm current rates with the venue."),
 ("What does the venue rental include?","The covered bridge for your ceremony, the red barn for your reception, the bridal suite, a parking attendant and a one-hour rehearsal."),
 ("What is your payment policy?","One-third of the payment is due to reserve your date. The remaining balance is due 30 days before the event."),
 ("What are the event hours?","Wedding hours are Friday and Saturday from 11:00 a.m. to 11:00 p.m., and Sunday from 12:00 p.m. to 10:00 p.m. Hours for other events are set when you book."),
 ("Is my date available?","Call for date availability at (904) 535-7127, or send us your date through our inquiry form."),
]),
("Vendors &amp; policies",[
 ("Can we bring our own vendors?","Absolutely, as long as the companies you choose to work with are properly licensed and insured."),
 ("Do you have a preferred vendor list?","Yes, we have several companies we recommend. You'll find our preferred vendor list on the Weddings page."),
 ("What is your alcohol policy?","Alcohol is permitted, and you may bring your own. Typically, caterers can provide bar service, and we have a list of preferred bartenders."),
 ("Can we have amplified music?","Yes, amplified music is allowed indoors and outdoors."),
]),
("Visiting",[
 ("Where is The Keeler Property?","At 17255 Normandy Blvd, Jacksonville, FL 32234, in a charming rural corner of Jacksonville just 30 minutes from downtown, with easy access from I-10 and I-295."),
 ("Are there hotels nearby?","Yes, there are several hotels within 15 minutes of the property."),
 ("How do we schedule a tour?","Tours are by appointment. Call (904) 535-7127 or send us your date and guest count through our inquiry form, and we'll set up a time."),
 ("Do you host events other than weddings?","Yes. We host anniversaries, birthdays, retirements, bridal showers, engagement parties, rehearsal dinners, corporate gatherings, annual meetings, team building and holiday parties."),
]),
]
