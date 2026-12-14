import re
#!/usr/bin/env python3
"""Builds the static African Nature Trek Safaris site into OUT. Run: python3 build.py"""
import json, html, os, datetime
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + os.sep
# >>> PLACEHOLDERS: African Nature Trek Safaris contact details are not confirmed yet.
# Replace these values (and BASE) when Gabriel sends them, then rerun this script.
SITE = 'https://www.africannaturetreksafaris.com/'  # PLACEHOLDER domain
BRAND = 'African Nature Trek Safaris'
PHONE = '+254 700 000 000'; PHONE_RAW = '+254700000000'  # PLACEHOLDER phone / WhatsApp
EMAIL = 'info@africannaturetreksafaris.com'  # PLACEHOLDER email
WA = 'https://wa.me/254700000000'  # PLACEHOLDER WhatsApp
BASE = 'Kenya'  # PLACEHOLDER office town, e.g. 'Nairobi' or 'Diani'
SOCIAL = {}  # PLACEHOLDER: add {'Facebook': url, 'Instagram': url} when known
NEWS = ''  # PLACEHOLDER mailing-list URL; the link is hidden while empty
# <<< PLACEHOLDERS
TODAY = datetime.date(2026, 12, 14).isoformat()
e = html.escape
MONTHS = 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()

# ---------------------------------------------------------------- data
COUNTRIES = {
 'kenya': dict(name='Kenya', hero='kenya-hero', card='kenya-red-road',
   alt_hero='Wildebeest herds of the Great Migration on the Maasai Mara plains, Kenya',
   alt_card='Red earth road crossing Tsavo East National Park, Kenya',
   title='Kenya Safari Tours & Packages 2027 | Maasai Mara, Amboseli, Tsavo',
   desc='Private Kenya safaris from Nairobi, Mombasa and Diani: Maasai Mara, Amboseli, Tsavo, Lake Nakuru and Ol Pejeta. 5 to 9 day packages with published group prices.',
   h1='Kenya safaris, <em>from the people who live here</em>',
   lead='Our home country and our speciality. From the Mara\'s big cats to Amboseli\'s elephants under Kilimanjaro and the red earth of Tsavo, every Kenya safari we run is private and planned around you, with pickups in Nairobi, Mombasa or Diani.',
   tagline='Big cats, the Great Migration and the coast',
   best=[2,2,1,0,0,1,2,2,2,2,1,1],
   facts=[('Best time','Jul to Oct, and Jan to Feb'),('Ideal length','5 to 9 days'),('Gateways','Nairobi (JKIA), Mombasa, Diani (Ukunda)'),('Entry','Kenya eTA, applied for online before travel')],
   parks=[('Maasai Mara National Reserve','masai-mara-lion','Lion in the long grass of the Maasai Mara','Kenya\'s most famous reserve: lion, leopard and cheetah all year, and the Great Migration river crossings from about July to October.'),
          ('Amboseli National Park','amboseli-elephants','Elephant mother and calf in Amboseli National Park','Big-tusked elephant herds walking the swamps with Mount Kilimanjaro rising behind them on clear mornings.'),
          ('Tsavo East and Tsavo West','tsavo-elephants','Elephants dusted red in Tsavo East National Park','Kenya\'s largest wilderness, a short drive from the coast: red elephants, Mudanda Rock, Mzima Springs and the Shetani lava flow.'),
          ('Lake Nakuru National Park','lake-nakuru-rhino','Rhino grazing in Lake Nakuru National Park','A Rift Valley lake with black and white rhino, Rothschild\'s giraffe and, depending on water levels, flamingos and pelicans.'),
          ('Ol Pejeta and Laikipia','ol-pejeta-rhino','Black rhino in the grass','Private conservancies under Mount Kenya, home to some of the country\'s rhino populations and a chimpanzee sanctuary at Sweetwaters.'),
          ('Samburu National Reserve','samburu-giraffe','Reticulated giraffes in Samburu National Reserve','Dry northern country with species found nowhere further south: reticulated giraffe, Grevy\'s zebra, gerenuk and Beisa oryx.')],
   more=[('Meru National Park','Quiet, rivers and doum palms, where Elsa the lioness of Born Free was released.'),('Lake Naivasha and Hell\'s Gate','Boat rides among hippos and cycling past giraffe and zebra in the gorge.'),('Nairobi National Park','Rhino and lion with the city skyline behind them, ideal on an arrival or departure day.'),('Shimba Hills and Diani Beach','Forest elephants and sable antelope above the coast, then white sand at Diani, where we are based.')],
   faq=[('When is the Great Migration in the Maasai Mara?','The herds usually arrive in the Mara from about July and stay until around October, with the Mara River crossings most likely from late July to September. Timing shifts each year with the rains.'),
        ('Do I need a visa for Kenya?','Most visitors need a Kenya Electronic Travel Authorisation (eTA), applied for online before you fly. Check the current rules for your passport before booking flights.'),
        ('Can I combine a Kenya safari with the beach?','Yes. Many of our safaris start or end at the coast. Tsavo and Amboseli are the easiest parks to combine with Diani or Mombasa.'),
        ('Jeep or bus safari?','Our 4x4 Land Cruiser jeeps have pop-up roofs and reach more remote tracks. Safari minibuses cost a little less per person. Both are private to your group.')]),
 'tanzania': dict(name='Tanzania', hero='tanzania-hero', card='serengeti-migration',
   alt_hero='Sunset over acacia trees in the Serengeti, Tanzania',
   alt_card='Wildebeest grazing under an acacia in the Serengeti',
   title='Tanzania Safari Tours | Serengeti, Ngorongoro & Zanzibar',
   desc='Tailor-made Tanzania safaris with African Nature Trek Safaris: the Serengeti migration, Ngorongoro Crater, Tarangire and Zanzibar beaches. Combine easily with Kenya.',
   h1='Tanzania, <em>the endless plains</em>',
   lead='The Serengeti, the Ngorongoro Crater and Tarangire\'s baobabs form one of the great safari circuits on earth, and Zanzibar is a short flight away. We plan Tanzania on its own or as a cross-border trip from Kenya.',
   tagline='Serengeti, Ngorongoro and Zanzibar',
   best=[2,2,1,0,0,2,2,2,2,2,1,1],
   facts=[('Best time','Jun to Oct; Jan to Mar for calving'),('Ideal length','5 to 10 days'),('Gateways','Kilimanjaro (JRO), Arusha, Zanzibar'),('From Kenya','By road via Namanga or Isebania')],
   parks=[('Serengeti National Park','serengeti-migration','Wildebeest herds in the Serengeti','The Great Migration\'s home for most of the year: calving in the south from about January to March, then the herds move north towards the Mara.'),
          ('Ngorongoro Crater','ngorongoro-crater','View into the Ngorongoro Crater and Lake Magadi','A vast volcanic caldera with a permanent population of lion, buffalo, elephant and one of the best chances of black rhino in Tanzania.'),
          ('Tarangire National Park','tarangire-elephants','Elephants beneath a baobab in Tarangire National Park','Baobab-studded country with large elephant herds, especially in the dry season from June to October.'),
          ('Zanzibar','zanzibar-stone-town','Narrow street in Stone Town, Zanzibar','Stone Town\'s alleys, spice farms and Indian Ocean beaches: the classic way to finish a Tanzania safari.'),
          ('Kilimanjaro','kilimanjaro-camp','Tents on the slopes of Mount Kilimanjaro at dusk','Africa\'s highest mountain, for climbers or for the view on the drive between Kenya and Tanzania.'),
          ('Hot-air balloon safaris','balloon-safari','Hot-air balloon over the Serengeti at dawn','A dawn flight over the Serengeti plains, finished with a bush breakfast. Book well ahead in peak season.')],
   more=[('Lake Manyara National Park','A compact park below the Rift escarpment, known for its forest, birdlife and lions that sometimes climb trees.'),('Kenya and Tanzania combined','Cross from Amboseli or the Mara and see both halves of the Serengeti–Mara ecosystem on one trip.')],
   faq=[('When is the best time for a Tanzania safari?','June to October is dry and excellent across the north. January to March is the calving season in the southern Serengeti. April and May bring the long rains.'),
        ('Can I combine Kenya and Tanzania?','Yes. The two countries share the Serengeti–Mara ecosystem. We cross by road at Namanga (Amboseli and Arusha side) or at Isebania (Serengeti and Maasai Mara side).'),
        ('How much does a Tanzania safari cost?','Our Tanzania itineraries start from about US$4,100 per person for ten days including Zanzibar. Tanzania\'s park fees are higher than Kenya\'s: the Serengeti is about US$83 per person a day, plus a concession fee of about US$71 a night inside the park.')]),
 'rwanda': dict(name='Rwanda', hero='rwanda-hero', card='volcanoes-gorilla',
   alt_hero='Silverback mountain gorilla resting in Volcanoes National Park, Rwanda',
   alt_card='Mountain gorilla among green leaves in Volcanoes National Park',
   title='Rwanda Gorilla Trekking Tours | Volcanoes National Park',
   desc='Rwanda gorilla trekking safaris in Volcanoes National Park, chimpanzees in Nyungwe and Big Five in Akagera. Permits arranged by African Nature Trek Safaris.',
   h1='Rwanda, <em>an hour with the gorillas</em>',
   lead='Rwanda packs mountain gorillas, chimpanzees and a Big Five savanna into a small, safe and beautifully kept country. Most trips begin in Kigali and reach Volcanoes National Park in about two and a half hours.',
   tagline='Mountain gorillas and volcano forests',
   best=[2,2,0,0,0,2,2,2,2,1,0,1],
   facts=[('Best time','Jun to Sep, and Dec to Feb'),('Ideal length','3 to 5 days'),('Gateway','Kigali International Airport'),('Gorilla permit','US$1,500 per person')],
   parks=[('Volcanoes National Park','volcanoes-gorilla','Mountain gorilla in Volcanoes National Park','The Virunga volcanoes, where habituated gorilla families are visited for one hour a day. Also golden monkeys and the hike to Dian Fossey\'s grave.'),
          ('Nyungwe Forest National Park','nyungwe-waterfall','Waterfall in Nyungwe Forest National Park','Ancient montane rainforest with chimpanzee tracking, 13 primate species and a canopy walkway.'),
          ('Akagera National Park','akagera-zebra','Zebras in Akagera National Park','Rwanda\'s savanna park, restored with lion and rhino reintroductions: the Big Five plus lake boat trips.')],
   more=[('Lake Kivu','Lakeside towns, island boat trips and a calm finish after trekking.'),('Kigali','A clean, walkable capital and the Kigali Genocide Memorial, which most visitors see on their first day.')],
   faq=[('How much is a gorilla permit in Rwanda?','US$1,500 per person for one hour with a gorilla family. Permits are limited, so book three to six months ahead for peak months.'),
        ('How fit do I need to be for gorilla trekking?','Treks can take from one to several hours on steep, muddy slopes at altitude. Porters can be hired at the trailhead and we will match the group to your fitness where possible.'),
        ('Rwanda or Uganda for gorillas?','Rwanda is quicker to reach from Kigali and suits short trips. Uganda\'s permits cost less and pair well with chimpanzees and savanna parks.')]),
 'uganda': dict(name='Uganda', hero='uganda-hero', card='queen-elizabeth-tree-lion',
   alt_hero='Ranger in the misty forest of Bwindi Impenetrable National Park, Uganda',
   alt_card='Tree-climbing lion resting in a fig tree, Queen Elizabeth National Park',
   title='Uganda Safari Tours | Bwindi Gorillas, Kibale Chimps, Murchison Falls',
   desc='Uganda safaris with African Nature Trek Safaris: gorilla trekking in Bwindi, chimpanzees in Kibale, tree-climbing lions in Queen Elizabeth and Murchison Falls.',
   h1='Uganda, <em>the pearl of Africa</em>',
   lead='Gorillas in Bwindi, chimpanzees in Kibale, tree-climbing lions in Ishasha and the Nile forcing through a gorge at Murchison Falls. Uganda is the most varied primate and savanna combination in East Africa.',
   tagline='Gorillas, chimpanzees and the Nile',
   best=[2,2,1,0,0,2,2,2,2,1,0,1],
   facts=[('Best time','Jun to Sep, and Dec to Feb'),('Ideal length','6 to 10 days'),('Gateway','Entebbe International Airport'),('Gorilla permit','US$800 per person (2026)')],
   parks=[('Bwindi Impenetrable National Park','bwindi-gorilla','Mountain gorilla feeding in Bwindi Impenetrable Forest','Home to roughly half of the world\'s mountain gorillas, trekked from four sectors through steep, ancient forest.'),
          ('Kibale National Park','kibale-chimpanzees','Young chimpanzees in Kibale Forest','Some of the best chimpanzee tracking in Africa, plus red colobus and the Bigodi wetland walk.'),
          ('Queen Elizabeth National Park','queen-elizabeth-tree-lion','Lion resting in a fig tree in Queen Elizabeth National Park','The Kazinga Channel boat cruise with hippos and elephants, and the tree-climbing lions of the Ishasha sector.'),
          ('Murchison Falls National Park','murchison-falls','The Nile pouring through Murchison Falls','The Nile squeezes through a seven-metre gap. Boat trips to the base of the falls, giraffe, lion and shoebill.'),
          ('Lake Mburo National Park','lake-mburo-impala','Impala in Lake Mburo National Park','A small park on the way to Bwindi with zebra, eland, impala and walking and riding safaris.'),
          ('Boat safaris','boat-safari-hippos','Hippos in the river at Murchison Falls National Park','Uganda is a water country: the Kazinga Channel and the Victoria Nile give close views of hippo, crocodile and birds.')],
   more=[],
   faq=[('How much is a gorilla permit in Uganda?','US$800 per person for the standard one-hour visit in 2026. The Uganda Wildlife Authority has announced changes for 2027, so we confirm the rate when we book your permit. Book early for June to September and December to February.'),
        ('Is Uganda good for a first safari?','Yes, if primates are your priority. For a classic Big Five first safari, combine Uganda with Kenya or Tanzania.'),
        ('Can I fly into Kigali for Bwindi?','Yes. Southern Bwindi is often closer by road from Kigali than from Entebbe, which makes a Rwanda and Uganda combination easy.')]),
}

INCL = ['Accommodation in hand-picked lodges and tented camps, full board on safari', 'Private 4x4 safari vehicle with a professional driver-guide', 'All park, conservancy and reserve entry fees', 'Game drives and activities as listed', 'Airport and hotel transfers as listed', '24/7 support from our team on the ground']
EXCL_NOTE = 'Prices are per person sharing and vary by season, group size and lodge choice. International flights, visas, travel insurance, drinks and tips are extra. Every itinerary can be shortened, extended or combined with other destinations.'
CHILD = 'Children aged 13 and under pay 70% of the adult price in their own room, or 50% when sharing with adults.'
STYLES = ['Classic', 'Family', 'Adventure', 'Honeymoon', 'Beach']
ORDER = ['kenya', 'tanzania', 'uganda', 'rwanda']

TRIPS = [
 dict(id='classic-kenya-safari', title='Classic Kenya Safari', days=7, style='Classic', countries=['kenya'], img='masai-mara-lion', img_alt='Lion standing in the grass of the Maasai Mara',
      route=['Nairobi','Amboseli','Lake Nakuru','Maasai Mara'], price=2450, tags=['Big Five','Kilimanjaro views','Big cats'],
      summary='The ultimate introduction to Kenya: elephants beneath Kilimanjaro, rhinos on the Rift Valley floor and three nights among the big cats of the Maasai Mara.',
      stops=[('Days 1–2','Amboseli','Pickup in Nairobi and south to Amboseli. Elephant herds beneath Kilimanjaro, the swamps at Enkongo Narok and an optional Maasai village visit.','Amboseli Sopa Lodge or similar'),
             ('Day 3','Lake Nakuru','North through the Great Rift Valley to Lake Nakuru for black and white rhino, Rothschild\'s giraffe and lakeshore birds.','Sarova Lion Hill or similar'),
             ('Days 4–6','Maasai Mara','Three nights in the Mara: morning and evening drives, a full day with a bush picnic and, from about July to October, the Great Migration.','Ol-Moran Tented Camp or similar'),
             ('Day 7','Nairobi','A last morning drive, then back to Nairobi for your flight or an extension to the coast.','')],
      parks=['Amboseli National Park','Lake Nakuru National Park','Maasai Mara National Reserve']),
 dict(id='serengeti-migration-safari', title='Serengeti Migration Experience', days=8, style='Classic', countries=['tanzania'], img='serengeti-migration', img_alt='Wildebeest herds grazing in the Serengeti',
      route=['Arusha','Tarangire','Serengeti','Ngorongoro','Arusha'], price=4950, tags=['Great Migration','Big cats','Crater'],
      summary='Follow the wildebeest across the plains by road: Tarangire\'s elephants, four nights in the Serengeti placed where the herds are for your dates, and a dawn morning in the Ngorongoro Crater on the way home.',
      stops=[('Day 1','Arusha','Arrival at Kilimanjaro International Airport and transfer to a garden lodge in Arusha.','Arusha Coffee Lodge or similar'),
             ('Day 2','Tarangire','Baobabs, big elephant herds and tree-climbing pythons along the Tarangire River.','Tarangire Sopa Lodge or similar'),
             ('Days 3–6','Serengeti','Two nights in the central Serengeti, then two in a mobile camp in the north for the Mara River crossings (July to October) or at Ndutu for the calving season (January to March). Optional dawn balloon flight.','Mobile tented camp following the herds'),
             ('Day 7','Ngorongoro Crater','Back across the plains to the crater rim for the night.','Ngorongoro Sopa Lodge or similar'),
             ('Day 8','Arusha','Descend at dawn to the crater floor for lion, buffalo and black rhino, then drive back to Arusha for your evening flight.','')],
      parks=['Tarangire National Park','Ngorongoro Crater','Serengeti National Park']),
 dict(id='uganda-gorillas-chimpanzees-safari', title='Gorillas & Chimpanzees', days=8, style='Adventure', countries=['uganda'], img='bwindi-gorilla', img_alt='Mountain gorilla feeding in Bwindi Impenetrable Forest',
      route=['Entebbe','Kibale','Queen Elizabeth','Bwindi'], price=3450, tags=['Gorilla trek','Chimp trek','Boat safari'],
      summary='Primate paradise: chimpanzees in Kibale, the Kazinga Channel and Ishasha\'s tree-climbing lions, then a gorilla trek in Bwindi\'s ancient forest.',
      stops=[('Day 1','Entebbe','Arrival and an evening on the shores of Lake Victoria.','Protea Hotel Entebbe or similar'),
             ('Days 2–3','Kibale Forest','Drive west via Fort Portal. Chimpanzee tracking in Kibale, then the Bigodi wetland walk for red colobus and birds.','Primate Lodge Kibale or similar'),
             ('Days 4–5','Queen Elizabeth','A boat cruise on the Kazinga Channel among hippos and elephants, and a game drive in Ishasha for the tree-climbing lions.','Mweya Safari Lodge or similar'),
             ('Days 6–7','Bwindi','One hour with a habituated mountain gorilla family, and a Batwa community walk on the forest edge.','Gorilla Mist Camp or similar'),
             ('Day 8','Entebbe','Return to Entebbe for your flight, or continue to Rwanda.','')],
      parks=['Kibale National Park','Queen Elizabeth National Park','Bwindi Impenetrable National Park'],
      extra=['Gorilla and chimpanzee permits (Uganda gorilla permit US$800 in 2026; 2027 rate passed on at cost)']),
 dict(id='rwanda-gorilla-express', title='Rwanda Gorilla Express', days=4, style='Adventure', countries=['rwanda'], img='rwanda-volcano', img_alt='Gorilla trackers on the forested slopes of Volcanoes National Park, Rwanda',
      route=['Kigali','Volcanoes National Park','Kigali'], price=2800, tags=['Gorilla trek','Golden monkeys','Kigali'],
      summary='Efficient gorilla trekking with time for Kigali: one hour with a mountain gorilla family, golden monkeys in the bamboo and the Twin Lakes.',
      stops=[('Day 1','Kigali','Airport pickup and a guided visit to the Kigali Genocide Memorial, then north to the Virunga foothills.','Mountain Gorilla View Lodge or similar'),
             ('Day 2','Volcanoes National Park','Briefing at Kinigi and the trek to your assigned gorilla family for one hour with them.','Mountain Gorilla View Lodge or similar'),
             ('Day 3','Volcanoes National Park','Golden monkey tracking in the bamboo, then the Twin Lakes of Burera and Ruhondo.','Mountain Gorilla View Lodge or similar'),
             ('Day 4','Kigali','Drive back to Kigali for your flight, or on to Lake Kivu or Uganda.','')],
      parks=['Volcanoes National Park'], extra=['Gorilla permit (US$1,500) and golden monkey permit']),
 dict(id='family-kenya-safari', title='Family Kenya Adventure', days=8, style='Family', countries=['kenya'], img='elephant-calf', img_alt='Elephant and calf in Samburu, Kenya',
      route=['Nairobi','Ol Pejeta','Lake Naivasha','Maasai Mara'], price=2950, tags=['Child pricing','Rhinos','Boat ride'],
      summary='Short drives, swimming pools and wildlife that thrills all ages: baby elephants and giraffes in Nairobi, rhinos in Ol Pejeta, a boat among hippos and the Mara.',
      stops=[('Day 1','Nairobi','Feed giraffes at the Giraffe Centre and watch orphaned elephants at the Sheldrick Wildlife Trust.','Family hotel in Karen or similar'),
             ('Days 2–3','Ol Pejeta','Rhinos, the Sweetwaters chimpanzee sanctuary and lion tracking in a conservancy under Mount Kenya.','Sweetwaters Serena Camp or similar'),
             ('Day 4','Lake Naivasha','A boat ride among hippos and a walking safari on Crescent Island among giraffe and zebra.','Lake Naivasha Sopa Resort or similar'),
             ('Days 5–7','Maasai Mara','Big cats, a Maasai village visit with a local host, and plenty of downtime by the pool.','Family tents at a Mara camp'),
             ('Day 8','Nairobi','Back to Nairobi, or fly to Diani for a beach extension.','')],
      parks=['Ol Pejeta and Laikipia','Maasai Mara National Reserve']),
 dict(id='bush-and-beach-kenya-safari', title='Kenya Bush & Beach', days=9, style='Beach', countries=['kenya'], img='tsavo-elephants', img_alt='Red-dusted elephants in Tsavo East National Park',
      route=['Diani','Tsavo East','Amboseli','Tsavo West','Diani'], price=2450, tags=['Coast pickup','Red elephants','Beach days'],
      summary='Our coast route from Diani: Tsavo\'s red elephants, Kilimanjaro over Amboseli, the springs of Tsavo West, then four nights back on the white sand.',
      stops=[('Days 1–2','Tsavo East','Pickup at your Diani or Mombasa hotel and inland to Tsavo East: red elephants, Mudanda Rock and the Galana River.','Voi Safari Lodge or similar'),
             ('Days 3–4','Amboseli','Elephant families beneath Kilimanjaro, with a full day and a bush picnic.','Kibo Safari Camp or similar'),
             ('Day 5','Tsavo West','Mzima Springs and the Shetani lava flow in Kenya\'s wildest park.','Kilaguni Serena Safari Lodge or similar'),
             ('Days 6–9','Diani Beach','Back to the coast: snorkelling at Kisite, colobus monkeys in the forest, and long beach days.','Beach hotel in Diani')],
      parks=['Tsavo East and Tsavo West','Amboseli National Park']),
 dict(id='east-africa-grand-safari', title='East Africa Grand Safari', days=13, style='Classic', countries=['kenya','tanzania'], img='hero-mara-crossing', img_alt='Wildebeest crossing the Mara River during the Great Migration',
      route=['Nairobi','Amboseli','Tarangire','Ngorongoro','Serengeti','Maasai Mara'], price=6400, tags=['Two countries','Migration','Crater'],
      summary='Two countries, the great parks and seamless border crossings: Amboseli, Tanzania\'s northern circuit and a road crossing from the Serengeti into the Maasai Mara at Isebania.',
      stops=[('Day 1','Nairobi','Arrival and a night in leafy Karen.','Boutique hotel in Karen or similar'),
             ('Days 2–3','Amboseli','Elephants beneath Kilimanjaro, then across the Namanga border into Tanzania.','Amboseli Sopa Lodge or similar'),
             ('Day 4','Tarangire','Baobabs and big elephant herds.','Tarangire Sopa Lodge or similar'),
             ('Days 5–6','Ngorongoro','The crater floor at dawn and a walk in the highlands.','Ngorongoro Sopa Lodge or similar'),
             ('Days 7–9','Serengeti','Three nights placed with the migration for your dates.','Tented camp in the Serengeti'),
             ('Days 10–12','Maasai Mara','Cross back into Kenya by road at the Sirari–Isebania border for three nights of big cats and, in season, river crossings.','Tented camp in the Mara'),
             ('Day 13','Nairobi','Drive back to Nairobi for your international departure.','')],
      parks=['Amboseli National Park','Ngorongoro Crater','Serengeti National Park','Maasai Mara National Reserve']),
 dict(id='kenya-honeymoon-safari', title='Romance in the Wild', days=10, style='Honeymoon', countries=['kenya'], img='balloon-safari', img_alt='Hot-air balloon over the plains at dawn',
      route=['Nairobi','Maasai Mara','Amboseli','Diani Beach'], price=5400, tags=['Balloon breakfast','Private dinners','Beach finale'],
      summary='A fly-in safari: light aircraft to the Mara for a balloon breakfast and sundowners on the plains, Kilimanjaro at sunrise in Amboseli, then a barefoot finale on Diani Beach.',
      stops=[('Days 1–4','Maasai Mara','Fly from Nairobi to the Mara. Game drives, a dawn hot-air balloon flight with champagne breakfast, and a private bush dinner.','Tented camp in a Mara conservancy'),
             ('Days 5–6','Amboseli','Fly to Amboseli via Wilson Airport for elephants and Kilimanjaro at sunrise.','Tortilis-style tented camp or similar'),
             ('Days 7–10','Diani Beach','Fly to Ukunda via Wilson Airport for four nights by the Indian Ocean: dhow sunset cruise, spa and snorkelling.','Boutique beach hotel in Diani')],
      parks=['Maasai Mara National Reserve','Amboseli National Park'], extra=['Hot-air balloon flight and domestic flights']),
 dict(id='ultimate-primate-safari', title='Ultimate Primate Safari', days=11, style='Adventure', countries=['uganda','rwanda'], img='kibale-chimpanzees', img_alt='Young chimpanzees in Kibale Forest',
      route=['Entebbe','Kibale','Queen Elizabeth','Bwindi','Volcanoes','Kigali'], price=5900, tags=['Four primates','Two countries','Tree-climbing lions'],
      summary='Kibale chimps, Bwindi gorillas, golden monkeys in the Virungas and a second gorilla family in Rwanda: two countries, four primate experiences.',
      stops=[('Day 1','Entebbe','Arrival on the shores of Lake Victoria.','Protea Hotel Entebbe or similar'),
             ('Days 2–3','Kibale Forest','Chimpanzee tracking and the Bigodi wetland walk.','Primate Lodge Kibale or similar'),
             ('Days 4–5','Queen Elizabeth','Kazinga Channel boat cruise and the tree-climbing lions of Ishasha.','Mweya Safari Lodge or similar'),
             ('Days 6–7','Bwindi','Gorilla trekking in Bwindi Impenetrable Forest.','Gorilla Mist Camp or similar'),
             ('Days 8–10','Volcanoes National Park','Cross into Rwanda for golden monkeys, a second gorilla trek and the hike to Dian Fossey\'s grave.','Mountain Gorilla View Lodge or similar'),
             ('Day 11','Kigali','Kigali Genocide Memorial and your flight home.','')],
      parks=['Kibale National Park','Queen Elizabeth National Park','Bwindi Impenetrable National Park','Volcanoes National Park'],
      extra=['Two gorilla permits (Uganda and Rwanda), chimpanzee and golden monkey permits']),
 dict(id='tanzania-safari-and-zanzibar', title='Tanzania Safari & Zanzibar', days=10, style='Beach', countries=['tanzania'], img='zanzibar-stone-town', img_alt='Narrow street in Stone Town, Zanzibar',
      route=['Arusha','Tarangire','Serengeti','Ngorongoro','Zanzibar'], price=4100, tags=['Northern circuit','Stone Town','Beach'],
      summary='Six days on the northern circuit, then fly to Zanzibar for Stone Town\'s alleys, a spice farm and Indian Ocean beaches.',
      stops=[('Day 1','Tarangire','Pickup in Arusha and into Tarangire for elephants and baobabs.','Tarangire Sopa Lodge or similar'),
             ('Days 2–4','Serengeti','Three nights in the central Serengeti, known for lion, leopard and cheetah.','Serengeti Sopa Lodge or similar'),
             ('Day 5','Ngorongoro','The crater floor at dawn.','Ngorongoro Sopa Lodge or similar'),
             ('Day 6','Stone Town','Fly from Arusha to Zanzibar for a guided walk through Stone Town.','Boutique hotel in Stone Town'),
             ('Days 7–10','Zanzibar beaches','A spice farm tour, then the beaches of the east coast before your flight home.','Beach resort on the east coast')],
      parks=['Tarangire National Park','Serengeti National Park','Ngorongoro Crater','Zanzibar'], extra=['Domestic flight Arusha to Zanzibar']),
]
TRIP = {t['id']: t for t in TRIPS}
PARKS = {p[0]: (k,) + p for k, c in COUNTRIES.items() for p in c['parks']}

def lowest(t):
    return t['price']

def dur_band(d):
    return 's' if d <= 7 else ('m' if d <= 10 else 'l')

def cname(t):
    return ' & '.join(COUNTRIES[k]['name'] for k in t['countries'])



# ---------------------------------------------------------------- detailed itinerary content
LODGES = {
 'Amboseli Sopa Lodge': 'Cottage-style lodge near Amboseli\'s Kimana side, with a pool, gardens and views towards Kilimanjaro.',
 'Sarova Lion Hill': 'Lodge on the hillside above Lake Nakuru, inside the park, with a pool and wide views of the lake.',
 'Ol-Moran Tented Camp': 'Tented camp in the Maasai Mara with en-suite canvas rooms, a short drive from the main game areas.',
 'Arusha Coffee Lodge': 'Plantation-house rooms set in a working coffee estate on the edge of Arusha.',
 'Tarangire Sopa Lodge': 'Lodge inside Tarangire National Park with a pool and views over baobab country.',
 'Ngorongoro Sopa Lodge': 'Lodge on the eastern crater rim with views straight into the caldera and its own road down to the floor.',
 'Serengeti Sopa Lodge': 'Lodge in the central Serengeti hills with a pool and long views over the plains.',
 'Mobile tented camp': 'A comfortable tented camp that moves with the seasons to stay close to the migration herds.',
 'Protea Hotel Entebbe': 'Lakeside hotel on the shore of Lake Victoria, a few minutes from Entebbe airport.',
 'Primate Lodge Kibale': 'Lodge and tented rooms inside Kibale Forest, next to the chimpanzee tracking trailhead.',
 'Mweya Safari Lodge': 'Lodge on the Mweya peninsula above the Kazinga Channel, with elephants and hippos below the terrace.',
 'Gorilla Mist Camp': 'Tented camp at Buhoma on the edge of Bwindi, close to the gorilla trekking start point.',
 'Mountain Gorilla View Lodge': 'Stone cottages with fireplaces near Kinigi, looking out at the Virunga volcanoes.',
 'Sweetwaters Serena Camp': 'Tented camp in Ol Pejeta Conservancy overlooking a floodlit waterhole.',
 'Lake Naivasha Sopa Resort': 'Cottages on the lakeshore, where hippos graze the lawns after dark.',
 'Voi Safari Lodge': 'Lodge built into a rock ridge in Tsavo East, above a busy waterhole.',
 'Kibo Safari Camp': 'Tented camp near Amboseli with views of Kilimanjaro from the grounds.',
 'Kilaguni Serena Safari Lodge': 'Lodge in Tsavo West overlooking a waterhole, with Kilimanjaro on the horizon on clear days.',
}

B, BL, BLD, LD, D, BD = 'Breakfast', 'Breakfast, lunch', 'Breakfast, lunch, dinner', 'Lunch, dinner', 'Dinner', 'Breakfast, dinner'

DETAIL = {
 'classic-kenya-safari': dict(start='Nairobi', end='Nairobi', best='July to October for the Great Migration; January to February for dry weather and fewer vehicles.', level='Mid-range lodges and tented camps',
   overview=['Our most requested Kenya route links three very different parks in one week. Amboseli gives you elephant families walking beneath Kilimanjaro, Lake Nakuru adds rhinos on the floor of the Great Rift Valley, and three nights in the Maasai Mara give you real time with lions, cheetahs and leopards.',
             'Everything runs in a private 4x4 with a pop-up roof and your own driver-guide, so the day moves at your pace. It works as a first safari, and it extends easily to the beach at Diani or across the border to Tanzania.'],
   highlights=['Elephant herds with Kilimanjaro behind them in Amboseli', 'Black and white rhino at Lake Nakuru', 'The Great Rift Valley viewpoint on the escarpment', 'Three nights and a full picnic day in the Maasai Mara', 'Great Migration river crossings from about July to October', 'Optional dawn hot-air balloon flight over the Mara'],
   days=[('Nairobi to Amboseli','Pickup from your Nairobi hotel or the airport at 7:00am and drive south through Maasai country, arriving in time for lunch. Afternoon game drive around Observation Hill and the swamps, where Kilimanjaro often clears at dusk.','About 4 to 5 hours, 240 km',LD,'Amboseli Sopa Lodge'),
         ('Full day in Amboseli','Set out early, when the mountain is clearest. A full day in the park with a picnic lunch: elephant families moving between the swamps, buffalo and hippo in Enkongo Narok, and lion and cheetah on the open plains. An optional visit to a Maasai village can be added in the afternoon.','Game drives all day',BLD,'Amboseli Sopa Lodge'),
         ('Amboseli to Lake Nakuru','A long travel day north via Nairobi and down the escarpment into the Great Rift Valley, with a stop at the viewpoint. Afternoon game drive at Lake Nakuru for rhino, Rothschild\'s giraffe, buffalo and lakeshore birds.','About 7 hours, 420 km',BLD,'Sarova Lion Hill'),
         ('Lake Nakuru to the Maasai Mara','Sunrise at Baboon Cliff above the lake, then west through Narok to the Maasai Mara. Lunch at camp and a first afternoon game drive on the plains.','About 5 to 6 hours, 300 km',BLD,'Ol-Moran Tented Camp'),
         ('Full day in the Maasai Mara','A full day out with a picnic lunch, working towards the Mara River. Lion prides, cheetah on the open grass, leopard in the riverine trees and, from about July to October, the migration herds gathering at the crossings.','Game drives all day',BLD,'Ol-Moran Tented Camp'),
         ('Maasai Mara','Morning and afternoon game drives, with a slow lunch and time at camp in between. Optional dawn balloon flight with a champagne bush breakfast, booked in advance.','Game drives',BLD,'Ol-Moran Tented Camp'),
         ('Maasai Mara to Nairobi','A last early game drive, breakfast, then the road back to Nairobi, arriving mid-afternoon for an evening flight or a connection to Diani.','About 5 to 6 hours',BL,'')],
   notes=['Day 3 is a long road day. We can break it with a night at Lake Naivasha, which makes this an 8-day safari.', 'Maasai Mara reserve fees are higher from July to December; your quote shows the rate for your dates.', 'Roads into the Mara are rough in places. A soft bag is easier to pack in the vehicle than a hard suitcase.', 'Flying back from the Mara to Nairobi (about 45 minutes) saves day 7\'s drive.']),

 'serengeti-migration-safari': dict(start='Kilimanjaro International Airport', end='Arusha', best='July to October in the northern Serengeti for river crossings; December to March in the south for the calving season.', level='Mid-range lodges and a seasonal mobile camp',
   overview=['This is Tanzania\'s northern circuit built around the Great Migration, driven all the way in a 4x4 with a pop-up roof. After Tarangire\'s elephants you spend four nights in the Serengeti: two in the central Seronera valley for big cats, and two in a mobile camp placed wherever the herds are for your dates, then finish with a dawn morning on the floor of the Ngorongoro Crater on the way back to Arusha.',
             'From July to October that means the Mara River in the north and its crossings. From December to March it means the short-grass plains around Ndutu, where hundreds of thousands of wildebeest calves are born and the predators follow.'],
   highlights=['Two nights in a mobile camp placed with the migration', 'A dawn game drive on the Ngorongoro Crater floor', 'Big cats around Seronera in the central Serengeti', 'Tarangire\'s elephant herds and baobabs', 'Olduvai Gorge on the road into the Serengeti', 'The whole circuit by road, with no internal flights'],
   days=[('Arrival in Arusha','Meet your guide at Kilimanjaro International Airport and transfer to Arusha. Trip briefing over dinner.','About 1 hour',D,'Arusha Coffee Lodge'),
         ('Arusha to Tarangire','Drive to Tarangire for a full afternoon along the Tarangire River: elephant herds, giant baobabs, lion, and some of the richest birdlife in Tanzania.','About 2.5 hours, 120 km',BLD,'Tarangire Sopa Lodge'),
         ('Tarangire to the Serengeti','Climb into the crater highlands via Karatu, past Olduvai Gorge, where some of the earliest human fossils were found, and enter the Serengeti at Naabi Hill. Game drive on the way to the central Serengeti.','About 7 hours with game viewing',BLD,'Serengeti Sopa Lodge'),
         ('Central Serengeti','A full day around the Seronera river valley and the granite kopjes, known for leopard in the sausage trees, lion prides and cheetah on the plains.','Game drives all day',BLD,'Serengeti Sopa Lodge'),
         ('To the migration','Drive north towards the Mara River (July to October) or south to the Ndutu plains (December to March), game viewing all the way, to your mobile camp.','About 4 to 5 hours with game viewing',BLD,'Mobile tented camp'),
         ('With the herds','A full day with the migration: river crossings in the north, or calving and the predators that follow in the south. Optional dawn balloon flight.','Game drives all day',BLD,'Mobile tented camp'),
         ('Back to the crater rim','Leave the herds after breakfast and drive back across the plains, game viewing on the way, to the rim of the Ngorongoro Crater. From Ndutu this is a short drive; from the north it is a full day.','About 2 hours from Ndutu, 7 to 8 hours from the north',BLD,'Ngorongoro Sopa Lodge'),
         ('Ngorongoro Crater and Arusha','Descend at first light for a game drive on the crater floor: lion, buffalo, hyena, flamingos on Lake Magadi and, with luck, black rhino. Picnic lunch by the hippo pool, then the drive back to Arusha or Kilimanjaro Airport for an evening flight.','Crater drive, then about 4 hours by road',BL,'')],
   notes=['The whole trip runs by road in a 4x4 safari vehicle; no internal flights.', 'Time on the Ngorongoro Crater floor is limited to about six hours per visit.', 'From April to May the long rains close some mobile camps; we adjust the route for those months.', 'Serengeti park and concession fees, Ngorongoro fees and the crater vehicle fee are included.']),

 'uganda-gorillas-chimpanzees-safari': dict(start='Entebbe', end='Entebbe', best='June to September and December to February, when forest trails are drier.', level='Mid-range lodges and forest camps',
   overview=['Uganda\'s classic primate circuit, with time on the savanna in between. You track chimpanzees in Kibale, cruise the Kazinga Channel among hippos and elephants, search the fig trees of Ishasha for lions, and spend an hour with a mountain gorilla family in Bwindi.',
             'Distances are long, so the route is paced with two-night stays and short drives on activity days. Permits are booked months ahead and included in the price.'],
   highlights=['One hour with a mountain gorilla family in Bwindi', 'Chimpanzee tracking in Kibale Forest', 'Kazinga Channel boat cruise among hippos and elephants', 'Tree-climbing lions in the Ishasha sector', 'Bigodi wetland walk for primates and birds', 'Crossing the Equator'],
   days=[('Arrival in Entebbe','Airport pickup and a short transfer to your hotel on Lake Victoria. Optional evening at the Entebbe Botanical Gardens.','About 15 minutes',D,'Protea Hotel Entebbe'),
         ('Entebbe to Kibale','Drive west through farmland, tea estates and crater lakes via Fort Portal to Kibale Forest.','About 6 hours, 320 km',BLD,'Primate Lodge Kibale'),
         ('Chimpanzee tracking','Briefing at Kanyanchu at 8:00am, then up to a few hours tracking a habituated chimpanzee community through the forest. In the afternoon, walk the Bigodi Wetland Sanctuary for red colobus, mangabeys and the great blue turaco.','Activities on foot',BLD,'Primate Lodge Kibale'),
         ('Kibale to Queen Elizabeth','Drive south, crossing the Equator, to Queen Elizabeth National Park. Afternoon boat cruise of about two hours on the Kazinga Channel among hippos, buffalo, elephants and pelicans.','About 3 hours, 150 km',BLD,'Mweya Safari Lodge'),
         ('Kasenyi plains and Ishasha','Early game drive on the Kasenyi plains for lion and Uganda kob, then south to the Ishasha sector to look for lions resting in the fig trees. Continue to Buhoma on the edge of Bwindi.','About 5 hours with game viewing',BLD,'Gorilla Mist Camp'),
         ('Gorilla trekking in Bwindi','Briefing at the park office at 7:30am, then trek with rangers to your assigned gorilla family. Treks take from one to several hours; once you find the family you spend one hour with them. Packed lunch.','Trek on foot',BLD,'Gorilla Mist Camp'),
         ('Bwindi community day','A slower day: a guided walk with the Batwa community, the forest\'s first people, or the waterfall trail near Buhoma.','On foot',BLD,'Gorilla Mist Camp'),
         ('Return to Entebbe','Drive back to Entebbe for your evening flight, or take a scheduled flight from Kihihi airstrip to save the road day.','About 9 to 10 hours, or 1.5 hours by air',BL,'')],
   notes=['Gorilla trekking is open to ages 15 and over; chimpanzee tracking to ages 12 and over.', 'Porters are available at the trailheads for about US$15 to US$20 and are worth it on steep trails.', 'Bring long sleeves, gardening gloves and waterproof boots for the forest.', 'Uganda\'s gorilla permit is US$800 in 2026; any 2027 change is passed on at cost.']),

 'rwanda-gorilla-express': dict(start='Kigali', end='Kigali', best='June to September and December to February; gorillas can be trekked all year.', level='Mid-range lodge with volcano views',
   overview=['A short, well-paced trip for travellers who want the gorillas without a long road journey. Volcanoes National Park is about two and a half hours from Kigali, so you can fly in, trek, and fly out again in four days.',
             'Besides the gorilla trek, you track golden monkeys in the bamboo forest, visit the Twin Lakes and spend time at the Kigali Genocide Memorial, which helps explain modern Rwanda.'],
   highlights=['One hour with a mountain gorilla family', 'Golden monkey tracking in the bamboo', 'Kigali Genocide Memorial', 'The Twin Lakes of Burera and Ruhondo', 'Volcano views from your lodge'],
   days=[('Kigali to the Volcanoes','Airport pickup and a guided visit to the Kigali Genocide Memorial, then north through terraced hills to the Virunga foothills.','About 2.5 hours, 110 km',LD,'Mountain Gorilla View Lodge'),
         ('Gorilla trekking','Report to Kinigi park headquarters at 7:00am for a welcome dance and briefing, then trek with rangers to your assigned gorilla family for one hour with them. Treks take from one to several hours.','Trek on foot',BLD,'Mountain Gorilla View Lodge'),
         ('Golden monkeys and the Twin Lakes','Track a troop of golden monkeys in the bamboo forest, then spend the afternoon at the Twin Lakes of Burera and Ruhondo, or visit the Musanze caves.','Short drives and walks',BLD,'Mountain Gorilla View Lodge'),
         ('Return to Kigali','Drive back to Kigali. Time for Kimironko market or the Inema Arts Center before your flight.','About 2.5 hours',BL,'')],
   notes=['Gorilla permits are limited to eight visitors per family per day; book three to six months ahead for June to October.', 'Gorilla trekking is open to ages 15 and over.', 'The US$1,500 gorilla permit and the golden monkey permit are included.', 'Add a second gorilla trek or Nyungwe\'s chimpanzees to make it 6 or 7 days.']),

 'family-kenya-safari': dict(start='Nairobi', end='Nairobi or Diani', best='July to October and December to February, which match most school holidays.', level='Family-friendly lodges with pools and family tents',
   overview=['A Kenya safari paced for children: shorter drives, lodges with pools, and wildlife moments that work for every age. It starts gently in Nairobi with giraffes and orphaned elephants, then moves to Ol Pejeta\'s rhinos, a boat among Naivasha\'s hippos and three nights in the Maasai Mara.',
             'Children aged 13 and under pay 50% to 70% of the adult price, and we choose camps that welcome younger guests.'],
   highlights=['Feeding giraffes at the Giraffe Centre in Nairobi', 'Orphaned elephants at the Sheldrick Wildlife Trust', 'Rhinos and chimpanzees at Ol Pejeta', 'A boat ride among hippos on Lake Naivasha', 'Three nights in the Maasai Mara', 'A visit to a Maasai village with a local host'],
   days=[('Nairobi','Morning arrival. Visit the Sheldrick Wildlife Trust for the late-morning elephant feeding, then feed Rothschild\'s giraffes at the Giraffe Centre.','Short city drives',LD,'Family hotel in Karen'),
         ('Nairobi to Ol Pejeta','North past Mount Kenya to Ol Pejeta Conservancy. Afternoon game drive and a visit to the Sweetwaters Chimpanzee Sanctuary.','About 4 hours, 220 km',BLD,'Sweetwaters Serena Camp'),
         ('Ol Pejeta','Morning game drive for rhino, lion and elephant, and a visit to the enclosure where the last two northern white rhinos live. Afternoon by the pool.','Game drives',BLD,'Sweetwaters Serena Camp'),
         ('Ol Pejeta to Lake Naivasha','Drive down into the Rift Valley to Lake Naivasha. Afternoon boat ride among hippos and fish eagles, and a walk among giraffe and zebra on Crescent Island.','About 3.5 hours, 200 km',BLD,'Lake Naivasha Sopa Resort'),
         ('Lake Naivasha to the Maasai Mara','On to the Maasai Mara, arriving for lunch, then an afternoon game drive.','About 5 hours, 250 km',BLD,'Family tents at a Mara camp'),
         ('Full day in the Maasai Mara','A full day of game viewing with a bush picnic, at a pace that suits the children.','Game drives',BLD,'Family tents at a Mara camp'),
         ('Maasai Mara','Morning game drive, then a visit to a Maasai village with a local host. Afternoon by the pool.','Game drive and visit',BLD,'Family tents at a Mara camp'),
         ('Maasai Mara to Nairobi or Diani','Drive or fly back to Nairobi, or fly on to Diani for a beach extension.','About 5 hours by road, or 45 minutes by air',BL,'')],
   notes=['Children aged 13 and under pay 70% of the adult price in their own room, or 50% sharing with adults.', 'Some camps set minimum ages for walking safaris; we choose camps that welcome families.', 'Long drives are broken with stops; ask us about flying into the Mara to shorten them.', 'Family rooms and connecting tents are limited in peak season, so book early.']),

 'bush-and-beach-kenya-safari': dict(start='Diani or Mombasa', end='Diani', best='Year-round; July to October and January to March are driest.', level='Classic safari lodges and a Diani beach hotel',
   overview=['Our coast route, starting and ending at Diani on Kenya\'s south coast. Five days in Kenya\'s southern parks take in Tsavo East\'s red elephants, Amboseli\'s Kilimanjaro views and Tsavo West\'s springs and lava flows, then you finish with four nights on the beach.',
             'It is ideal if you are already on holiday at the coast, or want a safari and a beach week without any internal flights.'],
   highlights=['Pickup from your hotel in Diani or Mombasa', 'Red-dusted elephants in Tsavo East', 'Kilimanjaro views over Amboseli', 'Mzima Springs and its underwater hippo viewing', 'A dhow trip to Kisite Marine Park', 'Four nights on Diani Beach'],
   days=[('Diani to Tsavo East','Pickup at 6:30am and inland to Tsavo East, arriving for lunch. Afternoon game drive among red elephants on the open plains.','About 4 hours, 220 km',LD,'Voi Safari Lodge'),
         ('Full day in Tsavo East','A long day out to Mudanda Rock, the Galana River and Lugard Falls, with a picnic lunch.','Game drives all day',BLD,'Voi Safari Lodge'),
         ('Tsavo East to Amboseli','Morning drive to Amboseli for an afternoon game drive at the foot of Kilimanjaro.','About 5 hours',BLD,'Kibo Safari Camp'),
         ('Full day in Amboseli','A full day with Amboseli\'s elephant families, the swamps and Observation Hill, with a bush picnic.','Game drives all day',BLD,'Kibo Safari Camp'),
         ('Amboseli to Tsavo West','A short drive to Tsavo West. Afternoon at Mzima Springs, where you can watch hippos from an underwater chamber, and the Shetani lava flow.','About 2.5 hours',BLD,'Kilaguni Serena Safari Lodge'),
         ('Tsavo West to Diani','A morning game drive out of the park, then back to the coast for the afternoon on the beach.','About 5 hours',BD,'Beach hotel in Diani'),
         ('Kisite Marine Park','A day trip by dhow from Shimoni to Kisite-Mpunguti Marine Park for snorkelling, dolphins and a seafood lunch on Wasini Island.','About 1.5 hours to Shimoni',BD,'Beach hotel in Diani'),
         ('Diani Beach','A free day. Optional visit to Colobus Conservation, a kitesurf lesson or a spa afternoon.','Free day',BD,'Beach hotel in Diani'),
         ('Departure','Transfer to Ukunda airstrip or Mombasa airport for your flight home.','About 20 minutes to Ukunda, 1.5 hours to Mombasa',B,'')],
   notes=['No internal flights: the whole trip runs by road from the coast.', 'Already staying in Diani? Do days 1 to 6 as a 6-day safari from your hotel.', 'Kisite trips depend on tides and sea conditions; we keep the day flexible.', 'Choose any Diani hotel for the beach nights and we will price it in.']),

 'east-africa-grand-safari': dict(start='Nairobi', end='Nairobi', best='July to October, when both the Serengeti and the Maasai Mara are at their best.', level='Mid-range lodges and tented camps',
   overview=['Two countries and the most famous parks in East Africa in thirteen days. You start under Kilimanjaro in Amboseli, cross into Tanzania at Namanga for Tarangire, the Ngorongoro Crater and three nights in the Serengeti, then cross back into Kenya by road at Isebania to finish in the Maasai Mara, on the Kenyan side of the same ecosystem.',
             'There are no internal flights: we handle both border crossings, the vehicle change and the permits, so it feels like one seamless journey.'],
   highlights=['Kenya and Tanzania in one trip', 'Elephants under Kilimanjaro in Amboseli', 'The Ngorongoro Crater floor at dawn', 'Three nights in the Serengeti', 'Overland from the Serengeti to the Mara via Isebania', 'Three nights in the Maasai Mara', 'Both sides of the Serengeti–Mara ecosystem'],
   days=[('Arrival in Nairobi','Airport pickup and a quiet evening in leafy Karen.','About 45 minutes',D,'Boutique hotel in Karen'),
         ('Nairobi to Amboseli','South to Amboseli for an afternoon game drive with Kilimanjaro behind the herds.','About 4 to 5 hours',BLD,'Amboseli Sopa Lodge'),
         ('Amboseli to Arusha','Morning game drive, then cross the border at Namanga and continue to Arusha.','About 4 hours including the border',BLD,'Arusha Coffee Lodge'),
         ('Tarangire','Full day in Tarangire among baobabs and elephant herds.','About 2.5 hours, then game drives',BLD,'Tarangire Sopa Lodge'),
         ('Ngorongoro highlands','Up to the crater highlands with an afternoon walk or a visit to a coffee farm near Karatu.','About 3 hours',BLD,'Ngorongoro Sopa Lodge'),
         ('Ngorongoro Crater','Descend at first light for a game drive on the crater floor, with a picnic by the hippo pool.','Game drive',BLD,'Ngorongoro Sopa Lodge'),
         ('Ngorongoro to the Serengeti','Past Olduvai Gorge into the Serengeti, game viewing on the way to camp.','About 5 hours with game viewing',BLD,'Tented camp in the Serengeti'),
         ('Central Serengeti','A full day around Seronera, with an optional dawn balloon flight.','Game drives all day',BLD,'Tented camp in the Serengeti'),
         ('Northern Serengeti','Game drive north towards the Mara River, placed with the migration for your dates.','About 4 to 5 hours with game viewing',BLD,'Tented camp in the northern Serengeti'),
         ('Serengeti to the Maasai Mara','Leave early and exit the park towards Mugumu and Tarime, then cross into Kenya at the Sirari–Isebania border. Your Kenyan guide and vehicle meet you on the far side for the drive via Kehancha and Lolgorien into the Mara Triangle.','A long day, about 9 to 10 hours including the border',BLD,'Tented camp in the Mara'),
         ('Maasai Mara','A full day of game drives with a bush picnic.','Game drives all day',BLD,'Tented camp in the Mara'),
         ('Maasai Mara','Morning and afternoon drives, and river crossings in season.','Game drives',BLD,'Tented camp in the Mara'),
         ('Maasai Mara to Nairobi','A last early game drive, then the road back to Nairobi via Narok, arriving mid-afternoon for an evening flight.','About 5 to 6 hours',BL,'')],
   notes=['You need a Tanzania visa and a Kenya eTA; the Kenya eTA covers re-entry.', 'At Isebania you change from a Tanzanian to a Kenyan vehicle and guide; we arrange the handover and border paperwork.', 'In the green season we can reverse the route to follow the herds.', 'Park fees in both countries are included.']),

 'kenya-honeymoon-safari': dict(start='Nairobi', end='Diani', best='January to March and July to October; avoid April and May, when some beach hotels close.', level='Intimate conservancy camps and a boutique beach hotel',
   overview=['A slower, more romantic Kenya trip built around private moments. You fly into the Maasai Mara for four nights in a conservancy camp, with a dawn balloon flight and a private dinner in the bush, then watch the sun rise over Kilimanjaro in Amboseli.',
             'The last four nights are on Diani Beach on the Indian Ocean, with a dhow sunset cruise and a day out on the reef. This is a fly-in safari: scheduled light aircraft from Wilson Airport replace the long drives, and we can quote a road version if you prefer.'],
   highlights=['Four nights in a Maasai Mara conservancy camp', 'Dawn hot-air balloon flight with champagne breakfast', 'A private dinner in the bush', 'Sunrise over Kilimanjaro in Amboseli', 'Dhow sunset cruise on the Indian Ocean', 'Four nights on Diani Beach'],
   days=[('Fly to the Maasai Mara','A short flight from Nairobi\'s Wilson Airport to the Mara, and your first afternoon game drive.','About 45 minutes by air',LD,'Tented camp in a Mara conservancy'),
         ('Maasai Mara','Morning and afternoon drives in the conservancy, where vehicle numbers are limited, with sundowners on the plains.','Game drives',BLD,'Tented camp in a Mara conservancy'),
         ('Balloon over the Mara','A dawn hot-air balloon flight followed by a champagne breakfast in the bush. Evening private dinner under the stars.','Balloon flight and game drive',BLD,'Tented camp in a Mara conservancy'),
         ('Walking with the Maasai','A guided walk with a Maasai guide, learning tracks and plants, and a final evening drive.','Walk and game drive',BLD,'Tented camp in a Mara conservancy'),
         ('Fly to Amboseli','Fly to Amboseli, connecting through Nairobi, for an afternoon drive.','About 2 hours by air',BLD,'Tented camp in Amboseli'),
         ('Amboseli','Sunrise over Kilimanjaro, then elephants in the swamps and the view from Observation Hill.','Game drives',BLD,'Tented camp in Amboseli'),
         ('Fly to Diani','Fly to Ukunda airstrip in Diani, connecting through Wilson Airport, and check in by the sea.','About 2 to 3 hours by air with the connection',BD,'Boutique beach hotel in Diani'),
         ('Diani Beach','A free beach day, then a sunset cruise on a traditional dhow.','Free day',BD,'Boutique beach hotel in Diani'),
         ('Kisite Marine Park','Snorkelling and dolphins at Kisite-Mpunguti, with a seafood lunch on Wasini Island.','About 1.5 hours to Shimoni',BD,'Boutique beach hotel in Diani'),
         ('Departure','Transfer to Ukunda or Mombasa for your flight home.','About 20 minutes',B,'')],
   notes=['Let us know it is your honeymoon: many camps add a special touch.', 'Balloon flights are weather dependent and should be booked well ahead.', 'Light aircraft allow about 15 kg of luggage per person in soft bags.', 'Domestic flights and the balloon flight are included.']),

 'ultimate-primate-safari': dict(start='Entebbe', end='Kigali', best='June to September and December to February.', level='Mid-range forest lodges',
   overview=['The fullest primate journey in East Africa. In Uganda you track chimpanzees in Kibale, look for tree-climbing lions in Queen Elizabeth and trek to the gorillas of Bwindi. Then you cross into Rwanda for golden monkeys, a second gorilla family in Volcanoes National Park and the hike to Dian Fossey\'s grave.',
             'Two different gorilla treks in two countries make a remarkable contrast, and the route ends in Kigali for an easy flight home.'],
   highlights=['Two gorilla treks, in Uganda and in Rwanda', 'Chimpanzee tracking in Kibale', 'Golden monkeys in the bamboo forest', 'Tree-climbing lions in Ishasha', 'Kazinga Channel boat cruise', 'The hike to Dian Fossey\'s grave'],
   days=[('Arrival in Entebbe','Airport pickup and a night on Lake Victoria.','About 15 minutes',D,'Protea Hotel Entebbe'),
         ('Entebbe to Kibale','West via Fort Portal to Kibale Forest.','About 6 hours, 320 km',BLD,'Primate Lodge Kibale'),
         ('Chimpanzee tracking','Morning chimpanzee tracking, afternoon Bigodi wetland walk.','Activities on foot',BLD,'Primate Lodge Kibale'),
         ('Kibale to Queen Elizabeth','Cross the Equator to Queen Elizabeth for an afternoon Kazinga Channel cruise.','About 3 hours',BLD,'Mweya Safari Lodge'),
         ('Ishasha to Bwindi','Kasenyi plains at dawn, then the tree-climbing lions of Ishasha, and on to Bwindi.','About 5 hours with game viewing',BLD,'Gorilla Mist Camp'),
         ('Gorilla trekking in Bwindi','Trek to a habituated gorilla family for one hour with them.','Trek on foot',BLD,'Gorilla Mist Camp'),
         ('Bwindi to Rwanda','Cross into Rwanda at Cyanika and continue to the Volcanoes area.','About 5 to 6 hours including the border',BLD,'Mountain Gorilla View Lodge'),
         ('Golden monkeys','Golden monkey tracking in the morning, Twin Lakes in the afternoon.','Short walks',BLD,'Mountain Gorilla View Lodge'),
         ('Gorilla trekking in Volcanoes','A second gorilla trek, with a different family in a different forest.','Trek on foot',BLD,'Mountain Gorilla View Lodge'),
         ('Dian Fossey hike','Hike to Dian Fossey\'s grave and the site of her Karisoke research camp on the slopes of Mount Bisoke.','Hike on foot',BLD,'Mountain Gorilla View Lodge'),
         ('Kigali and departure','Drive to Kigali, visit the Genocide Memorial and continue to the airport.','About 2.5 hours',BL,'')],
   notes=['Two gorilla permits (US$800 in Uganda, US$1,500 in Rwanda), chimpanzee and golden monkey permits are included.', 'Gorilla trekking is open to ages 15 and over.', 'Uganda and Rwanda are both covered by the East Africa Tourist Visa.', 'Pack waterproofs, gloves and boots: the forests are wet all year.']),

 'tanzania-safari-and-zanzibar': dict(start='Arusha', end='Zanzibar', best='June to October, and January to February.', level='Mid-range lodges and beach resorts',
   overview=['Six days on Tanzania\'s northern circuit followed by four on Zanzibar. You see Tarangire\'s elephants, spend three nights in the central Serengeti and descend into the Ngorongoro Crater, then fly to the island for Stone Town\'s history, a spice farm and the beaches of the east coast.',
             'It is the classic Tanzania combination and works well for a first visit or a honeymoon.'],
   highlights=['Three nights in the central Serengeti', 'The Ngorongoro Crater floor at dawn', 'Tarangire\'s elephants and baobabs', 'A guided walk through Stone Town', 'A spice farm tour', 'Indian Ocean beaches on Zanzibar\'s east coast'],
   days=[('Arusha to Tarangire','Pickup in Arusha and into Tarangire for a game drive among elephants and baobabs.','About 2.5 hours',LD,'Tarangire Sopa Lodge'),
         ('Tarangire to the Serengeti','Over the crater highlands and past Olduvai Gorge into the Serengeti.','About 6 hours with game viewing',BLD,'Serengeti Sopa Lodge'),
         ('Serengeti','A full day around Seronera for lion, leopard and cheetah.','Game drives all day',BLD,'Serengeti Sopa Lodge'),
         ('Serengeti','Another full day, following where the guide has heard the action is.','Game drives all day',BLD,'Serengeti Sopa Lodge'),
         ('Serengeti to Ngorongoro','A morning game drive out of the park and up to the crater rim for sunset.','About 4 hours',BLD,'Ngorongoro Sopa Lodge'),
         ('Ngorongoro Crater and fly to Zanzibar','Descend at dawn for a morning on the crater floor, then fly from Arusha to Zanzibar.','Game drive, then about 1 hour by air',BD,'Boutique hotel in Stone Town'),
         ('Stone Town and spice farm','A guided walk through Stone Town\'s alleys and markets, a spice farm tour, then on to the east coast.','About 1.5 hours to the coast',BD,'Beach resort on the east coast'),
         ('Zanzibar beaches','A free day on the beach.','Free day',BD,'Beach resort on the east coast'),
         ('Zanzibar beaches','Optional snorkelling trip to Mnemba Atoll.','Free day',BD,'Beach resort on the east coast'),
         ('Departure','Transfer to Zanzibar airport for your flight home.','About 1.5 hours',B,'')],
   notes=['Zanzibar has many direct international flights, so you can fly home straight from the island.', 'Tanzania park, concession and crater fees are included.', 'Dress modestly in Stone Town, covering shoulders and knees.', 'From March to May the long rains affect both the parks and the coast.']),
}
# ---- v8: named camps for every night and richer day-by-day
LODGES.update({
 'Ang\'ata Migration Camp': 'A mid-range seasonal tented camp that moves with the herds: at Ndutu in the southern Serengeti from December to March, and at Bologonja in the north from July to October. Proper beds, en-suite bucket showers and solar lighting.',
 'Karen Blixen Coffee Garden & Cottages': 'Garden cottages in leafy Karen, next to the Karen Blixen Museum, with a well-known restaurant and an easy run to the Giraffe Centre and Sheldrick Trust.',
 'Mara Sopa Lodge': 'Lodge on the Ololaimutiek hillside near the Oloolaimutia gate, with a pool, family rooms and quick access to the reserve.',
 'Baobab Beach Resort & Spa': 'Resort on the clifftop at the south end of Diani Beach, with several pools, a spa and steps down to the sand.',
 'Mara Serena Safari Lodge': 'Lodge on a hilltop in the Mara Triangle above the Mara River, the closest of our Mara lodges to the Isebania road and to the main river crossing points.',
 'Porini Lion Camp': 'A small eco tented camp in the Olare Motorogi Conservancy on the edge of the Mara, with only a handful of vehicles in the conservancy, night drives and guided walks.',
 'Porini Amboseli Camp': 'Nine tents in the private Selenkay Conservancy north of Amboseli, with Maasai guides, walking safaris and night drives as well as game drives in the park.',
 'The Sands at Nomad': 'A boutique beach hotel set in coastal forest on Diani Beach, with a pool, a spa and one of the coast\'s best seafood restaurants.',
 'Emerson Spice Hotel': 'A restored merchant\'s house in the heart of Stone Town, with antique-filled rooms and a rooftop tea house looking over the old town.',
 'Breezes Beach Club & Spa': 'Beach resort at Bwejuu on Zanzibar\'s east coast, on a long white-sand beach with a spa, pools and a dive centre.',
})

STOP_LODGES = {
 'classic-kenya-safari': ['Amboseli Sopa Lodge','Sarova Lion Hill','Ol-Moran Tented Camp',''],
 'serengeti-migration-safari': ['Arusha Coffee Lodge','Tarangire Sopa Lodge','Serengeti Sopa Lodge, then Ang\'ata Migration Camp','Ngorongoro Sopa Lodge',''],
 'uganda-gorillas-chimpanzees-safari': ['Protea Hotel Entebbe','Primate Lodge Kibale','Mweya Safari Lodge','Gorilla Mist Camp',''],
 'rwanda-gorilla-express': ['Mountain Gorilla View Lodge','Mountain Gorilla View Lodge','Mountain Gorilla View Lodge',''],
 'family-kenya-safari': ['Karen Blixen Coffee Garden & Cottages','Sweetwaters Serena Camp','Lake Naivasha Sopa Resort','Mara Sopa Lodge',''],
 'bush-and-beach-kenya-safari': ['Voi Safari Lodge','Kibo Safari Camp','Kilaguni Serena Safari Lodge','Baobab Beach Resort & Spa'],
 'east-africa-grand-safari': ['Karen Blixen Coffee Garden & Cottages','Amboseli Sopa Lodge','Tarangire Sopa Lodge','Ngorongoro Sopa Lodge','Serengeti Sopa Lodge, then Ang\'ata Migration Camp','Mara Serena Safari Lodge',''],
 'kenya-honeymoon-safari': ['Porini Lion Camp','Porini Amboseli Camp','The Sands at Nomad'],
 'ultimate-primate-safari': ['Protea Hotel Entebbe','Primate Lodge Kibale','Mweya Safari Lodge','Gorilla Mist Camp','Mountain Gorilla View Lodge',''],
 'tanzania-safari-and-zanzibar': ['Tarangire Sopa Lodge','Serengeti Sopa Lodge','Ngorongoro Sopa Lodge','Emerson Spice Hotel','Breezes Beach Club & Spa'],
}
for _k, _ls in STOP_LODGES.items():
    _t = TRIP[_k]
    assert len(_t['stops']) == len(_ls), _k
    _t['stops'] = [(a, b, c, l) for (a, b, c, _), l in zip(_t['stops'], _ls)]

NEW_DAYS = {
 'classic-kenya-safari': [
  ('Nairobi to Amboseli','Your driver-guide collects you from your Nairobi hotel or the airport at 7:00am. The road runs south past Kajiado and the Chyulu foothills through Maasai grazing country, with a tea stop at Emali. You arrive for lunch, rest through the heat, then head out at 4:00pm to the swamps below Observation Hill. Late afternoon is when Kilimanjaro usually clears, and the elephant families walk back across the dust towards it.','About 4 to 5 hours, 240 km',LD,'Amboseli Sopa Lodge'),
  ('Full day in Amboseli','Coffee at 6:00am and out at first light, when the mountain is sharpest. Climb Observation Hill for the view over the Enkongo Narok swamp, then follow the elephant families as they wade in to feed, with buffalo, hippo and pelicans around them. Picnic lunch under the acacias near Lake Kioko. In the afternoon, look for lion and cheetah on the dry lakebed, or visit a Maasai boma to see how the families who share this land live.','Game drives all day',BLD,'Amboseli Sopa Lodge'),
  ('Amboseli to Lake Nakuru','A short sunrise drive, then a long travel day north through Nairobi and down the escarpment into the Great Rift Valley, stopping at the viewpoint above Mai Mahiu for the view across to Mount Longonot. Lunch on the way. Afternoon game drive at Lake Nakuru: white rhino grazing near the shore, the black rhino in the acacia thickets, Rothschild\'s giraffe, buffalo, and flamingos and pelicans on the lake edge. Sundowner at Baboon Cliff.','About 7 hours, 420 km',BLD,'Sarova Lion Hill'),
  ('Lake Nakuru to the Maasai Mara','An early game drive in Nakuru, looking for the tree-climbing lions in the yellow-barked acacias, then west through Narok, the last town before the Mara. The tarmac gives way to the reserve road at Sekenani gate. After lunch at camp, your first Mara drive takes you out onto the Talek plains, where lion prides, topi and the first cheetahs are almost always in view.','About 5 to 6 hours, 300 km',BLD,'Ol-Moran Tented Camp'),
  ('Full day in the Maasai Mara','A full day out with a packed breakfast and picnic lunch, working west towards the Mara River. Lion prides at rest in the croton bushes, cheetah scanning from termite mounds, leopard along the Talek and Olare Orok lugga, and elephants and giraffe everywhere. From about July to October you wait at the crossing points for the herds to make their jump. Back at camp around 6:00pm for a shower and dinner by the fire.','Game drives all day',BLD,'Ol-Moran Tented Camp'),
  ('Maasai Mara','Optional dawn balloon flight with a champagne breakfast where you land, booked in advance. Otherwise an early drive for the predators while they are still active, back to camp for brunch, and a slow middle of the day. Afternoon drive along the Talek River for leopard and the resident hippo pools, finishing with sundowners on a ridge as the plains turn gold.','Game drives',BLD,'Ol-Moran Tented Camp'),
  ('Maasai Mara to Nairobi','A last early game drive, breakfast at camp, then the road back to Nairobi via Narok, with a stop at the curio shops on the Rift Valley escarpment. You arrive mid-afternoon for an evening flight, a night in Nairobi or a connection to Diani for the beach.','About 5 to 6 hours',BL,'')],
 'serengeti-migration-safari': [
  ('Arrival in Arusha','Your guide meets you at Kilimanjaro International Airport and drives you to Arusha Coffee Lodge, set among the coffee bushes of a working estate below Mount Meru. If you land early there is time for a coffee tour. Trip briefing over dinner, and an early night.','About 1 hour',D,'Arusha Coffee Lodge'),
  ('Arusha to Tarangire','West across the Maasai steppe to Tarangire, arriving for a game drive along the Tarangire River. In the dry months the river draws some of the biggest elephant herds in Tanzania, along with buffalo, zebra and lion. Giant baobabs, sausage trees, and more than 550 bird species, from yellow-collared lovebirds to kori bustards. Picnic lunch at the Matete picnic site and an afternoon drive on the way to the lodge.','About 2.5 hours, 120 km',BLD,'Tarangire Sopa Lodge'),
  ('Tarangire to the Serengeti','Up through the farming town of Karatu and the forested rim of the Ngorongoro highlands, with a stop at the crater viewpoint. Down onto the plains past Olduvai Gorge, where the Leakeys found some of the earliest human fossils; the small museum is worth half an hour. Enter the Serengeti at Naabi Hill and game drive west to Seronera, past the Gol kopjes where cheetah hunt.','About 7 hours with game viewing',BLD,'Serengeti Sopa Lodge'),
  ('Central Serengeti','A full day around the Seronera river valley, which has one of the highest densities of big cats in Africa. Leopard lie up in the sausage trees along the river, lion prides use the Moru and Masai kopjes as lookouts, and cheetah work the open grass. Picnic lunch on the plains, and the hippo pool at Retima in the afternoon.','Game drives all day',BLD,'Serengeti Sopa Lodge'),
  ('To the migration','After breakfast, drive towards wherever the herds are for your dates: north through Lobo to Bologonja and the Mara River from July to October, or south to the short-grass plains of Ndutu from December to March. Lunch on the way, game viewing all day, and arrival at your migration camp in time for a sundowner.','About 2 to 5 hours with game viewing, depending on the season',BLD,'Ang\'ata Migration Camp'),
  ('With the herds','A full day with the migration. In the north you wait at crossing points such as Kogatende for the wildebeest to gather and plunge into the Mara River, with crocodiles below. At Ndutu you watch calves born on the plains and the lion, cheetah and hyena that follow them. Optional dawn balloon flight. Dinner under canvas, with the sound of the herds outside.','Game drives all day',BLD,'Ang\'ata Migration Camp'),
  ('Back to the crater rim','Leave the herds after breakfast and drive back across the plains, game viewing on the way, to the rim of the Ngorongoro Crater. From Ndutu this is a short drive; from the north it is a full day, broken with lunch at Seronera. Evening on the rim, where it gets cold at 2,300 m, so a fleece and a fire.','About 2 hours from Ndutu, 7 to 8 hours from the north',BLD,'Ngorongoro Sopa Lodge'),
  ('Ngorongoro Crater and Arusha','Descend at first light, before the other vehicles, for a game drive on the crater floor: lion, buffalo, hyena, flamingos on Lake Magadi, old bull elephants in the Lerai forest and, with luck, black rhino. Picnic lunch by the Ngoitokitok hippo pool, then the drive back to Arusha or Kilimanjaro Airport for an evening flight.','Crater drive, then about 4 hours by road',BL,'')],
 'uganda-gorillas-chimpanzees-safari': [
  ('Arrival in Entebbe','Your guide meets you at Entebbe International Airport for the short drive to the hotel on the shore of Lake Victoria. If time allows, a walk in the Entebbe Botanical Gardens, where colobus monkeys and great blue turacos live among the old trees.','About 15 minutes',D,'Protea Hotel Entebbe'),
  ('Entebbe to Kibale','West through Mityana and Mubende and into the green tea country around Fort Portal, with lunch on the way and the Rwenzori Mountains on the horizon. In the afternoon, a walk around the crater lakes near the lodge, or a visit to a tea plantation.','About 6 hours, 320 km',BLD,'Primate Lodge Kibale'),
  ('Chimpanzee tracking','Briefing at Kanyanchu at 8:00am, then into Kibale Forest with a ranger to find one of the habituated chimpanzee communities. Once you reach them you spend an hour watching them feed, groom and call through the canopy. In the afternoon, the Bigodi Wetland Sanctuary walk with a local guide: red colobus, grey-cheeked mangabeys and more than 200 bird species, including the great blue turaco.','Activities on foot',BLD,'Primate Lodge Kibale'),
  ('Kibale to Queen Elizabeth','South past the crater lakes and across the equator into Queen Elizabeth National Park. Lunch at the lodge on the Mweya peninsula, then a two-hour afternoon boat cruise on the Kazinga Channel, which joins Lakes George and Edward: hippos by the hundred, elephants and buffalo at the water\'s edge, Nile crocodiles and pied kingfishers.','About 3 hours, 150 km',BLD,'Mweya Safari Lodge'),
  ('Kasenyi plains and Ishasha','A dawn game drive on the Kasenyi plains for lion, Uganda kob and leopard, then south through the park to the Ishasha sector, where the lions famously rest in the branches of the fig trees. Picnic lunch by the Ishasha River, which forms the border with Congo, and on into the hills to Buhoma on the edge of Bwindi.','About 5 hours with game viewing',BLD,'Gorilla Mist Camp'),
  ('Gorilla trekking in Bwindi','Briefing at the Buhoma park office at 7:30am, then into the forest with rangers and trackers to your assigned gorilla family. The trek can take from one to six hours on steep, muddy trails, and porters are available to carry your bag. Once you reach the gorillas you spend one hour with them: silverbacks, mothers and playing infants a few metres away. Evening to rest and share the photos.','Trek on foot',BLD,'Gorilla Mist Camp'),
  ('Bwindi community day','A guided walk through Buhoma village with a local guide: a traditional healer, a banana beer brewer and the community school. In the afternoon, a Batwa community visit to learn how the forest people lived in Bwindi before it became a park, or the waterfall trail inside the forest.','On foot',BLD,'Gorilla Mist Camp'),
  ('Return to Entebbe','A long drive back to Entebbe through Kabale and Mbarara, with a stop at the equator line at Kayabwe, for an evening flight. Or take the scheduled flight from Kihihi airstrip to save the road day, or cross into Rwanda for the Volcanoes.','About 9 to 10 hours, or 1.5 hours by air',BL,'')],
 'rwanda-gorilla-express': [
  ('Kigali to the Volcanoes','Airport pickup in Kigali and a guided visit to the Kigali Genocide Memorial, the most important hour you will spend in Rwanda. Lunch in the city, then north through the terraced hills to Musanze and the Virunga foothills. Evening by the fire at the lodge, looking out at the volcanoes.','About 2.5 hours, 110 km',BLD,'Mountain Gorilla View Lodge'),
  ('Gorilla trekking','Report to the park headquarters at Kinigi at 7:00am for traditional dancers, coffee and your briefing. Rangers assign you to one of the habituated gorilla families, and you drive to the trailhead and climb through farmland and bamboo into the forest. The trek can take from one to five hours. Once you reach the family you have one hour with them, a few metres away. Afternoon free to rest, or a visit to the Iby\'iwacu cultural village.','Trek on foot',BLD,'Mountain Gorilla View Lodge'),
  ('Golden monkeys and the Twin Lakes','Morning golden monkey tracking in the bamboo on the slopes of Mount Sabyinyo: lively, bright orange and very photogenic. In the afternoon, drive to the Twin Lakes of Burera and Ruhondo for a boat trip or a walk along the ridge between them, with the volcanoes reflected in the water.','Short drives and walks',BLD,'Mountain Gorilla View Lodge'),
  ('Return to Kigali','A relaxed breakfast, then the drive back to Kigali. Time for Kimironko market, the Inema Arts Center or a coffee at Question Coffee before your flight, or continue to Lake Kivu or into Uganda.','About 2.5 hours',BL,'')],
 'family-kenya-safari': [
  ('Nairobi','Pickup from the airport or your hotel. At 11:00am, the public hour at the Sheldrick Wildlife Trust, where the keepers bring in the orphaned baby elephants for their milk and a mud bath. After lunch, hand-feed Rothschild\'s giraffes from the platform at the Giraffe Centre, and visit the Karen Blixen Museum if the children are still keen.','Short city drives',BLD,'Karen Blixen Coffee Garden & Cottages'),
  ('Nairobi to Ol Pejeta','North past Thika and the pineapple farms, crossing the equator at Nanyuki, where the children can watch the water-swirl demonstration. Lunch at camp, then an afternoon game drive in Ol Pejeta Conservancy beneath Mount Kenya, looking for black and white rhino, lion and the reticulated giraffe.','About 4 hours, 220 km',BLD,'Sweetwaters Serena Camp'),
  ('Ol Pejeta','A morning visit to the Sweetwaters Chimpanzee Sanctuary, home to rescued chimps, and the rhino enclosure where the last two northern white rhinos live with their keepers. Afternoon lion tracking with the conservancy\'s researchers, or a game drive, then evening around the floodlit waterhole in front of the camp.','Game drives',BLD,'Sweetwaters Serena Camp'),
  ('Ol Pejeta to Lake Naivasha','South-west through the highlands to Lake Naivasha. In the afternoon, a boat ride among the hippos and fish eagles, then a guided walk on Crescent Island, where children can walk among giraffe, zebra and wildebeest on foot, since there are no big predators. Hippos graze the lodge lawns after dark.','About 3.5 hours, 200 km',BLD,'Lake Naivasha Sopa Resort'),
  ('Lake Naivasha to the Maasai Mara','West via Narok to the Maasai Mara, arriving for lunch and a swim in the lodge pool. Late-afternoon game drive close to camp, short enough for younger children, with lion, elephant and plenty of zebra and wildebeest.','About 5 hours, 250 km',BLD,'Mara Sopa Lodge'),
  ('Full day in the Maasai Mara','A full day with a picnic lunch, at your own pace. Your guide gives the children a checklist of animals and lets them use the binoculars and the radio. Lion prides, cheetah, elephants and hippos at the Mara River. Back at the lodge for a swim before dinner.','Game drives',BLD,'Mara Sopa Lodge'),
  ('Maasai Mara','Morning game drive, then a visit to a Maasai village with a local host: the children see how homes are built, try the jumping dance and learn to make fire with sticks. Afternoon by the pool, and a last sunset drive.','Game drive and visit',BLD,'Mara Sopa Lodge'),
  ('Maasai Mara to Nairobi or Diani','Breakfast, then the drive back to Nairobi for your flight, or take the scheduled flight from the Mara airstrip to Diani for a beach extension.','About 5 hours by road, or about 2 hours by air via Wilson',B,'')],
 'bush-and-beach-kenya-safari': [
  ('Diani to Tsavo East','Pickup from your Diani or Mombasa hotel at 6:30am, then inland along the Mombasa highway to Tsavo East, entering at Bachuma gate. Lunch at the lodge, built into a rock ridge above a waterhole, then an afternoon drive for the famous red-dusted elephants, lion and lesser kudu among the commiphora bush.','About 4 hours, 220 km',BLD,'Voi Safari Lodge'),
  ('Full day in Tsavo East','A full day in Kenya\'s largest park: Mudanda Rock, a mile-long outcrop above a natural water tank where elephants come to drink, the Galana River and Lugard Falls, where the river runs through a rocky gorge with crocodiles below. Look for fringe-eared oryx, gerenuk and the maneless Tsavo lions. Picnic lunch by the river.','Game drives all day',BLD,'Voi Safari Lodge'),
  ('Tsavo East to Amboseli','Out of the park and west across the Taita plains to Amboseli via the Kimana corridor, with the Chyulu Hills on your right. Lunch at camp, then an afternoon game drive to the Enkongo Narok swamp, where the elephant families come in to feed with Kilimanjaro behind them.','About 5 hours',BLD,'Kibo Safari Camp'),
  ('Full day in Amboseli','Out at first light, when Kilimanjaro is clearest. Observation Hill for the view across the swamps, elephant families wading among hippos and pelicans, and lion and cheetah on the dry lakebed. Picnic lunch, and an optional afternoon visit to a Maasai village nearby.','Game drives all day',BLD,'Kibo Safari Camp'),
  ('Amboseli to Tsavo West','A sunrise drive, then south-east across the lava fields to Tsavo West. Afternoon at Mzima Springs, where crystal-clear water wells up from under the Chyulu Hills and an underwater viewing tank lets you watch hippos and crocodiles beneath the surface. Then the Shetani lava flow and evening at the lodge waterhole.','About 2.5 hours',BLD,'Kilaguni Serena Safari Lodge'),
  ('Tsavo West to Diani','A morning game drive on the way out of the park, then back to the coast via Voi and Mombasa, arriving at your Diani hotel in time for a late lunch and a swim in the Indian Ocean.','About 5 hours',BD,'Baobab Beach Resort & Spa'),
  ('Kisite Marine Park','A day out from Shimoni by traditional dhow to Kisite-Mpunguti Marine Park: snorkelling on the coral gardens, with a good chance of bottlenose dolphins and green turtles. Seafood lunch on Wasini Island, and a walk among the coral gardens there.','About 1.5 hours to Shimoni',BD,'Baobab Beach Resort & Spa'),
  ('Diani Beach','A free day on the white sand. Options include the Colobus Conservation centre, where you can see rare Angolan colobus monkeys, a walk in Kaya Kinondo sacred forest with a Digo elder, kitesurfing, or simply the beach.','Free day',BD,'Baobab Beach Resort & Spa'),
  ('Departure','Breakfast and a last swim, then a transfer to Ukunda airstrip or Mombasa airport for your flight home.','About 20 minutes to Ukunda, 1.5 hours to Mombasa',B,'')],
 'east-africa-grand-safari': [
  ('Arrival in Nairobi','Airport pickup and the drive to leafy Karen. If you land early, the elephant orphans at the Sheldrick Wildlife Trust at 11:00am, or the Giraffe Centre. Dinner at the cottages and a trip briefing.','About 45 minutes',D,'Karen Blixen Coffee Garden & Cottages'),
  ('Nairobi to Amboseli','South through Maasai country to Amboseli, arriving for lunch. Afternoon game drive around Observation Hill and the swamps, where elephant families walk beneath Kilimanjaro as it clears in the evening light.','About 4 to 5 hours',BLD,'Amboseli Sopa Lodge'),
  ('Amboseli to Arusha','A sunrise game drive, then north to the Namanga border post, where your guide helps with the formalities and hands you over to your Tanzanian guide and vehicle. On past Longido and Mount Meru to Arusha, arriving for a late lunch and an afternoon among the coffee trees.','About 4 hours including the border',BLD,'Arusha Coffee Lodge'),
  ('Tarangire','West across the Maasai steppe to Tarangire for a full day of game drives: elephant herds by the river, baobabs hundreds of years old, lion and some of the best birding in Tanzania. Picnic lunch at Matete.','About 2.5 hours, then game drives',BLD,'Tarangire Sopa Lodge'),
  ('Ngorongoro highlands','Up through Karatu to the crater highlands. In the afternoon, a guided walk through a coffee farm near Karatu or along the forested crater rim with an armed ranger, looking down into the caldera. Evening on the rim, where it is cool enough for a fire.','About 3 hours',BLD,'Ngorongoro Sopa Lodge'),
  ('Ngorongoro Crater','Descend at first light for a game drive on the crater floor: lion, buffalo, hyena, black rhino in the open grassland, flamingos on Lake Magadi and old bull elephants in the Lerai forest. Picnic by the Ngoitokitok hippo pool, and back up to the rim in the afternoon.','Game drive',BLD,'Ngorongoro Sopa Lodge'),
  ('Ngorongoro to the Serengeti','Down onto the plains past Olduvai Gorge and its museum of early human history, into the Serengeti at Naabi Hill, and game drive across the plains to Seronera, past kopjes where lion and cheetah rest.','About 5 hours with game viewing',BLD,'Serengeti Sopa Lodge'),
  ('Central Serengeti','A full day around Seronera, known for leopard in the sausage trees, lion prides on the kopjes and cheetah on the open plains. Optional dawn balloon flight with a bush breakfast.','Game drives all day',BLD,'Serengeti Sopa Lodge'),
  ('Northern Serengeti','North through the Lobo hills to the Bologonja area near the Mara River, game viewing all the way. From July to October this is where the herds gather to cross, and an afternoon at the riverbank can bring the crossing you came for.','About 4 to 5 hours with game viewing',BLD,'Ang\'ata Migration Camp'),
  ('Serengeti to the Maasai Mara','Leave early and exit the park towards Mugumu and Tarime, then cross into Kenya at the Sirari–Isebania border. Your Kenyan guide and vehicle meet you on the far side for the drive via Kehancha and Lolgorien up to the Mara Triangle, arriving at the lodge in the late afternoon.','A long day, about 9 to 10 hours including the border',BLD,'Mara Serena Safari Lodge'),
  ('Maasai Mara','A full day in the Mara Triangle with a picnic lunch: lion prides, cheetah, and in season the herds at the Mara River crossing points below the lodge. The Triangle is managed for low vehicle numbers, so sightings feel less crowded than in the east of the reserve.','Game drives all day',BLD,'Mara Serena Safari Lodge'),
  ('Maasai Mara','Optional dawn balloon flight, then a slow day: a drive along the Oloololo escarpment, a visit to the Purungat bridge on the Tanzanian border, and a final sundowner looking back across the plains you crossed two days ago.','Game drives',BLD,'Mara Serena Safari Lodge'),
  ('Maasai Mara to Nairobi','A last early game drive, then the road back to Nairobi via Narok, arriving mid-afternoon for an evening flight.','About 6 to 7 hours from the Mara Triangle',BL,'')],
 'kenya-honeymoon-safari': [
  ('Fly to the Maasai Mara','A scheduled light-aircraft flight from Nairobi\'s Wilson Airport lands you at the Ol Kiombo airstrip, where your camp guide is waiting with the vehicle. Lunch at camp, settle into your tent, then the first afternoon drive in Olare Motorogi Conservancy, where only a handful of vehicles are allowed and you rarely share a sighting.','About 45 minutes by air',LD,'Porini Lion Camp'),
  ('Maasai Mara','Morning and afternoon drives in the conservancy, known for big lion prides and leopard along the Ntiakitiak river. Back to camp for a long lunch and a rest in the heat of the day. Sundowners on a quiet hill as the plains go gold, and a night drive for bush babies, hyena and hunting lions.','Game drives',BLD,'Porini Lion Camp'),
  ('Balloon over the Mara','Up before dawn for a hot-air balloon flight over the reserve, drifting low over the herds as the sun comes up, then a champagne breakfast where you land. Afternoon to rest. In the evening, a private dinner for two in the bush, set out by lantern light.','Balloon flight and game drive',BLD,'Porini Lion Camp'),
  ('Walking with the Maasai','A morning bush walk with a Maasai warrior guide, learning to read tracks, the medicinal plants and the small things you miss from the vehicle. A visit to the guide\'s home village if you wish, and a final evening drive.','Walk and game drive',BLD,'Porini Lion Camp'),
  ('Fly to Amboseli','Fly from the Mara to Amboseli, connecting through Wilson Airport. Your guide meets you at the airstrip for the drive to the Selenkay Conservancy and a late afternoon drive with the camp\'s Maasai guides.','About 2 hours by air with the connection',BLD,'Porini Amboseli Camp'),
  ('Amboseli','Sunrise over Kilimanjaro, then into the park for elephant families in the swamps and the view from Observation Hill. Back in the conservancy, a short guided walk and an evening sundowner with the mountain in front of you, followed by a night drive for aardvark and porcupine.','Game drives',BLD,'Porini Amboseli Camp'),
  ('Fly to Diani','Fly to Ukunda airstrip in Diani, connecting through Wilson Airport, and transfer to your hotel. Late lunch and the afternoon on the beach.','About 2 to 3 hours by air with the connection',BD,'The Sands at Nomad'),
  ('Diani Beach','A free beach day, a couples massage at the spa, then a sunset cruise on a traditional dhow with drinks and seafood bites as the sun goes down over the reef.','Free day',BD,'The Sands at Nomad'),
  ('Kisite Marine Park','A dhow trip from Shimoni to Kisite-Mpunguti Marine Park for snorkelling on the reef, with dolphins and turtles often seen, and a Swahili seafood lunch on Wasini Island.','About 1.5 hours to Shimoni',BD,'The Sands at Nomad'),
  ('Departure','A last swim and breakfast, then transfer to Ukunda airstrip or Mombasa airport for your flight home.','About 20 minutes to Ukunda',B,'')],
 'ultimate-primate-safari': [
  ('Arrival in Entebbe','Airport pickup and the short drive to your hotel on Lake Victoria. Late afternoon walk in the Entebbe Botanical Gardens for colobus monkeys and great blue turacos, if you land in time.','About 15 minutes',D,'Protea Hotel Entebbe'),
  ('Entebbe to Kibale','West through Mityana and Mubende into the tea country around Fort Portal, with the Rwenzori Mountains ahead. Afternoon walk around the crater lakes near Kibale.','About 6 hours, 320 km',BLD,'Primate Lodge Kibale'),
  ('Chimpanzee tracking','Briefing at Kanyanchu at 8:00am, then into Kibale Forest with a ranger to find a habituated chimpanzee community, and an hour watching them feed, call and groom. In the afternoon, the Bigodi Wetland Sanctuary walk for red colobus, mangabeys and more than 200 bird species.','Activities on foot',BLD,'Primate Lodge Kibale'),
  ('Kibale to Queen Elizabeth','South across the equator into Queen Elizabeth National Park. Lunch on the Mweya peninsula, then a two-hour boat cruise on the Kazinga Channel among hippos, elephants, buffalo and crocodiles.','About 3 hours',BLD,'Mweya Safari Lodge'),
  ('Ishasha to Bwindi','A dawn drive on the Kasenyi plains for lion and Uganda kob, then south to Ishasha for the tree-climbing lions in the fig trees. Picnic by the Ishasha River, then up into the hills to Buhoma on the edge of Bwindi.','About 5 hours with game viewing',BLD,'Gorilla Mist Camp'),
  ('Gorilla trekking in Bwindi','Briefing at Buhoma at 7:30am, then into the Impenetrable Forest with rangers and trackers. The trek can take from one to six hours. Once you reach your gorilla family, you have one hour with them. Afternoon village walk in Buhoma, or rest at camp.','Trek on foot',BLD,'Gorilla Mist Camp'),
  ('Bwindi to Rwanda','South through Kisoro, with views of the Virunga volcanoes, and across the Cyanika border into Rwanda, where your Rwandan guide meets you. On to the lodge near Kinigi for the evening.','About 5 to 6 hours including the border',BLD,'Mountain Gorilla View Lodge'),
  ('Golden monkeys','Morning golden monkey tracking in the bamboo of Volcanoes National Park, then an afternoon at the Twin Lakes of Burera and Ruhondo, or the Iby\'iwacu cultural village.','Short walks',BLD,'Mountain Gorilla View Lodge'),
  ('Gorilla trekking in Volcanoes','Report to Kinigi at 7:00am for your second gorilla trek, this time on the volcano slopes, through bamboo and hagenia forest. One hour with a different family makes a remarkable comparison with Bwindi.','Trek on foot',BLD,'Mountain Gorilla View Lodge'),
  ('Dian Fossey hike','A steep morning hike up Mount Karisimbi\'s slopes to the Karisoke research site and the grave of Dian Fossey, beside the gorillas she studied and protected. About four hours there and back. Afternoon to rest by the fire.','Hike on foot',BLD,'Mountain Gorilla View Lodge'),
  ('Kigali and departure','Drive back to Kigali for a guided visit to the Kigali Genocide Memorial, lunch in the city and your evening flight home.','About 2.5 hours',BL,'')],
 'tanzania-safari-and-zanzibar': [
  ('Arusha to Tarangire','Pickup from your Arusha hotel or Kilimanjaro airport, and west to Tarangire for an afternoon among the baobabs. Elephant herds come to the Tarangire River to drink, with lion, buffalo and hundreds of bird species along the banks.','About 2.5 hours',LD,'Tarangire Sopa Lodge'),
  ('Tarangire to the Serengeti','Through Karatu and over the crater highlands, with a stop at the viewpoint into the Ngorongoro Crater. Down past Olduvai Gorge and into the Serengeti at Naabi Hill, game driving to Seronera.','About 6 hours with game viewing',BLD,'Serengeti Sopa Lodge'),
  ('Serengeti','A full day around the Seronera valley, with a picnic lunch: leopard in the sausage trees, lion prides on the kopjes and cheetah on the plains. Optional dawn balloon flight.','Game drives all day',BLD,'Serengeti Sopa Lodge'),
  ('Serengeti','A second day following the season: south towards Ndutu for the calving from December to March, or west and north with the herds at other times. Hippo pool at Retima in the afternoon.','Game drives all day',BLD,'Serengeti Sopa Lodge'),
  ('Serengeti to the Ngorongoro Crater','A morning drive out of the Serengeti and back over the highlands to the crater, then descend for an afternoon on the crater floor: lion, buffalo, black rhino and flamingos on Lake Magadi. Up to the rim before the gates close at 6:00pm.','About 4 hours, then crater drive',BLD,'Ngorongoro Sopa Lodge'),
  ('Fly to Zanzibar','Drive down from the crater highlands to Arusha airport for the midday scheduled flight to Zanzibar. Transfer to Stone Town, and a late afternoon guided walk through its narrow lanes: carved doors, the old fort, the Anglican cathedral on the site of the slave market, and sunset at Forodhani Gardens, where the food stalls set up.','About 3.5 hours by road, then 1.5 hours by air',BD,'Emerson Spice Hotel'),
  ('Stone Town and spice farm','A morning spice farm tour, tasting cloves, nutmeg and cinnamon fresh from the trees, then east across the island to the beach at Bwejuu.','About 1.5 hours to the coast',BD,'Breezes Beach Club & Spa'),
  ('Zanzibar beaches','A free day on the beach. Options include a visit to Jozani Forest for the red colobus monkeys, found only on Zanzibar.','Free day',BD,'Breezes Beach Club & Spa'),
  ('Zanzibar beaches','A free day, or a dhow trip to snorkel at Mnemba Atoll, with a good chance of dolphins and turtles.','Free day',BD,'Breezes Beach Club & Spa'),
  ('Departure','Breakfast and a last swim, then transfer to Zanzibar airport for your flight home.','About 1.5 hours',B,'')],
}
for _k, _d in NEW_DAYS.items():
    assert len(_d) == TRIP[_k]['days'], (_k, len(_d))
    DETAIL[_k]['days'] = _d
DETAIL['family-kenya-safari']['level'] = 'Family-friendly lodges with pools and family rooms'
DETAIL['east-africa-grand-safari']['level'] = 'Mid-range lodges, a migration camp and a Mara Triangle lodge'
DETAIL['tanzania-safari-and-zanzibar']['level'] = 'Mid-range safari lodges, a Stone Town boutique hotel and a beach resort'

TRIP_FAQ = [('Are these the exact camps and lodges?','Yes. These are the camps we price this itinerary on, chosen to fit its budget. If one is full for your dates, we tell you before you book and offer an equal alternative at the same level.'),
            ('Can this itinerary be changed?','Yes. Every itinerary is a starting point: we can add or remove nights, swap lodges, change the order or combine it with another country.'),
            ('Is the price per person?','Yes. It is a guide price per person sharing, for a private safari. Your written quote confirms the exact price for your dates, group size and lodges.'),
            ('How do I book?','Send us an enquiry or a WhatsApp message. We reply with a written quote and itinerary, and confirm once you accept it.')]

# ---------------------------------------------------------------- park guides (Go2Africa-style depth)
# best: 2 best, 1 good, 0 rainy; table rows: (Weather, Wildlife, Crowds, Rates) for high vs low season
PG = {}
PG['masai-mara'] = dict(name='Maasai Mara National Reserve', country='kenya', img='masai-mara-lion', short='Maasai Mara',
  title='Maasai Mara Safari Guide: When to Go, Where to Stay & Tours | African Nature Trek Safaris',
  desc='Complete Maasai Mara safari guide: Great Migration river crossings, big cats, conservancies, balloon safaris, best time to visit, park fees, lodges and Mara itineraries.',
  h1='Maasai Mara, <em>the plains of the big cats</em>',
  lead='Kenya\'s most celebrated reserve: open grassland, lion prides at every turn and, from about July to October, the Great Migration thundering across the Mara River.',
  facts=[('Area','About 1,510 km², plus some 1,400 km² of private conservancies'),('From Nairobi','5 to 6 hours by road, 45 minutes by air'),('Best time','July to October; January to February'),('Known for','Big cats, the Great Migration, balloon flights')],
  intro=['The Maasai Mara is the northern end of the Serengeti ecosystem, a rolling sea of red-oat grass broken by acacia, riverine forest and the Mara and Talek rivers. Its density of predators is among the highest in Africa, so even a two-night visit usually brings lion, cheetah and often leopard.',
         'Around the national reserve sit Maasai-owned conservancies such as Mara North, Olare Motorogi and Naboisho. They limit vehicle numbers and allow night drives, guided walks and off-road driving, which the main reserve does not. We combine both depending on your dates and budget.'],
  reasons=[('Big cats all year','Lions are the Mara\'s signature: large prides on the open plains, often with cubs. Cheetah hunt in daylight on the short grass, and leopard rest in the trees along the rivers.',['Some of Africa\'s most studied lion prides','Cheetah hunting in the open, best seen in the morning','Leopard along the Talek and Mara rivers']),
           ('The Great Migration','From about July the wildebeest and zebra herds cross from the Serengeti and spread across the plains. The Mara River crossings, with crocodiles waiting below, are the most dramatic wildlife spectacle on the continent.',['Herds usually present from July to October','Crossings most likely from late July to September','Timing moves with the rains each year']),
           ('A balloon at dawn','Lift off before sunrise and drift over the plains as the light comes up, then land for a champagne bush breakfast. It is the single most memorable add-on we book in Kenya.',['Flights of about one hour','Book weeks ahead in July to October','Pickup from most camps in the reserve']),
           ('Maasai culture and conservancies','The Maasai have lived alongside wildlife here for centuries. A village visit, a walk with a Maasai guide or a night in a conservancy camp shows how tourism income keeps land open for wildlife.',['Guided walks and night drives in conservancies','Fewer vehicles at sightings','Fees go directly to landowning families'])],
  seasons=[('January to March','Dry and warm, green after the short rains. Resident game is excellent and many animals have young. A quiet, good-value time.'),
           ('April to June','The long rains, heaviest in April and May. Some camps close; those that stay open offer the lowest rates and very few vehicles.'),
           ('July to October','Peak season. The migration herds arrive and the river crossings begin. Book camps six to twelve months ahead.'),
           ('November and December','Short rains, usually afternoon showers. The herds head back south, the plains turn green and prices ease until Christmas.')],
  table=[('Dry, cool mornings, warm days','Short rains or long rains, mostly afternoons'),('The migration plus resident big cats','Resident big cats, newborn animals, migrant birds'),('Busy at river crossings','Very few vehicles'),('Highest; reserve fee US$200 a day from July','Lowest; reserve fee US$100 a day from January to June')],
  best=[2,2,1,0,0,1,2,2,2,2,1,1],
  tip='January and February are our quiet favourite: dry, warm, full of young animals and with half the reserve fee of August.',
  stay=[('Tented camps in the reserve','Canvas rooms with en-suite bathrooms near the Talek and Mara rivers, best placed for the crossings. Ol-Moran Tented Camp is one we use often.'),('Conservancy camps','Small camps with a handful of tents, walking and night drives. Higher rates, far fewer vehicles.'),('Lodges outside the gates','Solid-walled lodges just outside the reserve, the best value but with a longer drive to the action.')],
  getting='Most guests drive from Nairobi in about 5 to 6 hours via Narok, or combine the Mara with Lake Nakuru or Naivasha. Daily scheduled flights from Wilson Airport in Nairobi take about 45 minutes to airstrips across the reserve, and there are flights from Diani and Mombasa too. Coming from the Serengeti, guests cross by road at the Isebania border and enter through the Mara Triangle.',
  faq=[('How many days do I need in the Maasai Mara?','Three nights is ideal. Two nights works, but a third gives you a full day out with a picnic lunch and time to wait at the river for a crossing.'),
       ('What does the Maasai Mara cost to enter?','In 2026 the reserve fee for non-resident adults is US$100 a day from January to June and US$200 a day from July to December. Children aged 9 to 17 pay US$50. Our prices include all reserve fees.'),
       ('Is the Mara better than the Serengeti?','They are one ecosystem. The Mara is smaller and easier to reach, with dense predators and the July to October crossings. The Serengeti is vast and holds the herds for the rest of the year.')])

PG['amboseli'] = dict(name='Amboseli National Park', country='kenya', img='amboseli-elephants', short='Amboseli',
  title='Amboseli National Park Safari Guide: Elephants & Kilimanjaro | African Nature Trek Safaris',
  desc='Amboseli safari guide: big-tusked elephants with Mount Kilimanjaro behind, Observation Hill, the swamps, the best time to visit, park fees, lodges and Amboseli itineraries.',
  h1='Amboseli, <em>elephants beneath Kilimanjaro</em>',
  lead='Africa\'s highest mountain on the horizon, family herds of elephant crossing the dust, and swamps fed by Kilimanjaro\'s snowmelt. Amboseli is the postcard of Kenya.',
  facts=[('Area','About 392 km²'),('From Nairobi','About 4 to 5 hours by road, 240 km'),('Best time','June to October; January to February'),('Known for','Elephants, Kilimanjaro views, swamps')],
  intro=['Amboseli is compact and open, which makes for easy, rewarding game drives. Underground water from Kilimanjaro surfaces in the Enkongo Narok and Longinye swamps, drawing elephant, buffalo and hippo through even the driest months.',
         'Its elephants have been studied since 1972 by the Amboseli Trust for Elephants, one of the longest wildlife studies in the world, and they are famously relaxed around vehicles. The mountain is usually clearest at dawn and dusk.'],
  reasons=[('The elephants','Large family herds, led by matriarchs, walk between the swamps each day. Amboseli is known for its big tuskers, among the last in Africa.',['Relaxed herds that walk close to vehicles','Big-tusked bulls','Calves in the swamps through the day']),
           ('Kilimanjaro views','The snow-capped summit rises across the border in Tanzania. Clear mornings give the classic elephant-and-mountain photograph.',['Clearest at sunrise and sunset','Best from June to October','Observation Hill for the panorama']),
           ('Swamps and birdlife','The permanent swamps attract hippo, buffalo, pelicans and hundreds of other bird species, a striking contrast to the dry lake bed around them.',['Over 400 bird species recorded','Hippo and buffalo in the reeds','Flamingos when the seasonal lake fills']),
           ('Maasai country','Amboseli is surrounded by Maasai group ranches. A visit to a Maasai village or a walk on community land adds a cultural layer to the safari.',['Village visits on request','Community conservancies on the boundary','Easy to combine with Tsavo and the coast'])],
  seasons=[('January to March','Hot and dry with good mountain views. Excellent elephant viewing around the swamps.'),('April and May','Long rains, green and quiet. The lake bed can flood and some tracks close.'),('June to October','Dry, dusty and clear: the classic season for Kilimanjaro views and big herds.'),('November and December','Short rains bring fresh grass and newborn animals, with mostly clear mornings.')],
  table=[('Dry and dusty, clear skies','Showers and green grass'),('Large herds around the swamps','Herds spread out; many calves'),('Moderate','Very quiet'),('Higher lodge rates','Lower lodge rates')],
  best=[2,2,1,0,0,2,2,2,2,2,1,1],
  tip='Ask your guide for Observation Hill at about 5pm: you see the swamps, the herds and, with luck, the whole mountain.',
  stay=[('Lodges in and near the park','Comfortable lodges with pools and gardens, such as Amboseli Sopa Lodge, many with mountain views.'),('Tented camps','Camps on the edge of the park, like Kibo Safari Camp, where you can see Kilimanjaro from your tent.'),('Conservancy camps','Small camps on Maasai land south of the park, for walking and quieter game viewing.')],
  getting='Amboseli is about 4 to 5 hours by road from Nairobi, and about 6 hours from Diani or Mombasa via Tsavo West. Short scheduled flights also link Nairobi\'s Wilson Airport with the Amboseli airstrip.',
  faq=[('How many nights should I spend in Amboseli?','Two nights is ideal: an afternoon game drive on arrival, a full day, and a last morning when the mountain is often clearest.'),
       ('Will I see Kilimanjaro?','Very often, but clouds can hide it, especially in the rains and in the middle of the day. Dawn and dusk give the best chance.'),
       ('What is the park fee?','In 2026 the Kenya Wildlife Service fee for non-resident adults is about US$90 per person a day. Our prices include park fees.')])

PG['tsavo'] = dict(name='Tsavo East and Tsavo West', country='kenya', img='tsavo-elephants', short='Tsavo',
  title='Tsavo East & Tsavo West Safari Guide: Red Elephants & Mzima Springs | African Nature Trek Safaris',
  desc='Tsavo safari guide: red-dusted elephants, Mzima Springs, Shetani lava flow, Mudanda Rock and the easiest safari from Diani and Mombasa. When to go, lodges and itineraries.',
  h1='Tsavo, <em>the red wilderness</em>',
  lead='Kenya\'s largest protected area, a few hours from the beach. Red elephants, volcanic hills, crystal springs and the legend of the man-eaters.',
  facts=[('Area','About 22,000 km² across the two parks'),('From Diani','About 3 to 4 hours to the Voi gate'),('Best time','June to October; January to March'),('Known for','Red elephants, Mzima Springs, lava flows')],
  intro=['Tsavo East and Tsavo West are divided by the Nairobi–Mombasa highway and together cover more ground than many countries\' entire park systems. Tsavo East is flat, open and dry, its elephants coated in red dust. Tsavo West is hillier and greener, with springs, lava flows and a rhino sanctuary.',
         'Tsavo is the coast\'s backyard. It is the easiest real safari from the coast, and it pairs naturally with Amboseli on the way to or from Nairobi.'],
  reasons=[('Red elephants','Tsavo\'s elephants dust themselves in the iron-rich soil and turn a deep red. Herds gather at the Voi waterholes and along the Galana River.',['Large herds in Tsavo East','Busy waterholes in the dry season','Aruba Dam and the Galana River']),
           ('Mzima Springs','Water filtered through volcanic rock bubbles up crystal clear in Tsavo West. An underwater viewing chamber lets you watch hippos and crocodiles from below.',['Underwater hippo viewing','Short guided nature walk','Shaded picnic spot']),
           ('Volcanic landscapes','The Shetani lava flow, the Chaimu crater and the Yatta Plateau, one of the world\'s longest lava flows, give Tsavo a raw, dramatic look.',['Shetani lava flow in Tsavo West','Mudanda Rock above a waterhole','Lugard Falls on the Galana River']),
           ('Close to the coast','A morning\'s drive from Diani or Mombasa takes you into big-game country, so a two or three night safari fits into a beach holiday.',['Pickups from Diani and Mombasa','Two to three nights is enough','Extend to Amboseli for Kilimanjaro'])],
  seasons=[('January to March','Hot and mostly dry. Good game at the waterholes and few vehicles.'),('April and May','Long rains. Thick bush makes animals harder to spot, but the landscape is lush.'),('June to October','The dry season and the best game viewing, with animals concentrated at water.'),('November and December','Short rains and green growth. A good, quiet time to combine with the beach.')],
  table=[('Dry and warm','Showers, green bush'),('Animals concentrated at water','Animals spread out'),('Quiet even in peak months','Very quiet'),('Moderate','Lowest')],
  best=[2,2,1,0,0,2,2,2,2,2,1,1],
  tip='Visit both parks: Tsavo East for the open plains and elephants, Tsavo West for Mzima Springs and the scenery.',
  stay=[('Ridge-top lodges','Lodges such as Voi Safari Lodge, built into the rock above busy waterholes.'),('Waterhole lodges','Kilaguni Serena Safari Lodge in Tsavo West looks over a floodlit waterhole with Kilimanjaro beyond.'),('Tented camps','Tented camps along the Galana and Voi rivers, quiet and close to the wildlife.')],
  getting='The Voi and Bachuma gates of Tsavo East are about 3 to 4 hours by road from Diani or Mombasa. Tsavo West\'s Mtito Andei gate is about 4 hours from Nairobi. Most of our Tsavo safaris start with a pickup from your coast hotel.',
  faq=[('Tsavo East or Tsavo West?','Tsavo East is better for big elephant herds and open plains; Tsavo West for scenery, Mzima Springs and the Ngulia rhino sanctuary. On a three-night trip we visit both.'),
       ('Can I do Tsavo as a short trip from the beach?','Yes. A two-day, one-night safari is possible, but two or three nights gives far better game viewing.'),
       ('What is the park fee?','About US$80 per non-resident adult a day in 2026 for each park, included in our prices.')])

PG['lake-nakuru'] = dict(name='Lake Nakuru National Park', country='kenya', img='lake-nakuru-rhino', short='Lake Nakuru',
  title='Lake Nakuru National Park Safari Guide: Rhinos & Flamingos | African Nature Trek Safaris',
  desc='Lake Nakuru safari guide: black and white rhino, Rothschild\'s giraffe, flamingos and pelicans in the Great Rift Valley. Best time, park fees, lodges and itineraries.',
  h1='Lake Nakuru, <em>rhinos of the Rift Valley</em>',
  lead='A soda lake on the floor of the Great Rift Valley, ringed by acacia forest and cliffs, and one of the best places in Kenya to see rhino.',
  facts=[('Area','About 188 km²'),('From Nairobi','About 3 hours by road, 160 km'),('Best time','June to March'),('Known for','Rhino, Rothschild\'s giraffe, lakeshore birds')],
  intro=['Lake Nakuru is a fenced rhino sanctuary, which gives it one of the highest densities of black and white rhino in Kenya. Rothschild\'s giraffe, buffalo, waterbuck and lion share the yellow-barked acacia woodland around the shore.',
         'The lake is famous for flamingos, but their numbers depend on water levels and algae, and since the lake rose in the 2010s many have moved to other Rift lakes. Pelicans, storks and fish eagles are reliable all year.'],
  reasons=[('Rhinos, black and white','Both species live here, and white rhino often graze in the open by the lake shore, so sightings are frequent.',['High rhino density','White rhino on the open shore','Black rhino in the acacia thickets']),
           ('Rift Valley views','Baboon Cliff and Lion Hill give wide views across the lake to the escarpment. Makalia Falls is lovely after the rains.',['Baboon Cliff viewpoint','Makalia Falls picnic site','The Rift Valley escarpment on the drive in']),
           ('Birds and flamingos','More than 450 bird species have been recorded. Flamingo numbers vary year to year; pelicans are almost always present.',['Great white pelicans','Fish eagles and marabou storks','Flamingos when conditions suit']),
           ('A perfect stopover','Halfway between Nairobi and the Maasai Mara, a night at Nakuru breaks the drive and adds rhino to your list.',['Easy stop between Nairobi and the Mara','Combine with Lake Naivasha','One night is usually enough'])],
  seasons=[('January to March','Dry and warm, good for game and photography.'),('April and May','Long rains; tracks can be muddy but the park stays open.'),('June to October','Cool and dry, excellent game viewing.'),('November and December','Short rains, green and quiet.')],
  table=[('Dry and clear','Showers'),('Rhino and giraffe easy to find','Still good; denser vegetation'),('Moderate','Quiet'),('Standard','Lower')],
  best=[2,2,1,0,0,1,2,2,2,2,1,1],
  tip='Start at dawn at Baboon Cliff, then drive the southern shore for white rhino in the early light.',
  stay=[('Lodges inside the park','Sarova Lion Hill sits on the hillside above the lake with wide views.'),('Lodges outside the gate','Hotels in Nakuru town and on the edge of the park, good value for a one-night stop.'),('Lake Naivasha resorts','An hour away, Lake Naivasha Sopa Resort adds boat rides among hippos.')],
  getting='About 3 hours by road from Nairobi via the Rift Valley escarpment, and about 5 to 6 hours from the Maasai Mara.',
  faq=[('Will I see flamingos?','Not guaranteed. Numbers depend on water levels and food, and in recent years many birds have moved to Lake Bogoria and Lake Elmenteita. We check the latest reports before your trip.'),
       ('Is Lake Nakuru worth a night?','Yes, as a stop between Nairobi and the Mara. It is one of the most reliable rhino parks in Kenya.'),
       ('What is the park fee?','About US$90 per non-resident adult a day in 2026, included in our prices.')])

PG['ol-pejeta'] = dict(name='Ol Pejeta and Laikipia', country='kenya', img='ol-pejeta-rhino', short='Ol Pejeta',
  title='Ol Pejeta Conservancy & Laikipia Safari Guide: Rhinos & Chimpanzees | African Nature Trek Safaris',
  desc='Ol Pejeta and Laikipia safari guide: East Africa\'s largest black rhino sanctuary, the last northern white rhinos, Sweetwaters chimpanzees, night drives and Mount Kenya views.',
  h1='Ol Pejeta, <em>a rhino stronghold under Mount Kenya</em>',
  lead='A private conservancy on the Laikipia Plateau where black rhino, the last two northern white rhinos and rescued chimpanzees are protected beneath Mount Kenya.',
  facts=[('Area','About 364 km²'),('From Nairobi','About 4 hours by road via Nanyuki'),('Best time','Year-round; driest June to October'),('Known for','Black rhino, northern white rhino, chimpanzees')],
  intro=['Ol Pejeta Conservancy holds the largest population of black rhino in East Africa and is home to Najin and Fatu, the last two northern white rhinos on earth, guarded around the clock. It also runs the Sweetwaters Chimpanzee Sanctuary, a refuge for rescued chimpanzees.',
         'Because it is a private conservancy, activities go beyond the standard game drive: night drives, walks with rangers, lion tracking and visits to the rhino care team. The wider Laikipia region adds wild dog, Grevy\'s zebra and some of Kenya\'s finest small camps.'],
  reasons=[('Black rhino and the last northern whites','You can visit the enclosure of the last two northern white rhinos and learn about the scientific effort to save the subspecies.',['Largest black rhino population in East Africa','Meet the northern white rhino keepers','Talks with the rhino protection team']),
           ('Chimpanzees in Kenya','The Sweetwaters sanctuary, run with the Jane Goodall Institute, is the only place in Kenya to see chimpanzees.',['Rescued chimpanzees on a river island','Talks on primate conservation','Easy add-on to a game drive']),
           ('Night drives and walks','Conservancy rules allow night drives with spotlights for aardvark, hyena and leopard, and guided walks by day.',['Night drives','Guided bush walks','Lion tracking with researchers']),
           ('Big Five and Mount Kenya','All of the Big Five live here, with Mount Kenya\'s jagged peaks on the skyline and the equator a short drive away.',['Big Five on one conservancy','Equator crossing at Nanyuki','Combines with Samburu and the Mara'])],
  seasons=[('January to March','Dry and sunny with clear Mount Kenya views.'),('April and May','Long rains; quieter, with good rates.'),('June to October','Cool, dry and excellent for game viewing.'),('November and December','Short rains, lush and green.')],
  table=[('Dry, cool nights','Showers, green'),('Animals at the waterholes','Animals spread out'),('Moderate','Quiet'),('Standard','Lower')],
  best=[2,2,1,0,1,2,2,2,2,2,1,1],
  tip='Book a night drive: aardvark, porcupine and white-tailed mongoose are common after dark and rarely seen elsewhere.',
  stay=[('Conservancy tented camps','Sweetwaters Serena Camp overlooks a floodlit waterhole where rhino and elephant come to drink.'),('Laikipia lodges','Small, owner-run lodges on private ranches, with walking, riding and camel safaris.'),('Nanyuki hotels','Hotels in Nanyuki town, about 30 minutes from the conservancy gate.')],
  getting='About 4 hours by road from Nairobi through Nyeri or Nanyuki, or 45 minutes by air to Nanyuki. It fits naturally between Nairobi, Samburu and Lake Nakuru.',
  faq=[('Can I see the northern white rhinos?','Yes, Najin and Fatu can be visited with their keepers. Booking ahead is recommended.'),
       ('Is Ol Pejeta good for children?','Very. The chimpanzee sanctuary, the rhino visits and the shorter drives suit families well.'),
       ('What does it cost to enter?','Ol Pejeta charges its own conservancy fee, which is included in our itineraries.')])

PG['samburu'] = dict(name='Samburu National Reserve', country='kenya', img='samburu-giraffe', short='Samburu',
  title='Samburu National Reserve Safari Guide: The Samburu Special Five | African Nature Trek Safaris',
  desc='Samburu safari guide: reticulated giraffe, Grevy\'s zebra, gerenuk, Beisa oryx and Somali ostrich along the Ewaso Ng\'iro River. Best time, lodges, how to get there.',
  h1='Samburu, <em>Kenya\'s wild north</em>',
  lead='Dry hills, doum palms and the Ewaso Ng\'iro River, with northern species you will not find in the Mara or Amboseli.',
  facts=[('Area','About 165 km², with Buffalo Springs and Shaba next door'),('From Nairobi','About 6 hours by road, 1 hour by air'),('Best time','June to October; January to March'),('Known for','The Samburu Special Five, elephants, Samburu culture')],
  intro=['Samburu is semi-desert country, its life drawn to the Ewaso Ng\'iro River. Elephants cross the river in the heat of the day, leopards rest in the riverine trees and lions hunt along the banks.',
         'Its real draw is the "Samburu Special Five": reticulated giraffe, Grevy\'s zebra, gerenuk, Beisa oryx and Somali ostrich, all adapted to the dry north. Samburu people, close cousins of the Maasai, graze their herds around the reserve.'],
  reasons=[('The Special Five','Five species found only in Kenya\'s north, all easy to see in a couple of days.',['Reticulated giraffe','Grevy\'s zebra, the largest and rarest zebra','Gerenuk standing on hind legs to browse']),
           ('Elephants at the river','Large herds come to drink and bathe in the Ewaso Ng\'iro, often within metres of the vehicle.',['River crossings by elephant families','Leopard in the riverine forest','Crocodiles on the sandbanks']),
           ('Far from the crowds','Samburu sees a fraction of the Mara\'s visitors, so sightings feel private.',['Few vehicles','Dramatic hills and red earth','Clear night skies']),
           ('Samburu culture','Visit a Samburu village and meet warriors in their beadwork, or walk with a Samburu guide.',['Village visits','Guided walks outside the reserve','Camel walks in community areas'])],
  seasons=[('January to March','Hot and dry, with animals around the river.'),('April and May','Long rains, though Samburu gets less rain than the south.'),('June to October','Dry season: excellent game at the river.'),('November and December','Short rains; the bush turns green.')],
  table=[('Hot and dry','Short, sharp showers'),('Animals concentrated at the river','Animals disperse'),('Quiet','Very quiet'),('Standard','Lower')],
  best=[2,2,1,0,0,2,2,2,2,2,1,1],
  tip='Combine Samburu with Ol Pejeta and the Mara for the most complete Kenya safari: northern species, rhino and big cats in one trip.',
  stay=[('Riverside lodges','Lodges and tented camps along the Ewaso Ng\'iro, with elephants passing the terrace.'),('Community camps','Small camps in Samburu-owned conservancies, with walking and camel safaris.'),('Budget lodges','Simple lodges near Archers Post, good value for a two-night visit.')],
  getting='About 6 hours by road from Nairobi via Nanyuki and Isiolo, or one hour by scheduled flight from Wilson Airport to the Kalama or Buffalo Springs airstrips.',
  faq=[('How many days in Samburu?','Two to three nights. It is a long drive, so we often pair it with Ol Pejeta on the way.'),
       ('Is Samburu safe?','The reserve and its lodges are well established and safe for visitors. We follow local advice and travel with experienced guides.'),
       ('Is Samburu good for a first safari?','Yes, as part of a longer trip with the Mara. On its own it lacks the migration and the big plains.')])

PG['serengeti'] = dict(name='Serengeti National Park', country='tanzania', img='serengeti-migration', short='Serengeti',
  title='Serengeti Safari Guide: Great Migration Month by Month, Lodges & Tours | African Nature Trek Safaris',
  desc='Serengeti safari guide: where the Great Migration is each month, calving in Ndutu, Mara River crossings, big cats at Seronera, balloon flights, park fees and itineraries.',
  h1='The Serengeti, <em>endless plains</em>',
  lead='Nearly 15,000 square kilometres of grassland, kopjes and river forest, home to the Great Migration for most of the year and to some of Africa\'s largest predator populations.',
  facts=[('Area','About 14,760 km²'),('From Arusha','7 to 8 hours by road, 1 to 2 hours by air'),('Best time','All year; follow the herds'),('Known for','The Great Migration, lion, cheetah, balloon flights')],
  intro=['The name comes from the Maasai word for "endless plains", and that is what you find: short-grass plains in the south, acacia woodland and granite kopjes in the centre, and rolling hills cut by the Mara River in the north.',
         'Around 1.5 million wildebeest and hundreds of thousands of zebra and gazelle move in a loop through the Serengeti and Kenya\'s Maasai Mara. Where you stay depends on the month, and we place you in the right region for your dates.'],
  reasons=[('The Great Migration','The herds are in the Serengeti for about nine months of the year, so there is almost always a chance to see them.',['December to March: calving in the southern plains','May to July: the Western Corridor and Grumeti River','July to October: Mara River crossings in the north']),
           ('Calving season','Around February some 8,000 calves can be born in a single day on the Ndutu plains, drawing lion, cheetah and hyena.',['Peak births in February','Intense predator action','Green plains and dramatic skies']),
           ('Seronera\'s big cats','The central Serengeti has year-round water and resident game, and is one of the best places in Africa for leopard and cheetah.',['Leopard in the sausage trees','Lion prides on the kopjes','Good all year, whatever the herds are doing']),
           ('Balloon over the plains','A dawn flight over the Serengeti, followed by a champagne breakfast in the bush, is a once-in-a-lifetime addition.',['Flights from Seronera, the south and the north','About one hour aloft','Book well ahead'])],
  seasons=[('December to March','The herds are on the southern short-grass plains around Ndutu; calving peaks in February.'),('April and May','The long rains; the herds begin moving north-west. Quiet with low rates; some camps close.'),('June and July','The herds move through the Western Corridor and cross the Grumeti River, then head north.'),('August to November','The herds are in the far north around Kogatende, crossing the Mara River, then return south with the short rains.')],
  table=[('Dry, warm days','Long rains in April and May'),('Migration in the north or south, plus resident game','Herds on the move; resident game remains good'),('Busy around river crossings','Very quiet'),('Highest','Lowest')],
  best=[2,2,2,0,1,2,2,2,2,2,1,2],
  tip='For the river crossings, choose a camp in the northern Serengeti in August or September rather than the busier Kenyan side.',
  stay=[('Lodges','Permanent lodges such as Serengeti Sopa Lodge in the central hills, with pools and long views.'),('Seasonal mobile camps','Tented camps that move two or three times a year to stay close to the herds.'),('Permanent tented camps','Camps in the central and northern Serengeti, combining comfort with a real bush feel.')],
  getting='By road from Arusha via Tarangire and the Ngorongoro Crater, usually over several days. Scheduled flights from Arusha and Kilimanjaro reach airstrips at Seronera, Ndutu and Kogatende in one to two hours.',
  faq=[('Where is the migration in each month?','Roughly: the south from December to March, the west from May to July and the north from July to October. Exact timing depends on the rains.'),
       ('What are the Serengeti park fees?','In 2026 the park fee is about US$82.60 per adult a day, plus a concession fee of about US$70.80 per person a night inside the park. Our prices include them.'),
       ('Should I fly or drive?','Most of our guests drive: it lets you visit Tarangire and the crater on the way. Coming from Kenya, the Serengeti links to the Maasai Mara by road through the Isebania border. Flying only makes sense on a fly-in safari or a short trip.')])

PG['ngorongoro'] = dict(name='Ngorongoro Crater', country='tanzania', img='ngorongoro-crater', short='Ngorongoro',
  title='Ngorongoro Crater Safari Guide: Black Rhino & the Crater Floor | African Nature Trek Safaris',
  desc='Ngorongoro Crater guide: a 600 m deep volcanic caldera with black rhino, lion and elephant. Crater fees, best time, rim lodges, Olduvai Gorge and itineraries.',
  h1='Ngorongoro, <em>a world inside a crater</em>',
  lead='The largest intact volcanic caldera on earth, its floor a natural enclosure of grassland, swamp and soda lake, with one of the densest populations of predators in Africa.',
  facts=[('Crater floor','About 260 km², 600 m below the rim'),('From Arusha','About 3 to 4 hours by road'),('Best time','June to October; January to February'),('Known for','Black rhino, lion, a UNESCO landscape')],
  intro=['The crater formed when a giant volcano collapsed some two to three million years ago. Today its walls hold a permanent population of around 25,000 large animals, including lion, spotted hyena, elephant bulls, buffalo and a small, carefully guarded group of black rhino.',
         'It sits within the Ngorongoro Conservation Area, a UNESCO World Heritage Site where Maasai herders still graze their cattle. Visits to the crater floor are limited to about six hours a day, so we descend at dawn to be among the first vehicles down.'],
  reasons=[('Black rhino','The crater is the best place in northern Tanzania to see black rhino, usually on the open grassland.',['A small, protected population','Best seen early in the morning','Binoculars help: they keep their distance']),
           ('Predators everywhere','Lion prides, hyena clans and jackals work the crater floor all year.',['Lion on the open plains','Hyena and jackal','Serval in the long grass']),
           ('The view from the rim','Standing on the rim at sunrise, with mist pouring over the walls, is one of the great moments of any Tanzania safari.',['Rim lodges with crater views','Picnic by the Ngoitokitok spring','Lake Magadi with flamingos']),
           ('Human history','Olduvai Gorge, nearby, is one of the most important sites for the study of early humans.',['Olduvai Gorge museum','Maasai bomas on the highlands','Easy stop on the way to the Serengeti'])],
  seasons=[('January to March','Green and lush, with calving on the nearby plains and good game on the floor.'),('April and May','Long rains; the crater remains good, with fewer vehicles.'),('June to October','Dry and cool; best visibility and busiest season. Nights on the rim are cold.'),('November and December','Short rains and fresh grass.')],
  table=[('Dry, cold mornings on the rim','Showers, green and misty'),('Excellent game year-round','Excellent game year-round'),('Busy on the floor by mid-morning','Quieter'),('Higher','Lower')],
  best=[2,2,1,0,0,2,2,2,2,2,1,1],
  tip='Pack a fleece: at 2,300 metres the crater rim is cold at dawn, even in the tropics.',
  stay=[('Rim lodges','Lodges on the crater rim, such as Ngorongoro Sopa Lodge, with views into the caldera and their own descent road.'),('Karatu farm lodges','Coffee-farm lodges in the highlands near Karatu, about 30 minutes from the gate, with gardens and walking.'),('Tented camps','Camps on the rim and in the conservation area, closer to the Serengeti.')],
  getting='About 3 to 4 hours by road from Arusha via Lake Manyara or Tarangire. Most safaris pass the crater on the way to or from the Serengeti.',
  faq=[('How long can I spend in the crater?','Visits to the crater floor are limited to about six hours. A half or full morning is usually enough.'),
       ('What does the crater cost?','In 2026 the conservation area fee is about US$70.80 per adult, plus a crater service fee of about US$295 per vehicle per entry. Our prices include both.'),
       ('Is it worth it?','Yes. Few places guarantee so much wildlife in a single morning, and it is the best chance of black rhino in northern Tanzania.')])

PG['tarangire'] = dict(name='Tarangire National Park', country='tanzania', img='tarangire-elephants', short='Tarangire',
  title='Tarangire National Park Safari Guide: Elephants & Baobabs | African Nature Trek Safaris',
  desc='Tarangire safari guide: huge dry-season elephant herds, ancient baobabs, the Tarangire River and Silale Swamp. Best time to visit, lodges and Tanzania itineraries.',
  h1='Tarangire, <em>land of giants</em>',
  lead='Ancient baobab trees and some of the largest elephant herds in Tanzania, gathered along the Tarangire River in the dry season.',
  facts=[('Area','About 2,850 km²'),('From Arusha','About 2 hours by road'),('Best time','June to October'),('Known for','Elephants, baobabs, birdlife')],
  intro=['Tarangire is the first stop on most northern Tanzania safaris, and often the one guests remember most for elephants. In the dry season, when other water disappears, herds of a hundred or more gather along the river.',
         'The park is studded with baobab trees, some over a thousand years old, and its swamps and river attract lion, leopard, buffalo and more than 500 bird species.'],
  reasons=[('Elephant herds','From June to October, Tarangire has one of the highest concentrations of elephants in Tanzania.',['Herds of a hundred or more','Elephants digging for water in the riverbed','Close encounters on the river road']),
           ('Baobab country','The swollen trunks of baobabs dominate the landscape, a striking contrast to the open Serengeti.',['Trees over 1,000 years old','Spectacular at sunset','Great photography backdrop']),
           ('Birds and swamps','Silale Swamp and the river attract waterbirds, raptors and colourful species like the yellow-collared lovebird.',['More than 500 bird species','Silale Swamp','Endemic lovebirds and barbets']),
           ('Fewer vehicles','Tarangire sees fewer visitors than the Serengeti and the crater, especially in the south of the park.',['Quiet southern sectors','Walking safaris outside the park','Easy half-day from Arusha'])],
  seasons=[('January to March','Green season; elephants spread out but birding is superb.'),('April and May','Long rains; many animals leave the park.'),('June to October','Peak season: elephants, buffalo and predators gather at the river.'),('November and December','Short rains; animals begin to disperse.')],
  table=[('Dry and hot','Showers and green bush'),('Huge herds at the river','Animals disperse; great birding'),('Moderate','Quiet'),('Standard','Lower')],
  best=[1,1,1,0,0,2,2,2,2,2,1,1],
  tip='Visit in September and spend a full day: the river road between the main lodges is lined with elephants.',
  stay=[('Lodges inside the park','Tarangire Sopa Lodge sits in baobab country with a pool and wide views.'),('Tented camps','Camps on the river and in the south, for a more remote feel.'),('Outside the park','Lodges on the eastern boundary, with walking and night drives in community areas.')],
  getting='About 2 hours by road from Arusha, which makes it an easy first or last stop on a northern Tanzania safari.',
  faq=[('How long should I spend in Tarangire?','One or two nights. A day trip from Arusha is possible, but staying gives you the evening light.'),
       ('Is Tarangire good in the wet season?','For birds and green scenery, yes, but elephant numbers drop from about December to May.'),
       ('Are tsetse flies a problem?','Tsetse flies are present in some areas. Wear light, neutral colours and avoid dark blue and black.')])

PG['zanzibar'] = dict(name='Zanzibar', country='tanzania', img='zanzibar-stone-town', short='Zanzibar',
  title='Zanzibar Travel Guide: Stone Town, Beaches & Safari Add-ons | African Nature Trek Safaris',
  desc='Zanzibar guide: Stone Town\'s alleys, spice tours, Jozani Forest, Mnemba Atoll snorkelling and the best beaches. When to go and how to combine Zanzibar with a safari.',
  h1='Zanzibar, <em>spice island</em>',
  lead='Stone Town\'s carved doors and narrow lanes, spice farms, and white-sand beaches on the Indian Ocean. The classic way to end a Tanzania safari.',
  facts=[('Flight from Arusha','About 1 to 1.5 hours'),('Ideal stay','3 to 5 nights'),('Best time','June to October; December to February'),('Known for','Stone Town, beaches, snorkelling, spices')],
  intro=['Stone Town, a UNESCO World Heritage Site, is a maze of Swahili, Arab, Indian and European architecture, with bustling markets, rooftop restaurants and a seafront where the night food market sets up each evening.',
         'Beyond the town, spice farms grow clove, cinnamon and vanilla. The coast has calm lagoons in the south-east, beaches you can swim at any tide in the north, and reefs for snorkelling and diving around Mnemba Atoll.'],
  reasons=[('Stone Town','Walk the old town with a local guide: the Old Fort, the House of Wonders, the former slave market and the carved Zanzibari doors.',['UNESCO World Heritage Site','Forodhani night food market','Rooftop sunsets']),
           ('Beaches','From the lively north at Nungwi and Kendwa to quiet lagoons at Paje and Matemwe, there is a beach for every taste.',['Nungwi and Kendwa: swim at all tides','Paje: kitesurfing','Matemwe: views of Mnemba']),
           ('Reefs and dhows','Snorkel with turtles and dolphins at Mnemba Atoll or sail a traditional dhow at sunset.',['Mnemba Atoll snorkelling','Sunset dhow cruises','Safari Blue sandbank day trip']),
           ('Spices and forest','Tour a spice farm and see Zanzibar red colobus monkeys, found nowhere else, in Jozani Forest.',['Spice farm tours','Jozani Forest red colobus','Village cooking classes'])],
  seasons=[('December to February','Hot, humid and sunny; very popular around Christmas.'),('March to May','The long rains; many hotels close in April and May.'),('June to October','Dry, sunny and breezy: the best beach season.'),('November','Short rains, usually brief showers.')],
  table=[('Sunny and breezy','Humid, heavy showers'),('Calm seas for snorkelling','Rougher seas'),('Busy','Quiet'),('Highest','Lowest; some hotels closed')],
  best=[2,2,1,0,0,2,2,2,2,2,1,2],
  tip='Spend your first night in Stone Town and the rest on the beach: you see the culture and still rest after the safari.',
  stay=[('Stone Town boutique hotels','Restored merchant houses with rooftop terraces in the old town.'),('Beach resorts','Resorts on the north and east coasts, from relaxed bungalows to full-service hotels.'),('Small beach lodges','Barefoot lodges on quieter beaches in the south-east.')],
  getting='Short flights connect Arusha, Kilimanjaro and the Serengeti with Zanzibar, and many international airlines fly straight to the island, so you can fly home from there.',
  faq=[('How many nights on Zanzibar?','Three to five nights: one in Stone Town and the rest on the beach.'),
       ('Which beach is best?','Nungwi and Kendwa in the north are best for swimming at all tides. The east coast is quieter, with tidal lagoons.'),
       ('Do I need to dress modestly?','In Stone Town and villages, yes: cover shoulders and knees. Swimwear is fine at beach resorts.')])

PG['volcanoes'] = dict(name='Volcanoes National Park', country='rwanda', img='volcanoes-gorilla', short='Volcanoes',
  title='Volcanoes National Park Gorilla Trekking Guide, Rwanda | African Nature Trek Safaris',
  desc='Volcanoes National Park guide: mountain gorilla trekking, permits (US$1,500), golden monkeys, Dian Fossey\'s grave, Bisoke hike, best time, lodges and Rwanda itineraries.',
  h1='Volcanoes National Park, <em>home of the mountain gorilla</em>',
  lead='Five dormant volcanoes cloaked in bamboo and cloud forest, where habituated gorilla families are visited for one unforgettable hour a day.',
  facts=[('Area','About 160 km²'),('From Kigali','About 2.5 hours by road'),('Best time','June to September; December to February'),('Gorilla permit','US$1,500 per person')],
  intro=['Volcanoes National Park protects the Rwandan side of the Virunga Mountains, shared with Uganda and the Democratic Republic of the Congo. Around a dozen gorilla families are habituated for tourism, and each is visited by a group of no more than eight people a day.',
         'This is where Dian Fossey studied gorillas for nearly two decades. Thanks to strict protection, the Virunga gorilla population has grown steadily, and permit fees fund both conservation and the communities around the park.'],
  reasons=[('Gorilla trekking','After a briefing at Kinigi, rangers lead you into the forest to find your assigned family. The hour you spend with them is quiet, close and deeply moving.',['Groups of up to eight people','One hour with the family','Minimum age 15']),
           ('Golden monkeys','Playful, endangered golden monkeys live in the bamboo zone. Tracking them is easier and cheaper than gorilla trekking.',['Endemic to the Albertine Rift','Shorter, gentler trek','A lovely second activity']),
           ('Dian Fossey\'s grave','A hike to the Karisoke research site, where Dian Fossey is buried beside her gorilla friends.',['About 3 to 4 hours return','Moderate climb through forest','Story of gorilla conservation']),
           ('Volcano hikes','Climb Mount Bisoke to its crater lake, or take on Karisimbi, the highest Virunga peak, on a two-day hike.',['Bisoke crater lake day hike','Views over three countries','Combine with Lake Kivu'])],
  seasons=[('December to February','A shorter dry season with good trekking conditions.'),('March to May','The long rains; trails are muddy, but permits are easier to get.'),('June to September','The main dry season: the best trekking conditions and the busiest time.'),('October and November','Short rains; quieter, with lush forest.')],
  table=[('Drier trails','Muddy, slippery trails'),('Gorillas trekked all year','Gorillas trekked all year'),('Permits sell out early','Easier to get permits'),('Same permit price','Same permit price; lower lodge rates')],
  best=[2,2,0,0,0,2,2,2,2,1,0,1],
  tip='Book permits three to six months ahead for June to September, and wear gardening gloves to grip the nettles and vines.',
  stay=[('Lodges near Kinigi','Stone cottages with fireplaces, like Mountain Gorilla View Lodge, a few minutes from the park headquarters.'),('Luxury lodges','High-end lodges on the park edge with spa treatments and volcano views.'),('Musanze hotels','Simpler hotels in Musanze town, about 20 minutes from the park.')],
  getting='About 2.5 hours by road from Kigali International Airport on good roads. Treks start with a 7:00am briefing at Kinigi, so we stay near the park the night before.',
  faq=[('How much is a gorilla permit in Rwanda?','US$1,500 per person for one hour with a gorilla family. We buy permits on your behalf once you confirm.'),
       ('How hard is the trek?','From one to several hours on steep, muddy slopes at 2,500 to 3,000 metres. Rangers try to match groups to fitness. Porters can carry your bag.'),
       ('Can I trek twice?','Yes, many guests trek on two days to see two different families. It doubles the permit cost but is a remarkable experience.')])

PG['nyungwe'] = dict(name='Nyungwe Forest National Park', country='rwanda', img='nyungwe-waterfall', short='Nyungwe',
  title='Nyungwe Forest National Park Guide: Chimpanzees & Canopy Walk | African Nature Trek Safaris',
  desc='Nyungwe Forest guide: chimpanzee tracking, 13 primate species, the canopy walkway, waterfalls and birding in Rwanda\'s ancient rainforest. Best time, lodges and itineraries.',
  h1='Nyungwe, <em>Rwanda\'s ancient rainforest</em>',
  lead='One of the oldest montane rainforests in Africa, with chimpanzees, thirteen primate species and a walkway high in the canopy.',
  facts=[('Area','About 1,020 km²'),('From Kigali','About 5 to 6 hours by road'),('Best time','June to September; December to February'),('Known for','Chimpanzees, canopy walk, primates')],
  intro=['Nyungwe covers the mountains of south-west Rwanda, on the divide between the Nile and Congo river basins. Its forest is home to chimpanzees, large troops of Rwenzori colobus and L\'Hoest\'s monkeys, and some 300 bird species.',
         'Most visitors come for chimpanzee tracking and the canopy walkway, but the trails to waterfalls and the tea plantations on the forest edge are just as rewarding.'],
  reasons=[('Chimpanzee tracking','Set off before dawn to find a habituated chimpanzee community as it wakes and feeds.',['Early-morning starts','One hour with the chimps','Minimum age 15']),
           ('Canopy walkway','A suspended walkway about 50 metres above the forest floor gives a bird\'s-eye view of the trees.',['Suspended bridges over a gorge','About 1.5 to 2 hours on the trail','Suitable for most fitness levels']),
           ('Thirteen primates','Colobus troops of several hundred, grey-cheeked mangabeys and L\'Hoest\'s monkeys are commonly seen on forest trails.',['Rwenzori colobus','L\'Hoest\'s monkey','Grey-cheeked mangabey']),
           ('Waterfalls and tea','Hike to the Isumo waterfall and walk through the Gisakura tea estate on the forest edge.',['Isumo waterfall trail','Gisakura tea plantation','Rich birding'])],
  seasons=[('December to February','Short dry season with good trail conditions.'),('March to May','Wettest months; trails are slippery.'),('June to September','Main dry season and the best time to visit.'),('October and November','Short rains; the forest is lush.')],
  table=[('Drier trails','Wet and slippery'),('Chimps easier to follow','Chimps feed in fruiting trees, sometimes nearer'),('Moderate','Quiet'),('Standard','Lower')],
  best=[2,2,0,0,0,2,2,2,2,1,0,1],
  tip='Chimpanzees move fast. Good boots and a light rain jacket make all the difference.',
  stay=[('Forest lodges','Lodges on the forest edge with views over the canopy and tea estates.'),('Tea plantation guesthouses','Simple guesthouses in the Gisakura tea estate, close to the trailheads.'),('Lake Kivu hotels','Hotels on Lake Kivu at Kamembe, about an hour away.')],
  getting='About 5 to 6 hours by road from Kigali, or a short domestic flight to Kamembe. Many trips continue to Lake Kivu or loop back via the volcanoes.',
  faq=[('Is chimpanzee tracking guaranteed?','Sightings are very likely but not guaranteed, as chimpanzees range widely. Rangers track them from first light.'),
       ('Can I combine Nyungwe with gorillas?','Yes, often with a night or two on Lake Kivu in between.'),
       ('Is the canopy walk scary?','The bridges move a little but are very secure. Most people enjoy it, even with a mild fear of heights.')])

PG['akagera'] = dict(name='Akagera National Park', country='rwanda', img='akagera-zebra', short='Akagera',
  title='Akagera National Park Safari Guide: Rwanda\'s Big Five | African Nature Trek Safaris',
  desc='Akagera National Park guide: Rwanda\'s Big Five savanna park, restored with lion and rhino reintroductions. Game drives, Lake Ihema boat trips, best time and lodges.',
  h1='Akagera, <em>Rwanda\'s Big Five savanna</em>',
  lead='Lakes, papyrus swamps and rolling savanna on the Tanzanian border, brought back to life with reintroduced lion and rhino.',
  facts=[('Area','About 1,120 km²'),('From Kigali','About 2.5 hours by road'),('Best time','June to September'),('Known for','Big Five, lakes, conservation success')],
  intro=['Akagera has been managed by African Parks with the Rwanda Development Board since 2010. Lions returned in 2015 and rhinos in 2017, making it Rwanda\'s only Big Five park.',
         'It offers a classic savanna safari to round off a gorilla trip: game drives, boat trips on Lake Ihema among hippos and crocodiles, and night drives with park rangers.'],
  reasons=[('The Big Five','Lion, leopard, elephant, buffalo and black and white rhino all live in the park.',['Lions reintroduced in 2015','Black rhino returned in 2017','Elephant and buffalo on the plains']),
           ('Boat trips on Lake Ihema','A boat trip brings you close to hippos, crocodiles and waterbirds, including the occasional shoebill.',['Hippos and crocodiles','Fish eagles and kingfishers','Late-afternoon cruise']),
           ('A conservation story','Akagera\'s recovery shows what careful management and community support can achieve.',['Community-run activities','Ranger-led night drives','Behind-the-scenes conservation talks']),
           ('Easy from Kigali','Two and a half hours from the capital, it adds a savanna safari to a short Rwanda trip.',['Day trip or overnight','Combine with gorilla trekking','Self-contained camps'])],
  seasons=[('December to February','Dry and warm, good game viewing.'),('March to May','Long rains; grass grows tall.'),('June to September','Dry season, the best time for game drives.'),('October and November','Short rains; green and quiet.')],
  table=[('Dry','Showers'),('Animals at the lakes','Animals spread out'),('Quiet','Very quiet'),('Standard','Lower')],
  best=[2,2,0,0,0,2,2,2,2,1,0,1],
  tip='Do the morning game drive in the north of the park for the best chance of lion and rhino.',
  stay=[('Lakeside lodges','Lodges overlooking Lake Ihema, convenient for boat trips.'),('Tented camps','Small tented camps in the north of the park, close to the savanna.'),('Day trip from Kigali','Possible, though a night gives far better game viewing.')],
  getting='About 2.5 hours by road from Kigali. It fits at the start or end of a gorilla trip.',
  faq=[('Is Akagera worth it after the gorillas?','Yes. It adds a savanna safari, and Rwanda can be done without crossing into another country.'),
       ('Can I see rhinos?','Yes, both black and white rhino live in the park, though they can be shy.'),
       ('How long should I stay?','One or two nights.')])

PG['bwindi'] = dict(name='Bwindi Impenetrable National Park', country='uganda', img='bwindi-gorilla', short='Bwindi',
  title='Bwindi Impenetrable National Park Gorilla Trekking Guide, Uganda | African Nature Trek Safaris',
  desc='Bwindi gorilla trekking guide: four sectors, permits (US$800 in 2026), the habituation experience, Batwa culture, best time, lodges and Uganda gorilla itineraries.',
  h1='Bwindi, <em>the impenetrable forest</em>',
  lead='Steep, ancient rainforest that shelters roughly half of the world\'s mountain gorillas, and some of the most rewarding treks in Africa.',
  facts=[('Area','About 331 km²'),('From Entebbe','About 8 to 10 hours by road, or 1.5 hours by air'),('Best time','June to September; December to February'),('Gorilla permit','US$800 per person (2026)')],
  intro=['Bwindi is a UNESCO World Heritage Site, a forest of ferns, vines and towering trees that survived the last ice age. More than 20 gorilla families are habituated for visits, spread across four trekking sectors: Buhoma, Ruhija, Rushaga and Nkuringo.',
         'Uganda\'s permits cost less than Rwanda\'s, and Bwindi also offers the gorilla habituation experience, where you spend about four hours with a family still being habituated, alongside researchers.'],
  reasons=[('Gorilla trekking','Treks range from an hour to most of a day. The reward is an hour with a gorilla family in a misty forest clearing.',['Up to eight trekkers per family','One hour with the gorillas','Minimum age 15']),
           ('The habituation experience','A longer encounter, about four hours, with a family being prepared for visitors. Rushaga sector only.',['About four hours with the gorillas','Small groups of up to four','Book well in advance']),
           ('Four sectors','Each sector has its own families and lodges. We pick the sector to suit your route and fitness.',['Buhoma: the original sector, in the north','Rushaga and Nkuringo: close to Rwanda','Ruhija: high altitude, great birding']),
           ('Batwa and community','The Batwa were the forest\'s original people. A Batwa cultural walk shows their traditional life.',['Batwa forest experience','Village walks in Buhoma','Community-run craft shops'])],
  seasons=[('December to February','A drier season and good trekking conditions.'),('March to May','Long rains; muddy trails, but permits are easier to find.'),('June to September','Main dry season and the most popular time.'),('October and November','Short rains; quieter forest.')],
  table=[('Drier, firmer trails','Muddy, slippery trails'),('Gorillas trekked all year','Gorillas trekked all year'),('Permits sell out early','Easier permits'),('Standard','Lower lodge rates')],
  best=[2,2,0,0,0,2,2,2,2,1,0,1],
  tip='Hire a porter at the trailhead. They carry your bag, help you on the slopes and earn valuable income for the community.',
  stay=[('Forest lodges','Lodges and tented camps on the forest edge, such as Gorilla Mist Camp at Buhoma.'),('Luxury lodges','High-end lodges overlooking the forest with spa treatments and fine dining.'),('Community lodges','Simple, community-owned lodges that put money directly into local villages.')],
  getting='About 8 to 10 hours by road from Entebbe, usually broken with a stop at Lake Mburo or Queen Elizabeth. Domestic flights reach Kihihi and Kisoro in about 1.5 hours. Southern Bwindi is only about 4 to 5 hours by road from Kigali.',
  faq=[('How much is a gorilla permit in Uganda?','US$800 per person in 2026. The Uganda Wildlife Authority has announced changes for 2027, so we confirm the price when we book.'),
       ('Which sector is best?','All sectors give excellent encounters. We choose based on permit availability, your route and how far you want to drive.'),
       ('Rwanda or Uganda for gorillas?','Rwanda is quicker to reach; Uganda is less expensive and combines with chimpanzees and savanna parks.')])

PG['kibale'] = dict(name='Kibale National Park', country='uganda', img='kibale-chimpanzees', short='Kibale',
  title='Kibale National Park Chimpanzee Trekking Guide, Uganda | African Nature Trek Safaris',
  desc='Kibale chimpanzee trekking guide: permits (US$250 in 2026), the chimpanzee habituation experience, 13 primate species, Bigodi Wetland and crater lakes. Best time and lodges.',
  h1='Kibale, <em>the primate capital</em>',
  lead='Lush tropical forest with one of the highest densities of primates in Africa, and the best chimpanzee tracking in East Africa.',
  facts=[('Area','About 795 km²'),('From Entebbe','About 5 to 6 hours by road'),('Best time','June to September; December to February'),('Chimp permit','US$250 per person (2026)')],
  intro=['Kibale\'s forest holds some 1,500 chimpanzees and 13 primate species, including red colobus, black-and-white colobus and L\'Hoest\'s monkey. Its habituated chimpanzee communities give a very high chance of sightings.',
         'Around the park lie crater lakes, tea estates and the Bigodi Wetland Sanctuary, run by the local community and rich in birds and monkeys.'],
  reasons=[('Chimpanzee tracking','Follow rangers through the forest to find a chimpanzee community, then spend an hour watching them feed, groom and call.',['Morning and afternoon departures','One hour with the chimps','Minimum age 12']),
           ('Chimpanzee habituation','Spend most of a day with a community being habituated, from when they leave their nests to when they build new ones.',['A full day in the forest','Small groups','Book months ahead']),
           ('Bigodi Wetland','A community-run swamp walk with great blue turaco, monkeys and sometimes the elusive sitatunga.',['Guided wetland walk','Over 130 bird species','Supports local projects']),
           ('Crater lakes','Volcanic crater lakes near Fort Portal give beautiful views, walks and swimming.',['Crater lake walks','Tea estates','Views of the Rwenzori Mountains'])],
  seasons=[('December to February','Drier with good trekking.'),('March to May','Long rains; slippery trails.'),('June to September','Dry season and the best time.'),('October and November','Short rains.')],
  table=[('Drier','Wetter'),('Excellent chimp sightings','Chimps often near fruiting trees'),('Moderate','Quiet'),('Standard','Lower')],
  best=[2,2,0,0,0,2,2,2,2,1,0,1],
  tip='Take the morning trek: chimps are most active and vocal early in the day.',
  stay=[('Forest lodges','Primate Lodge Kibale sits inside the forest, next to the trailhead.'),('Crater lake lodges','Lodges on the rims of crater lakes, with stunning views.'),('Fort Portal hotels','Hotels in Fort Portal town, about 40 minutes away.')],
  getting='About 5 to 6 hours by road from Entebbe or Kampala via Fort Portal. It lies on the natural route to Queen Elizabeth and Bwindi.',
  faq=[('How much is a chimpanzee permit?','US$250 per person in 2026, rising to US$300 in 2027 according to the Uganda Wildlife Authority.'),
       ('What is the minimum age?','12 years for chimpanzee tracking.'),
       ('Can I see chimps elsewhere in Uganda?','Yes, in Kyambura Gorge and Budongo Forest, but Kibale has the highest success rate.')])

PG['queen-elizabeth'] = dict(name='Queen Elizabeth National Park', country='uganda', img='queen-elizabeth-tree-lion', short='Queen Elizabeth',
  title='Queen Elizabeth National Park Safari Guide: Tree-Climbing Lions & Kazinga Channel | African Nature Trek Safaris',
  desc='Queen Elizabeth National Park guide: the Kazinga Channel boat cruise, Ishasha\'s tree-climbing lions, Kyambura Gorge chimps, crater lakes, best time and lodges.',
  h1='Queen Elizabeth, <em>Uganda\'s classic savanna</em>',
  lead='Savanna, crater lakes and the Kazinga Channel, with tree-climbing lions in the south and hippos by the hundred.',
  facts=[('Area','About 1,980 km²'),('From Entebbe','About 6 to 7 hours by road'),('Best time','June to September; December to February'),('Known for','Kazinga Channel, tree-climbing lions, birds')],
  intro=['Queen Elizabeth spans the Albertine Rift between Lake George and Lake Edward, linked by the 32-kilometre Kazinga Channel. Its mosaic of savanna, forest and wetland supports more than 600 bird species, more than any other park in East Africa.',
         'In the southern Ishasha sector, lions climb into fig trees to rest, one of only a few places in Africa where they do so regularly.'],
  reasons=[('The Kazinga Channel','A two-hour boat cruise passes hippos, buffalo, elephants and crocodiles at the water\'s edge.',['One of Africa\'s highest hippo densities','Elephants drinking on the banks','Pelicans, kingfishers and fish eagles']),
           ('Tree-climbing lions','In Ishasha, lions lounge in the branches of fig trees, a striking sight on the way to Bwindi.',['Ishasha sector in the south','Best in the morning','Topi and Uganda kob on the plains']),
           ('Kyambura Gorge','A sunken forest gorge with a community of chimpanzees, a contrast to the open savanna.',['Chimpanzee tracking in the gorge','Dramatic scenery','Small groups']),
           ('Crater lakes and salt','Drive the Explosion Crater road and see the traditional salt mining at Lake Katwe.',['Explosion craters','Lake Katwe salt pans','Views of the Rwenzoris'])],
  seasons=[('December to February','Dry, with good game viewing.'),('March to May','Long rains; tall grass.'),('June to September','Dry season, the best for game drives.'),('October and November','Short rains.')],
  table=[('Dry','Showers'),('Easier game viewing','Green grass, birdlife peaks'),('Moderate','Quiet'),('Standard','Lower')],
  best=[2,2,1,0,0,2,2,2,2,1,1,1],
  tip='Take the afternoon boat cruise: the animals come down to drink and the light is beautiful.',
  stay=[('Mweya peninsula','Mweya Safari Lodge, above the Kazinga Channel, with elephants and hippos below the terrace.'),('Ishasha camps','Tented camps on the Ntungwe River, close to the tree-climbing lions.'),('Crater lodges','Lodges on the crater rims with views over the rift.')],
  getting='About 6 to 7 hours by road from Entebbe, or a flight to Mweya or Kasese. It sits between Kibale and Bwindi on most Uganda routes.',
  faq=[('Are tree-climbing lions guaranteed?','No, but Ishasha gives a good chance, especially in the mornings.'),
       ('How long should I stay?','Two nights: one for the channel and northern plains, and the drive through Ishasha on the way to Bwindi.'),
       ('Can I see chimps here?','Yes, in Kyambura Gorge, though Kibale has better success rates.')])

PG['murchison'] = dict(name='Murchison Falls National Park', country='uganda', img='murchison-falls', short='Murchison Falls',
  title='Murchison Falls National Park Safari Guide, Uganda | African Nature Trek Safaris',
  desc='Murchison Falls guide: the Nile forcing through a 7 m gorge, boat trips to the falls, the delta cruise for shoebill, game drives, Ziwa rhinos, best time and lodges.',
  h1='Murchison Falls, <em>where the Nile explodes</em>',
  lead='Uganda\'s largest park, where the Nile forces through a seven-metre gap and drops into a churning pool, with giraffe, elephant and lion on the savanna beyond.',
  facts=[('Area','About 3,890 km²'),('From Kampala','About 5 to 6 hours by road'),('Best time','December to February; June to September'),('Known for','The falls, Nile boat trips, shoebill')],
  intro=['The Victoria Nile crashes through a narrow cleft in the rock at Murchison Falls before flowing into Lake Albert. A boat trip to the foot of the falls passes hippos, crocodiles and elephants, and the delta cruise is one of the best chances to see the rare shoebill stork.',
         'North of the river, the savanna holds Rothschild\'s giraffe, elephants, buffalo, lion and Uganda kob. On the way from Kampala, Ziwa Rhino Sanctuary lets you track white rhino on foot.'],
  reasons=[('The falls','Hike to the top of the falls to feel the power of the water up close.',['The Nile through a 7 m gap','Top of the Falls hike','Spectacular rainbow in the spray']),
           ('Nile boat trips','A cruise upstream to the base of the falls, with hippo, crocodile and elephants on the banks.',['Morning or afternoon cruise','Hippos and Nile crocodiles','Delta cruise for shoebill']),
           ('Savanna game drives','The northern plains have large herds of giraffe, buffalo and kob, with lion and leopard.',['Rothschild\'s giraffe','Lion and leopard','Big herds of Uganda kob']),
           ('Rhino tracking at Ziwa','Track white rhino on foot with rangers at Ziwa Rhino Sanctuary, on the way to the park.',['Walking with rhinos','The only rhinos in Uganda','Easy stop en route'])],
  seasons=[('December to February','Dry and hot; animals gather at the river.'),('March to May','Long rains; tall grass.'),('June to September','Dry season with good game viewing.'),('October and November','Short rains.')],
  table=[('Dry','Showers'),('Excellent game at the river','Green grass, birds'),('Moderate','Quiet'),('Standard','Lower')],
  best=[2,2,1,0,0,1,2,2,2,1,1,2],
  tip='Do the boat trip in the afternoon and the Top of the Falls hike just after, when the light is softer.',
  stay=[('Riverside lodges','Lodges on the Nile with views over the river.'),('Savanna lodges','Lodges north of the river, close to the game drive circuits.'),('Tented camps','Comfortable tented camps on the riverbanks.')],
  getting='About 5 to 6 hours by road from Kampala via Ziwa Rhino Sanctuary, or a short flight to Pakuba or Chobe airstrips.',
  faq=[('How long should I stay?','Two to three nights for the falls, the boat trip and game drives.'),
       ('Can I see shoebill?','Yes, the delta cruise gives a good chance, especially in the morning.'),
       ('Is it worth combining with the gorillas?','Yes, but it is in the north while Bwindi is in the south, so allow at least ten days.')])

PG['lake-mburo'] = dict(name='Lake Mburo National Park', country='uganda', img='lake-mburo-impala', short='Lake Mburo',
  title='Lake Mburo National Park Guide: Walking, Riding & Boat Safaris | African Nature Trek Safaris',
  desc='Lake Mburo guide: zebra, eland, impala and topi, walking and horseback safaris and boat trips, on the way from Kampala to Bwindi. Best time and lodges.',
  h1='Lake Mburo, <em>Uganda\'s compact gem</em>',
  lead='A small park of lakes, wetlands and acacia, with zebra and impala, walking and horseback safaris, and a perfect stop on the road to Bwindi.',
  facts=[('Area','About 370 km²'),('From Kampala','About 4 hours by road'),('Best time','June to September; December to February'),('Known for','Zebra, impala, walking and riding safaris')],
  intro=['Lake Mburo is the closest savanna park to Kampala and the only Ugandan park with impala. It also holds zebra, eland, topi, buffalo and leopard, along with rich birdlife around its lakes.',
         'With no elephants or lions to worry about in most areas, it is one of the best places in East Africa for walking and horseback safaris.'],
  reasons=[('Walking safaris','Walk with a ranger among zebra and impala in the early morning.',['Guided walks with rangers','Close encounters on foot','Great for families']),
           ('Horseback safaris','Ride among zebra and eland, a unique and memorable experience.',['Rides for all levels','Close to wildlife','Morning or afternoon']),
           ('Boat trips','A boat trip on Lake Mburo for hippos, crocodiles and fish eagles.',['Hippos and crocodiles','African finfoot','Quiet lake scenery']),
           ('Perfect stopover','Halfway between Kampala and Bwindi, it breaks up a long drive.',['One night is enough','Easy add-on','Good value lodges'])],
  seasons=[('December to February','Dry with good game viewing.'),('March to May','Long rains.'),('June to September','Dry season, the best time.'),('October and November','Short rains.')],
  table=[('Dry','Showers'),('Animals at the lakes','Animals spread out'),('Quiet','Very quiet'),('Standard','Lower')],
  best=[2,2,1,0,0,2,2,2,2,1,1,1],
  tip='Book a morning walk: zebra and impala are relaxed on foot, and the light is beautiful.',
  stay=[('Tented camps','Tented camps on the hills above the lake.'),('Lodges','Lodges with views over the park.'),('Budget options','Simple camps for a one-night stop.')],
  getting='About 4 hours by road from Kampala or Entebbe, on the main route to Bwindi.',
  faq=[('Is Lake Mburo worth a night?','Yes, as a stop between Kampala and Bwindi, especially for walking or riding.'),
       ('Are there lions?','Lions are rarely seen, which is why walking and riding safaris are possible.'),
       ('Can children walk?','Yes, walking safaris here suit families with older children.')])

# ---------------------------------------------------------------- country "why go", travel by month, guides
WHY_GO = {
 'kenya': [('The Great Migration in the Maasai Mara','From about July to October the herds pour into the Mara and the river crossings begin. Outside those months the Mara\'s big cats are still among the best in Africa.'),
           ('Elephants under Kilimanjaro','Amboseli\'s relaxed elephant families, with Africa\'s highest mountain behind them, are the classic Kenya photograph.'),
           ('Rhino strongholds','Lake Nakuru and Ol Pejeta give some of the most reliable rhino sightings anywhere, including the last two northern white rhinos.'),
           ('Safari and beach in one trip','Tsavo is three hours from Diani. Few countries let you go from big game to a white-sand beach so easily.'),
           ('Culture and community','Maasai and Samburu communities own many of the conservancies, and visits and walks with them are part of the experience.')],
 'tanzania': [('The Serengeti and the migration','The herds spend about nine months a year in the Serengeti, from the calving plains in the south to the river crossings in the north.'),
              ('The Ngorongoro Crater','A self-contained world of lion, rhino and elephant inside a collapsed volcano, best seen at dawn.'),
              ('Tarangire\'s elephants','Huge dry-season herds and thousand-year-old baobabs, just two hours from Arusha.'),
              ('Zanzibar after the safari','A short flight to Stone Town and Indian Ocean beaches, the perfect way to finish.'),
              ('Kilimanjaro','Climb Africa\'s highest mountain, or simply admire it on the drive.')],
 'rwanda': [('Mountain gorillas','An hour with a gorilla family in the Virunga volcanoes is one of the world\'s great wildlife encounters.'),
            ('Short and easy','Volcanoes National Park is only about 2.5 hours from Kigali, so a gorilla trip fits into three or four days.'),
            ('Chimpanzees and canopy','Nyungwe\'s ancient rainforest adds chimps, colobus troops and a walkway in the treetops.'),
            ('A Big Five comeback','Akagera\'s restored savanna has lion, rhino, elephant, buffalo and leopard.'),
            ('Clean, safe and welcoming','Rwanda is known for its safety, tidy towns and warm hospitality.')],
 'uganda': [('Gorillas for less','Bwindi holds about half the world\'s mountain gorillas, and permits cost about half of Rwanda\'s.'),
            ('The best chimpanzee tracking','Kibale has the highest density of primates in East Africa, with excellent chimp sightings.'),
            ('Tree-climbing lions','Ishasha\'s lions rest in fig trees, a sight found in very few places.'),
            ('The Nile','Boat trips at Murchison Falls and the source of the Nile at Jinja.'),
            ('Birdwatcher\'s paradise','More than 1,000 bird species, including the prehistoric-looking shoebill.')],
}
# Travel by month: (month, weather, top pick slug, why, also good [slugs])
MONTH_GUIDE = [
 ('January','Dry and warm across East Africa.','serengeti','The migration herds gather on the southern Serengeti plains ahead of calving.',['masai-mara','amboseli','volcanoes']),
 ('February','Hot and mostly dry.','serengeti','Calving peaks on the Ndutu plains, with thousands of births a day and intense predator action.',['ngorongoro','amboseli','bwindi']),
 ('March','Warm, with the long rains starting late in the month.','ngorongoro','The crater is excellent all year, and the surrounding plains are green and full of young animals.',['serengeti','tsavo','lake-nakuru']),
 ('April','The long rains; the wettest month.','zanzibar','Low season prices, though some hotels close. Many parks are lush and empty; consider a primate trip with flexible plans.',['lake-nakuru','ol-pejeta','kibale']),
 ('May','Long rains easing towards the end.','ol-pejeta','Rhino and Big Five on a conservancy that stays good all year, with very few visitors.',['amboseli','tarangire','lake-mburo']),
 ('June','Dry season begins; cool mornings.','serengeti','The herds move through the Western Corridor and gather at the Grumeti River.',['tarangire','volcanoes','queen-elizabeth']),
 ('July','Dry and cool; peak season begins.','masai-mara','The migration herds start to arrive in the Mara. Gorilla trekking conditions are excellent.',['serengeti','bwindi','samburu']),
 ('August','Dry and cool; peak season.','masai-mara','The best month for Mara River crossings, on both the Kenyan and Tanzanian sides.',['serengeti','volcanoes','tarangire']),
 ('September','Dry and warm.','serengeti','River crossings in the northern Serengeti, with fewer vehicles than the Mara.',['masai-mara','tarangire','kibale']),
 ('October','Dry, warming up before the short rains.','tarangire','Tarangire\'s elephant herds are at their largest before the rains.',['masai-mara','samburu','murchison']),
 ('November','Short rains, usually afternoon showers.','tsavo','Green landscapes, newborn animals and quiet parks, easily combined with the beach.',['amboseli','ngorongoro','lake-nakuru']),
 ('December','Warm, with short rains easing.','amboseli','Clear mountain mornings, green grass and a festive season by Kilimanjaro.',['serengeti','zanzibar','bwindi']),
]
COST = dict(
  tiers=[('Comfortable mid-range','US$300 to 450','Our standard: well-run lodges and tented camps, private vehicle and guide. Most of our itineraries are here.'),
         ('Premium','US$500 to 900','Conservancy camps, smaller lodges, some flights between parks, more exclusive locations.'),
         ('Luxury','US$1,000 and up','The top camps in Africa, fly-in safaris, private guides and exclusive-use vehicles.')],
  parts=[('Park and permit fees','Often the largest single cost. In 2026: Maasai Mara US$100 a day (January to June) or US$200 (July to December); Amboseli and Lake Nakuru about US$90; Tsavo about US$80; Serengeti about US$82.60 a day plus a concession fee of about US$70.80 a night; Ngorongoro about US$70.80 plus US$295 per vehicle for the crater.'),
         ('Primate permits','Rwanda gorilla permit US$1,500; Uganda gorilla permit US$800 (2026); Uganda chimpanzee permit US$250 (2026).'),
         ('Accommodation','Lodges and tented camps usually include all meals on safari. Rates are highest from July to October and at Christmas.'),
         ('Vehicle and guide','A private 4x4 Land Cruiser with a pop-up roof, fuel and a professional driver-guide. Safari minibuses cost a little less.'),
         ('Flights','Domestic flights save time on long routes, for example Nairobi to the Mara, or Arusha to the Serengeti and Zanzibar.'),
         ('Extras','Balloon flights (roughly US$450 to 600 a person), cultural visits, drinks, tips and travel insurance.')],
  save=['Travel in the green season (April to June, November) for lower lodge rates.','Travel with more people: the vehicle cost is shared.','Combine road and air to avoid wasted days.','Choose one region and spend more nights rather than covering many parks.','Book early for July to October and for gorilla permits.'],
  faq=[('How much does a 7-day Kenya safari cost?','Our Classic Kenya Safari is from about US$2,450 per person sharing for seven days, including lodges, meals, park fees and a private vehicle and guide.'),
       ('Why are gorilla trips more expensive?','The permit alone costs US$1,500 in Rwanda and US$800 in Uganda, and the funds pay for protection and community projects.'),
       ('Do your prices include park fees?','Yes. Our guide prices include park, reserve and conservancy fees for the itinerary, and we update them when governments change rates.')])
GUIDE = [
 ('Choosing your safari','Start with what you most want to see. Big cats and the migration point to Kenya and Tanzania; gorillas and chimps to Rwanda and Uganda. Seven to ten days is ideal for a first safari; add a few beach days at Diani or Zanzibar to rest at the end.'),
 ('Vehicles','We use private 4x4 Land Cruisers with pop-up roofs and window seats for everyone. Safari minibuses are an option on Kenya routes and cost a little less. Your vehicle and guide are never shared with other travellers.'),
 ('A day on safari','Most days start with tea at dawn and an early game drive, when animals are most active. Lunch and a rest at camp follow in the heat of the day, then an afternoon drive until sunset. Full days with a picnic lunch are common in the Mara and Serengeti.'),
 ('What to pack','Soft-sided bags (flights limit weight to about 15 kg), neutral-coloured clothes in layers, a warm fleece for early mornings, a sun hat, sunscreen, binoculars, and a camera with a zoom lens. For gorilla treks, add hiking boots, gardening gloves and a rain jacket.'),
 ('Health','Talk to a travel clinic about vaccinations and malaria tablets. Yellow fever vaccination may be required, depending on your route. Drink bottled or filtered water, and bring any medication you need.'),
 ('Visas and entry','Kenya uses an online Electronic Travel Authorisation (eTA). Tanzania, Rwanda and Uganda have online e-visas. The East Africa Tourist Visa covers Kenya, Rwanda and Uganda. Check current rules for your passport before booking flights.'),
 ('Tipping','Tipping is customary but always at your discretion. As a guideline, many guests give their driver-guide about US$10 to 20 per guest a day, and lodge staff about US$5 to 10 per guest a day through a shared tip box. Gorilla porters and rangers are usually tipped about US$10 to 20 each.'),
 ('Safety and etiquette','Stay in the vehicle unless your guide says otherwise, keep your voice low at sightings, and never feed animals. Ask before photographing people. Kenya bans single-use plastic bags, so leave them at home.'),
 ('Photography','Bring a zoom lens (200 to 400 mm is ideal), spare batteries and memory cards. A bean bag helps steady the camera on the vehicle. Flash is not allowed with gorillas and chimpanzees.'),
 ('Travelling with children','Many lodges welcome children, and we choose ones with pools and family rooms. Shorter drives, Ol Pejeta\'s chimps and rhinos, and the beach make Kenya ideal for families. Gorilla treks are for ages 15 and over, chimps 12 and over.'),
]
GUIDE_FAQ = [('Is a safari safe?','Yes. Safari areas are well run, and our guides know the parks and the rules. Follow your guide\'s advice and you will be safe around wildlife.'),
             ('How fit do I need to be?','Game drives need no particular fitness. Gorilla and chimpanzee treks involve steep, muddy hiking, so a reasonable level of fitness helps.'),
             ('When should I book?','Six to twelve months ahead for July to October and for gorilla permits. Shorter notice is often fine in other months.')]


ACCOM = {
 'kenya': [('Safari lodges','Solid-walled lodges with pools and views, like the Sopa and Serena lodges in Amboseli, Tsavo and Nakuru.'),('Tented camps','Canvas rooms with proper beds and en-suite bathrooms, closest to the wildlife in the Mara and Amboseli.'),('Conservancy camps','Small camps in private conservancies around the Mara and Laikipia, with night drives and walks.'),('Beach hotels','Diani and the south coast, from boutique villas to family resorts, for the end of your trip.')],
 'tanzania': [('Safari lodges','Lodges with sweeping views on the crater rim and in the central Serengeti.'),('Mobile tented camps','Camps that move with the migration, placing you near the herds in each season.'),('Highland farm lodges','Coffee-farm lodges around Karatu, between Tarangire and the crater.'),('Zanzibar hotels','Restored townhouses in Stone Town and beach resorts on the east coast.')],
 'rwanda': [('Gorilla lodges','Lodges near Kinigi with fireplaces and volcano views, minutes from the park headquarters.'),('Forest lodges','Lodges on the edge of Nyungwe for chimpanzee tracking and the canopy walk.'),('Lakeside hotels','Hotels on Lake Kivu for a calm end to the trip.'),('Kigali hotels','Comfortable city hotels for your first and last nights.')],
 'uganda': [('Forest lodges','Lodges and camps on the edge of Bwindi and Kibale, close to the trailheads.'),('Savanna lodges','Lodges overlooking the Kazinga Channel and the Nile in Queen Elizabeth and Murchison Falls.'),('Tented camps','Tented camps in Ishasha and Lake Mburo, quiet and close to the wildlife.'),('Entebbe hotels','Lakeside hotels near the airport for arrival and departure nights.')],
}
PRACTICAL = {
 'kenya': [('Entry','Kenya eTA, applied for online before you travel.'),('Getting there','Jomo Kenyatta International Airport (Nairobi) or Moi International (Mombasa).'),('Currency','Kenyan shilling (KES). US dollars are widely accepted at lodges.'),('Language and time','English and Swahili. East Africa Time, UTC+3.'),('Health','Malaria precautions advised. Yellow fever certificate needed if arriving from a country with yellow fever risk.'),('Best time','July to October, and January to February.')],
 'tanzania': [('Entry','Tanzania eVisa or visa on arrival for most nationalities.'),('Getting there','Kilimanjaro International (JRO), Zanzibar, or by road from Kenya via Namanga or Isebania.'),('Currency','Tanzanian shilling (TZS). US dollars are widely used for park fees and lodges.'),('Language and time','Swahili and English. East Africa Time, UTC+3.'),('Health','Malaria precautions advised. Yellow fever certificate needed if arriving from or via a country with yellow fever risk.'),('Best time','June to October; January to March for calving.')],
 'rwanda': [('Entry','Visa on arrival or online for most nationalities, or the East Africa Tourist Visa.'),('Getting there','Kigali International Airport, about two and a half hours from Volcanoes National Park.'),('Currency','Rwandan franc (RWF). US dollars are accepted at lodges.'),('Language and time','Kinyarwanda, English and French. Central Africa Time, UTC+2.'),('Health','Malaria precautions advised. Yellow fever certificate needed if arriving from a country with yellow fever risk.'),('Best time','June to September, and December to February.')],
 'uganda': [('Entry','Uganda eVisa, or the East Africa Tourist Visa.'),('Getting there','Entebbe International Airport, or by road from Kigali for southern Bwindi.'),('Currency','Ugandan shilling (UGX). US dollars are accepted at lodges.'),('Language and time','English and Swahili. East Africa Time, UTC+3.'),('Health','A yellow fever certificate is required to enter Uganda. Malaria precautions advised.'),('Best time','June to September, and December to February.')],
}
EXP_FULL = [('Game drives','game-drive','Open safari vehicle parked under trees','Early mornings and late afternoons in a private 4x4 with a pop-up roof and a guide who reads the bush.','All four countries'),
            ('Gorilla trekking','gorilla-trekking','Mountain gorilla among forest leaves','One hour with a habituated mountain gorilla family. Ages 15 and over.','Rwanda and Uganda'),
            ('Chimpanzee tracking','chimpanzee','Chimpanzee mother and baby','Follow wild chimpanzees through Kibale or Nyungwe forest. Ages 12 and over.','Uganda and Rwanda'),
            ('Hot-air balloon safaris','balloon-safari','Balloon rising over the plains at dawn','Sunrise flights over the Maasai Mara or Serengeti, ending with a champagne bush breakfast.','Kenya and Tanzania'),
            ('Boat safaris','boat-safari-hippos','Hippos in a river','Hippos on Lake Naivasha, the Kazinga Channel and the Nile below Murchison Falls.','Kenya and Uganda'),
            ('Maasai culture','maasai-culture','Maasai men performing a traditional jumping dance','Visit a Maasai village with a local host near the Mara or Amboseli.','Kenya and Tanzania'),
            ('Walking and hiking','walking-safari','Hiker on the high slopes of Kilimanjaro','Guided bush walks, cycling in Hell\'s Gate and day hikes on Kilimanjaro\'s slopes.','Kenya and Tanzania'),
            ('Beach and ocean','zanzibar-stone-town','Narrow street in Stone Town, Zanzibar','Diani\'s white sand, snorkelling at Kisite and the alleys of Stone Town.','Kenya and Tanzania'),
            ('Rhino tracking','rhino-family','Rhino family grazing','Black and white rhino in Ol Pejeta, Lake Nakuru, Solio and the Ngorongoro Crater.','Kenya and Tanzania')]

WILD = [('The Great Migration','wildebeest-herd','Wildebeest herds crossing the plains','About 1.5 million wildebeest, with zebra and gazelle, circle the Serengeti and Maasai Mara. In the Mara from about July to October.'),
        ('Big cats','lions-resting','Lions resting together in the grass','Lion, leopard and cheetah in the Mara, Serengeti and Ngorongoro, seen on almost every safari there.'),
        ('Elephants','elephant-calf','Elephant with its calf in Samburu','Amboseli\'s big tuskers below Kilimanjaro, Tsavo\'s red elephants and Tarangire\'s dry-season herds.'),
        ('Rhinos','rhino-family','Rhino family grazing in the Serengeti','Black and white rhino at Lake Nakuru, Ol Pejeta, Solio and the Ngorongoro Crater.'),
        ('Mountain gorillas','gorilla-trekking','Mountain gorilla in Bwindi Impenetrable Forest','One unforgettable hour with a gorilla family in Rwanda\'s Volcanoes or Uganda\'s Bwindi.'),
        ('Chimpanzees','chimpanzee','Chimpanzee mother and baby','Track wild chimpanzees in Uganda\'s Kibale Forest and Rwanda\'s Nyungwe.'),
        ('Tree-climbing lions','queen-elizabeth-tree-lion','Lion in a fig tree in Queen Elizabeth National Park','The lions of Ishasha in Queen Elizabeth National Park rest in fig trees through the heat of the day.'),
        ('Flamingos and birdlife','flamingos','Flamingos feeding in shallow water','Rift Valley lakes, Amboseli\'s swamps and Uganda\'s shoebill: over 1,000 bird species across the region.')]

EXPERIENCES = [('Game drives','game-drive','Open safari vehicle parked under trees','Morning and evening drives in a private 4x4 or minibus, with a guide who knows where the animals moved last night.'),
               ('Gorilla trekking','gorilla-trekking','Gorilla among forest leaves','Permits, porters and lodges arranged for Rwanda or Uganda.'),
               ('Hot-air balloons','balloon-safari','Balloon rising over the plains at dawn','Sunrise flights over the Mara or the Serengeti, with a champagne bush breakfast.'),
               ('Maasai culture','maasai-culture','Maasai men performing a traditional jumping dance','Visit a Maasai village with a local host, on the way to or from the Mara and Amboseli.'),
               ('Boat safaris','boat-safari-hippos','Hippos in a river','Hippos on Lake Naivasha, the Kazinga Channel and the Nile below Murchison Falls.'),
               ('Walks and hikes','walking-safari','Hiker on the high slopes of Kilimanjaro','Hiking, rafting and kayaking add-ons, from Hell\'s Gate to Kilimanjaro\'s slopes.'),
               ('Chimpanzee tracking','chimpanzee','Chimpanzee mother and baby','Kibale and Nyungwe forests, with permits arranged in advance.')]

SERVICES = [('Private safaris','Your own vehicle and driver-guide, never shared with strangers, at your pace.'),
            ('Tailor-made itineraries','Every route can change: add a night, swap a lodge, add the beach, Tanzania or a gorilla trek.'),
            ('Corporate and group travel','Team trips, incentives and family reunions, with group pricing up to eight guests a vehicle.'),
            ('Family safaris','Child pricing on every package and lodges that welcome children.'),
            ('Beach and bush','The Kenya coast at Diani is easy to add before or after the parks.'),
            ('Food and drink','Full board on safari, with a taste of Kenyan cooking along the way.')]

WHY = [('Local experts','A Kenyan team that plans and runs private safaris across Kenya and East Africa.'),
       ('Clear, fair prices','Every itinerary shows a guide price per person, and your written quote lists exactly what is included. No hidden extras in the park fees.'),
       ('Planned around you','We design around your interests, budget and group, from a first safari to a family reunion.'),
       ('Affordable and comfortable stays','Lodges and tented camps chosen for location, food and value, from simple to special.'),
       ('Adventure when you want it','Hiking, rafting and kayaking can be added to any trip.'),
       ('Support 24/7','Someone from our team is reachable by phone or WhatsApp throughout your trip.')]

FAQ_HOME = [('Where is African Nature Trek Safaris based?',f'Our office is in {BASE}, open 8:00am to 5:00pm. We pick up from Nairobi, Mombasa and Diani, and plan trips across Kenya, Tanzania, Rwanda and Uganda.'),
            ('Are your prices per person?','Yes. Itinerary prices are guide prices per person sharing, in US dollars, for a private safari. The final price depends on season, group size and lodge choice, and we confirm it in a written quote.'),
            ('What is included in a safari?','Accommodation with full board on safari, a private vehicle and driver-guide, park and conservancy fees, activities as listed and transfers. International flights, visas, insurance, drinks and tips are extra.'),
            ('Do you offer child discounts?', CHILD),
            ('Can I change an itinerary?','Always. Every package is a starting point: we can add nights, change lodges, add the beach or combine Kenya with Tanzania, Rwanda or Uganda.'),
            ('How do I book?','Send an enquiry or message us on WhatsApp. We reply with a written quote and itinerary, and your booking is confirmed once you accept it.')]

# ---------------------------------------------------------------- helpers
def img(name, alt, cls='', eager=False, sizes='(max-width:760px) 100vw, 33vw'):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="images/{name}.webp" alt="{e(alt)}" {load}{(" class=" + chr(34) + cls + chr(34)) if cls else ""}>'

def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, indent=1) + '</script>'

ORG = {'@type': 'TravelAgency', '@id': SITE + '#organization', 'name': BRAND, 'alternateName': 'African Nature Trek',
       'url': SITE, 'logo': SITE + 'images/og-african-nature-trek.jpg', 'image': SITE + 'images/og-african-nature-trek.jpg',
       'description': 'Private and tailor-made safaris across Kenya, Tanzania, Rwanda and Uganda from a Kenyan team.',
       'telephone': PHONE_RAW, 'email': EMAIL, 'priceRange': '$$',
       'address': {'@type': 'PostalAddress', 'addressLocality': BASE, 'addressCountry': 'KE'},
       'openingHoursSpecification': {'@type': 'OpeningHoursSpecification', 'opens': '08:00', 'closes': '17:00',
           'dayOfWeek': ['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday']},
       'areaServed': [{'@type': 'Country', 'name': c['name']} for c in COUNTRIES.values()],
       'sameAs': list(SOCIAL.values())}

def crumbs_ld(items):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + u} for i, (n, u) in enumerate(items)]}

def faq_ld(faq):
    return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]}

def trip_ld(t):
    url = SITE + t['id'] + '.html'
    return {'@type': 'TouristTrip', '@id': url + '#trip', 'name': t['title'], 'description': t['summary'],
            'url': url, 'image': SITE + 'images/' + t['img'] + '.webp', 'touristType': [t['style'] + ' safari', 'Private tour'],
            'provider': {'@id': SITE + '#organization'},
            'itinerary': {'@type': 'ItemList', 'numberOfItems': len(t['stops']), 'itemListElement': [
                {'@type': 'ListItem', 'position': n + 1, 'item': {'@type': 'TouristDestination', 'name': st[1], 'description': st[2]}} for n, st in enumerate(t['stops'])]},
            'offers': {'@type': 'Offer', 'price': t['price'], 'priceCurrency': 'USD', 'url': url, 'availability': 'https://schema.org/InStock',
                       'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': t['price'], 'priceCurrency': 'USD', 'referenceQuantity': {'@type': 'QuantitativeValue', 'value': 1, 'unitText': 'person'}}}}

NAV = [('Destinations', None), ('Experiences', 'experiences.html'), ('Itineraries', 'itineraries.html'), ('When to go', 'when-to-go.html'), ('About', 'about.html'), ('Contact', 'contact.html')]

def header(cur):
    dd = ''.join(f'<li><a href="{k}.html"{" aria-current=page" if cur == k else ""}>{c["name"]} <small>{e(c["tagline"].split(",")[0])}</small></a></li>' for k, c in COUNTRIES.items())
    links = ''
    for label, href in NAV:
        if href is None:
            links += f'<div class="dd"><button type="button" aria-expanded="false">Destinations</button><ul>{dd}</ul></div>'
        else:
            links += f'<a href="{href}"{" aria-current=page" if cur == href else ""}>{label}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<div class="topbar"><div class="wrap"><span><a href="tel:{PHONE_RAW}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></span><span class="hide-s">{BASE}{', Kenya' if BASE != 'Kenya' else ''} · Open 8:00am to 5:00pm · 24/7 support on safari</span></div></div>
<header class="site-head"><div class="wrap">
<a class="logo" href="index.html" aria-label="{BRAND} home"><b>African Nature Trek <i>Safaris</i></b><small>East & Southern Africa</small></a>
<button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span></button>
<nav id="nav" class="nav" aria-label="Main">{links}<a class="btn clay" href="contact.html">Plan my safari</a>
<div class="nav-extra"><span>Talk to a safari planner</span><a href="tel:{PHONE_RAW}">{PHONE}</a><a href="{WA}" rel="noopener">Chat on WhatsApp</a><a href="mailto:{EMAIL}">{EMAIL}</a></div></nav>
</div></header>'''

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.8-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.1 5.1 0 0 0 1.1 2.7 11.7 11.7 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3z"/></svg>'

def footer():
    dest = ''.join(f'<li><a href="{k}.html">{c["name"]} safaris</a></li>' for k, c in COUNTRIES.items())
    tr = ''.join(f'<li><a href="{t["id"]}.html">{e(t["title"])}</a></li>' for t in TRIPS[:5])
    soc = ''.join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in SOCIAL.items())
    return f'''<footer class="site-foot"><div class="wrap grid">
<div><a class="logo" href="index.html"><b>African Nature Trek <i>Safaris</i></b><small>East & Southern Africa</small></a>
<p class="mt">Private, custom and tailor-made safaris in Kenya, Tanzania, Rwanda and Uganda, planned by a Kenyan team.</p>
{f'<p><a class="link" href="{NEWS}" rel="noopener">Join our mailing list</a></p>' if NEWS else ''}</div>
<div><h2>Destinations</h2><ul>{dest}<li><a href="when-to-go.html">When to go</a></li></ul></div>
<div><h2>Itineraries</h2><ul>{tr}<li><a href="itineraries.html">All itineraries</a></li><li><a href="experiences.html">Experiences</a></li></ul></div>
<div><h2>Contact</h2><ul><li>{BASE}{', Kenya' if BASE != 'Kenya' else ''}</li><li><a href="tel:{PHONE_RAW}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{WA}" rel="noopener">WhatsApp us</a></li></ul>{f'<h2 class="mt">Follow</h2><ul>{soc}</ul>' if soc else ''}</div>
</div><div class="wrap base"><span>© 2026 African Nature Trek Safaris | All rights reserved</span><span><a href="about.html">About</a> · <a href="contact.html">Contact</a> · <a href="credits.html">Photo credits</a> · <a href="sitemap.xml">Sitemap</a></span></div></footer>
<a class="wa" href="{WA}" rel="noopener" aria-label="Chat with us on WhatsApp"><span class="wa-ico">{WA_SVG}</span><span class="wa-txt">Chat with us</span></a>
<script src="js/main.js" defer></script>'''

def page(fname, title, desc, body, cur='', graph=(), og_img='og-african-nature-trek.jpg', preload=None):
    url = SITE + ('' if fname == 'index.html' else fname)
    graph = [ORG, {'@type': 'WebSite', '@id': SITE + '#website', 'url': SITE, 'name': BRAND, 'publisher': {'@id': SITE + '#organization'}}] + list(graph)
    pre = f'<link rel="preload" as="image" href="images/{preload}.webp" fetchpriority="high">' if preload else ''
    search = 'A premium multi-page safari website for African Nature Trek Safaris, a Kenyan tour operator, covering Kenya, Tanzania, Rwanda and Uganda. Visitors browse destinations, detailed day-by-day itineraries, in-depth park guides, a travel-by-month guide, safari cost and planning guides and an enquiry form. Photo-led editorial look in earth brown, sand and red-earth accents, like a luxury safari travel agency site.'
    html_ = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="claude:search" content="{e(search)}">
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#2b1f18">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{BRAND}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}images/{og_img}">
<meta property="og:locale" content="en_GB">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}images/{og_img}">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jost:ital,wght@0,100..900;1,100..900&family=Noto+Serif+TC:wght@500..700&display=swap">
<link rel="stylesheet" href="css/style.css">
{pre}
{ld({"@context": "https://schema.org", "@graph": graph})}
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    html_ = re.sub(r'<div class="head"><div><span class="eyebrow"([^>]*)>([^<]+)</span>', lambda m: f'<div class="head" data-wm="{m.group(2)}"><div><span class="eyebrow"{m.group(1)}>{m.group(2)}</span>', html_)
    open(OUT + fname, 'w').write(html_)
    SITEMAP.append((url, fname))

SITEMAP = []

def hero(imgname, alt, eyebrow, h1, lead, cta='', crumbs=None, short=False, credit=''):
    cr = ''
    if crumbs:
        cr = '<ol class="crumbs">' + ''.join(f'<li>{"<a href=" + chr(34) + u + chr(34) + ">" + e(n) + "</a>" if u else e(n)}</li>' for n, u in crumbs) + '</ol>'
    return f'''<section class="hero{" short" if short else ""}">{img(imgname, alt, eager=True)}<div class="wrap">{cr}<span class="eyebrow">{e(eyebrow)}</span><h1>{h1}</h1><p class="lead">{lead}</p>{cta}</div></section>'''

def trip_card(t, h='h3'):
    nights = t["days"] - 1
    return f'''<a class="trip" href="{t["id"]}.html" data-c="{" ".join(t["countries"]) + (" multi" if len(t["countries"]) > 1 else "")}" data-s="{t["style"].lower()}" data-d="{dur_band(t["days"])}"><figure>{img(t["img"], t["img_alt"])}<span>{t["style"]}</span></figure>
<div class="body"><small class="ctry">{e(cname(t))} · {nights} nights</small><{h}>{e(t["title"])}</{h}><p class="route">{" → ".join(e(x) for x in t["route"])}</p><div class="foot"><div><small>From</small> <b>${t["price"]:,}</b> <small>pp</small></div><em>View trip <span aria-hidden="true">→</span></em></div></div></a>'''

def months_rows(keys, link=True):
    head = '<div class="mrow mhead"><b></b>' + ''.join(f'<i>{m[0] if False else m}</i>' for m in MONTHS) + '</div>'
    lab = {2: 'Best', 1: 'Good', 0: 'Rainy'}
    rows = ''
    for k in keys:
        c = COUNTRIES[k]
        name = f'<a href="{k}.html">{c["name"]}</a>' if link else f'<b>{c["name"]}</b>'
        rows += f'<div class="mrow">{name}' + ''.join(f'<i class="m{v}" title="{MONTHS[i]}: {lab[v]}">{lab[v]}</i>' for i, v in enumerate(c['best'])) + '</div>'
    key = '<div class="key"><span><i class="m2"></i>Best: dry, peak game viewing</span><span><i class="m1"></i>Good: shoulder season, fewer vehicles</span><span><i class="m0"></i>Rainy: long or short rains, some lodges close</span></div>'
    return f'<div class="months" role="table" aria-label="Best months to travel">{head}{rows}</div>{key}'

def faq_html(faq):
    return '<div class="faq">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in faq) + '</div>'

def cta_band(h2='Tell us how you want to travel', lead='Share your dates, group and wish list. We reply with a written itinerary and a clear price, usually within one working day.', image='safari-camp'):
    return f'''<section class="cta-band">{img(image, 'Safari tents among acacia trees in a Kenyan conservancy')}<div class="wrap"><span class="eyebrow" style="color:#d9d49e">Plan your safari</span><h2>{h2}</h2><p class="lead">{lead}</p><div class="cta"><a class="btn clay" href="contact.html">Start my enquiry</a><a class="btn ghost" href="{WA}" rel="noopener">WhatsApp {PHONE}</a></div></div></section>'''

# ---------------------------------------------------------------- pages
def home():
    dest = ''.join(f'''<a class="dest" href="{k}.html"><figure>{img(c["card"], c["alt_card"], sizes="25vw")}</figure><div><h3>{c["name"]}</h3><p>{e(c["tagline"])}.</p><p class="when">Best: {e(c["facts"][0][1])}</p><span class="more">Explore {c["name"]} <span aria-hidden="true">→</span></span></div></a>''' for k, c in COUNTRIES.items())
    trips = ''.join(trip_card(t) for t in [TRIP[x] for x in ['classic-kenya-safari', 'serengeti-migration-safari', 'uganda-gorillas-chimpanzees-safari']])
    exp = ''.join(f'<a href="experiences.html"><figure>{img(i, alt)}</figure><h3>{e(n)}</h3><p>{e(d)}</p></a>' for n, i, alt, d in EXPERIENCES)
    import json as _j
    m0 = int(TODAY[5:7]) - 1
    live_data = [[m, w, k, why, PG[k]['img']] for m, w, k, why in LIVE]
    lm, ls, lk, lw, li = live_data[m0]
    body = f'''
<section class="hero cine">{img('hero-mara-crossing', 'Wildebeest crossing the Mara River during the Great Migration', eager=True)}<div class="wrap">
<span class="eyebrow">Kenya · Tanzania · Rwanda · Uganda</span>
<h1>Private safaris in East Africa, <em>planned by Kenyans</em></h1>
<p class="lead">The Mara's big cats, elephants under Kilimanjaro, gorillas in the mist. Your route, your pace, your own guide.</p>
<div class="cta"><a class="btn clay" href="contact.html">Plan my safari</a><a class="btn ghost" href="itineraries.html">See the itineraries</a></div></div></section>
<div class="wrap finder"><form id="finder" aria-label="Find a safari">
<label for="f-dest">Destination<select id="f-dest"><option value="all">All of East Africa</option>{"".join(f'<option value="{k}">{c["name"]}</option>' for k,c in COUNTRIES.items())}</select></label>
<label for="f-len">Length<select id="f-len"><option value="all">Any length</option><option value="short">Up to 7 days</option><option value="medium">8 to 10 days</option><option value="long">11 days or more</option></select></label>
<label for="f-veh">Style<select id="f-veh"><option value="all">Any style</option><option value="classic">Classic</option><option value="family">Family</option><option value="adventure">Adventure</option><option value="honeymoon">Honeymoon</option><option value="beach">Bush and beach</option></select></label>
<button class="btn clay" type="submit">Find itineraries</button></form></div>

<section class="band intro" aria-labelledby="intro-h"><div class="wrap rv">
<span class="eyebrow">Who we are</span>
<h2 id="intro-h">We plan the route, the camps and the guide who meets you at the airport. <em>You just go.</em></h2>
<ul class="intro-stats">
<li><b><span data-count="4">4</span></b>countries</li>
<li><b><span data-count="{len(TRIPS)}">{len(TRIPS)}</span></b>tailor-made itineraries</li>
<li><b><span data-count="100">100</span>%</b>private vehicle and guide</li>
<li><b>24/7</b>support on safari</li>
</ul></div></section>

<section class="band sand" aria-labelledby="dest-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Destinations</span><h2 id="dest-h">Four countries, <em>one team</em></h2></div><p class="lead">Kenya is home. Tanzania, Rwanda and Uganda are a border away and combine naturally on one trip. <a class="link" href="park-guides.html">Explore {len(PG)} park guides</a></p></div>
<div class="dest-grid">{dest}</div></div></section>

<section class="band" aria-labelledby="trips-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Signature safaris</span><h2 id="trips-h">Three ways <em>to begin</em></h2></div><p class="lead">The classic Kenya circuit, the Serengeti migration and gorillas in Uganda. Every one is a starting point we shape around you.</p></div>
<div class="trip-grid three">{trips}</div>
<p class="center mt"><a class="btn dark" href="itineraries.html">View all {len(TRIPS)} itineraries</a></p></div></section>

<section class="band earth" aria-labelledby="styles-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Safari styles</span><h2 id="styles-h">What kind of <em>safari?</em></h2></div><p class="lead">The migration, gorillas, a first Big Five trip, a family holiday or a honeymoon by the sea. <a class="link" href="safari-styles.html">See all safari styles</a></p></div>
{style_tiles()}</div></section>

<section class="band now" aria-labelledby="now-h" data-live='{e(_j.dumps(live_data))}'><div class="wrap now-grid">
<figure class="rv">{img(li, 'Safari scene in ' + ls, cls='now-img')}</figure>
<div class="rv"><span class="eyebrow">Right now · <span data-live-month>{lm}</span></span>
<h2 id="now-h">This month, go to <em data-live-where>{e(ls)}</em></h2>
<p class="lead" data-live-why>{e(lw)}</p>
<p class="now-links"><a class="btn dark" data-live-link href="{lk}.html">Read the park guide</a><a class="link" href="when-to-go.html#months">Where to go every month</a></p></div></div></section>

<section class="band plan" aria-labelledby="plan-h"><div class="wrap plan-grid">
<div class="plan-intro rv"><span class="eyebrow">Safari planning</span><h2 id="plan-h">Questions people <em>ask us first</em></h2>
<p class="lead">Straight answers from the team that plans and runs your trip. Open one, or <a class="link" href="inspiration.html">browse all our safari ideas</a>.</p>
<figure>{img('safari-camp', 'Safari tents among acacia trees in a Kenyan conservancy')}</figure></div>
<div class="plan-list rv">
<details open><summary>Is this my first safari? Start here</summary><p>Most first safaris are seven to ten days in one or two countries, with two or three nights in each park so you are not packing every morning. Kenya alone, or Kenya with the Serengeti, is the easiest start.</p><a class="link" href="safari-guide.html">Read the first-safari guide</a></details>
<details><summary>When is the best time to go?</summary><p>June to October is dry and the easiest for game viewing across all four countries. January and February are a second dry window, and the Serengeti calving season. April and May bring the long rains and the lowest prices.</p><a class="link" href="when-to-go.html">See where to go each month</a></details>
<details><summary>When can I see the Great Migration?</summary><p>The river crossings usually run from July to October, in the northern Serengeti and the Maasai Mara. Calving happens in the southern Serengeti from January to March.</p><a class="link" href="serengeti-migration-safari.html">View the migration safari</a></details>
<details><summary>What does a safari cost?</summary><p>Park fees, the camp and the vehicle make up most of the price. A private mid-range safari usually runs at about $300 to $450 per person a day, and gorilla permits are extra.</p><a class="link" href="safari-cost.html">See the full cost breakdown</a></details>
<details><summary>Can we bring children?</summary><p>Yes. We choose camps that welcome families, keep drives shorter and add a pool or a beach day. Gorilla trekking has a minimum age of 15.</p><a class="link" href="family-kenya-safari.html">View the family safari</a></details>
<details><summary>Planning a honeymoon?</summary><p>Fewer driving days, smaller camps and a few nights on the Indian Ocean coast. We can fly you between parks where the road would take most of a day.</p><a class="link" href="kenya-honeymoon-safari.html">View the honeymoon safari</a></details>
</div></div></section>'''
    page('index.html', 'Kenya Safari Tours & East Africa Safaris | African Nature Trek Safaris',
         'Private, tailor-made safaris in Kenya, Tanzania, Rwanda and Uganda from a Kenyan safari team: the Maasai Mara, the Serengeti migration, Amboseli and gorilla trekking.',
         body, cur='index.html', preload='hero-mara-crossing',
         graph=[{'@type': 'ItemList', 'name': 'Safari itineraries', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + t['id'] + '.html', 'name': t['title']} for i, t in enumerate(TRIPS)]}])

def destination(k):
    c = COUNTRIES[k]
    facts = ''.join(f'<div><small>{e(a)}</small><b>{e(b)}</b></div>' for a, b in c['facts'])
    parks = ''.join(f'<article>{"<figure>" + img(i, alt) + "</figure>"}<h3>{e(n)}</h3><p>{e(d)}</p></article>' for n, i, alt, d in c['parks'])
    if c['more']:
        parks += '<div class="more">' + ''.join(f'<div><h3>{e(n)}</h3><p>{e(d)}</p></div>' for n, d in c['more']) + '</div>'
    trips = [t for t in TRIPS if k in t['countries']]
    others = [t for t in TRIPS if k not in t['countries']][:3]
    trip_h = f'{c["name"]} itineraries'
    acc = ''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in ACCOM[k])
    prac = ''.join(f'<div><small>{e(a)}</small><p>{e(b)}</p></div>' for a, b in PRACTICAL[k])
    note = '<p class="note mt">Every itinerary is a starting point: we tailor routes, lodges and pace to you.</p>'
    body = hero(c['hero'], c['alt_hero'], f'{c["name"]} safaris', c['h1'], e(c['lead']),
                cta=f'<div class="cta"><a class="btn clay" href="contact.html">Plan {"an" if c["name"][0] in "AEIOU" else "a"} {c["name"]} safari</a><a class="btn ghost" href="#trips">See itineraries</a></div>',
                crumbs=[('Home', 'index.html'), ('Destinations', None), (c['name'], None)], short=True)
    body += f'''
<section class="band" aria-labelledby="ov-h"><div class="wrap">
<span class="eyebrow">Overview</span><h2 id="ov-h">{e(c["tagline"])}</h2>
<div class="facts">{facts}</div></div></section>
<section class="band sand" aria-labelledby="parks-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Where to go</span><h2 id="parks-h">Parks and highlights in {c["name"]}</h2></div></div>
<div class="parks">{parks}</div></div></section>
<section class="band sand" aria-labelledby="w-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">When to go</span><h2 id="w-h">The best time to visit {c["name"]}</h2></div><p class="lead">{e(c["facts"][0][1])} is the most reliable window. Shoulder months bring lower rates and fewer vehicles.</p></div>
{months_rows([k], link=False)}</div></section>
<section class="band" aria-labelledby="acc-h"><div class="wrap"><div class="head"><div><span class="eyebrow">Where you stay</span><h2 id="acc-h">Accommodation in {c["name"]}</h2></div></div><div class="svc">{acc}</div></div></section>
<section class="band earth" aria-labelledby="pr-h"><div class="wrap"><div class="head"><div><span class="eyebrow">Practical information</span><h2 id="pr-h">Before you travel to {c["name"]}</h2></div></div><div class="prac">{prac}</div></div></section>
<section class="band" aria-labelledby="f-h"><div class="wrap split" style="align-items:start">
<div><span class="eyebrow">{c["name"]} questions</span><h2 id="f-h">Good to know</h2></div>{faq_html(c["faq"])}</div></section>
<section class="band sand" id="trips" aria-labelledby="t-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Itineraries</span><h2 id="t-h">{trip_h}</h2></div></div>
<div class="trip-grid">{"".join(trip_card(t) for t in trips)}</div>{note}</div></section>
<section class="band" aria-labelledby="o-h"><div class="wrap"><div class="head"><div><span class="eyebrow">Combine it</span><h2 id="o-h">Add another country</h2></div></div>
<div class="trip-grid">{"".join(trip_card(t) for t in others)}</div></div></section>
{cta_band(h2=f'Plan your {c["name"]} safari')}'''
    graph = [crumbs_ld([('Home', ''), (c['name'] + ' safaris', k + '.html')]), faq_ld(c['faq']),
             {'@type': 'TouristDestination', 'name': c['name'], 'description': c['lead'], 'url': SITE + k + '.html',
              'image': SITE + 'images/' + c['hero'] + '.webp',
              'includesAttraction': [{'@type': 'TouristAttraction', 'name': p[0]} for p in c['parks']] + [{'@type': 'TouristAttraction', 'name': p[0]} for p in c['more']]}]
    page(k + '.html', c['title'], c['desc'], body, cur=k, graph=graph, preload=c['hero'])

def trip(t):
    stops = ''.join(f'''<li><small>{e(lbl)}</small><h3>{e(place)}</h3><p>{e(txt)}</p>{f'<p class="stay">{e(stay)}</p>' if stay else ''}</li>''' for lbl, place, txt, stay in t['stops'])
    tags = ''.join(f'<li>{e(x)}</li>' for x in t['tags'])
    incl = t.get('incl', INCL) + t.get('extra', [])
    parks = ''.join(f'''<article><figure>{img(PARKS[n][2], PARKS[n][3])}</figure><small class="ctry">{e(COUNTRIES[PARKS[n][0]]["name"])}</small><h3>{e(n)}</h3><p>{e(PARKS[n][4])}</p><a class="link" href="{PARKS[n][0]}.html">Explore {e(COUNTRIES[PARKS[n][0]]["name"])}</a></article>''' for n in t['parks'] if n in PARKS)
    related = [x for x in TRIPS if x['id'] != t['id'] and (set(x['countries']) & set(t['countries']) or x['style'] == t['style'])][:3]
    first = t['countries'][0]
    body = hero(t['img'], t['img_alt'], f'{t["days"]} days · {t["style"]} · {cname(t)}', e(t['title']), e(" → ".join(t["route"])) + '. ' + e(t['summary']),
                cta=f'<ul class="tags light">{tags}</ul>',
                crumbs=[('Home', 'index.html'), ('Itineraries', 'itineraries.html'), (t['title'], None)], short=True)
    body += f'''
<section class="band"><div class="wrap trip-top"><div>
<span class="eyebrow">Day by day</span><h2>Your journey</h2>
<ol class="stops">{stops}</ol>
<h2 class="mt">What is included</h2>
<div class="incl"><ul class="yes">{"".join(f"<li>{e(x)}</li>" for x in incl)}</ul><div><p class="note">{e(EXCL_NOTE)}</p><p class="note">{e(CHILD)}</p></div></div>
</div>
<aside class="price-card"><h2>Trip summary</h2>
<dl class="sum"><div><dt>Duration</dt><dd>{t["days"]} days</dd></div><div><dt>Style</dt><dd>{t["style"]}</dd></div><div><dt>Countries</dt><dd>{e(cname(t))}</dd></div><div><dt>Price</dt><dd>From ${t["price"]:,} per person</dd></div></dl>
<a class="btn clay" href="contact.html#{t["id"]}">Plan this safari</a><a class="btn ghost" style="color:var(--earth)" href="{WA}" rel="noopener">Enquire on WhatsApp</a>
<p class="note mt">Guide price per person sharing for a private trip. We confirm lodges and the exact price for your dates in writing.</p></aside>
</div></section>
<section class="band sand" aria-labelledby="pk-h"><div class="wrap"><div class="head"><div><span class="eyebrow">On this route</span><h2 id="pk-h">Parks you will visit</h2></div></div><div class="parks">{parks}</div></div></section>
<section class="band" aria-labelledby="rl-h"><div class="wrap"><div class="head"><div><span class="eyebrow">More journeys</span><h2 id="rl-h">You may also like</h2></div></div>
<div class="trip-grid">{"".join(trip_card(x) for x in related)}</div></div></section>
{cta_band(h2='Make this journey yours', lead='Add nights, change lodges, add the beach or another country. Tell us what you have in mind.')}'''
    desc = f'{t["days"]}-day {t["style"].lower()} safari in {cname(t)}: ' + ' → '.join(t['route']) + f'. Private, tailor-made, from ${t["price"]:,} per person.'
    page(t['id'] + '.html', f'{t["title"]}: {t["days"]}-Day {cname(t)} Safari | African Nature Trek Safaris', desc, body, cur='itineraries.html', preload=t['img'],
         graph=[crumbs_ld([('Home', ''), ('Itineraries', 'itineraries.html'), (t['title'], t['id'] + '.html')]), trip_ld(t)])

def itineraries():
    f = lambda k, v, label, on=False: f'<button type="button" data-k="{k}" data-v="{v}" aria-pressed="{str(on).lower()}">{label}</button>'
    grp = lambda name, items: f'<div class="fgroup"><span>{name}</span><div class="filters" role="group" aria-label="{name}">{items}</div></div>'
    filters = grp('Destination', f('c', 'all', 'All', True) + ''.join(f('c', k, COUNTRIES[k]['name']) for k in ORDER) + f('c', 'multi', 'Multi-country'))
    filters += grp('Style', f('s', 'all', 'All', True) + ''.join(f('s', x.lower(), x) for x in STYLES))
    filters += grp('Duration', f('d', 'all', 'Any', True) + f('d', 's', 'Up to 7 days') + f('d', 'm', '8 to 10 days') + f('d', 'l', '11 days or more'))
    body = hero('savanna-storks', 'Lone acacia on the open plains of the Maasai Mara', 'Safari itineraries', 'Tailor-made safari itineraries <em>in East and Southern Africa</em>',
                f'{len(TRIPS)} journeys across Kenya, Tanzania, Uganda, Rwanda, South Africa, Botswana, Victoria Falls and Namibia. Each one is a starting point we shape around you.',
                crumbs=[('Home', 'index.html'), ('Itineraries', None)], short=True)
    body += f'''<section class="band"><div class="wrap"><div class="ffilters">{filters}</div>
<p class="note" id="trip-count" aria-live="polite"></p>
<div class="trip-grid" id="trip-list">{"".join(trip_card(t, "h2") for t in TRIPS)}</div>
<p class="note mt">Prices are guide prices per person sharing, for a private safari. They vary with season, group size and lodge choice.</p></div></section>
{cta_band(h2='Not finding your perfect journey?', lead='Every itinerary we show is just a starting point. We design fully custom safaris around your dates, interests, budget and travel style.')}'''
    page('itineraries.html', 'Safari Itineraries: East & Southern Africa | African Nature Trek Safaris',
         f'{len(TRIPS)} tailor-made safari itineraries in East and Southern Africa: Kenya, Tanzania, Uganda, Rwanda, South Africa, Botswana, Victoria Falls and Namibia, from classic Kenya to the Okavango Delta.',
         body, cur='itineraries.html', preload='savanna-storks',
         graph=[crumbs_ld([('Home', ''), ('Itineraries', 'itineraries.html')]), {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': n + 1, 'item': trip_ld(t)} for n, t in enumerate(TRIPS)]}])

def experiences():
    cards = ''.join(f'''<article><figure>{img(i, alt)}</figure><small class="ctry">{e(where)}</small><h3>{e(n)}</h3><p>{e(d)}</p></article>''' for n, i, alt, d, where in EXP_FULL)
    body = hero('game-drive', 'Open safari vehicle parked under trees', 'Safari experiences', 'Experiences <em>beyond the game drive</em>',
                'Track gorillas through misty forest, float over the Mara at dawn, glide past hippos on the Nile or walk with a Maasai guide. Mix and match them into any itinerary.',
                crumbs=[('Home', 'index.html'), ('Experiences', None)], short=True)
    body += f'''<section class="band"><div class="wrap"><div class="head"><div><span class="eyebrow">Ways to explore</span><h2>Choose your experiences</h2></div><p class="lead">Every experience below can be added to a African Nature Trek Safaris itinerary.</p></div>
<div class="parks">{cards}</div></div></section>
<section class="band earth"><div class="wrap split"><div><span class="eyebrow">Featured experience</span><h2>Gorilla trekking</h2>
<p class="lead">Few hours compare to the one you spend with a mountain gorilla family. Rangers lead small groups of up to eight through the forests of Bwindi in Uganda or Volcanoes in Rwanda.</p>
<p>We secure permits months in advance, book lodges near your trailhead and arrange porters. Gorilla trekking is open to ages 15 and over. Permits cost US$1,500 in Rwanda and US$800 in Uganda (2026).</p>
<p><a class="btn clay" href="uganda-gorillas-chimpanzees-safari.html">See a gorilla itinerary</a></p></div><figure>{img('gorilla-trekking', 'Mountain gorilla among forest leaves')}</figure></div></section>
<section class="band sand"><div class="wrap"><div class="head"><div><span class="eyebrow">Why African Nature Trek Safaris</span><h2>Experiences, arranged properly</h2></div></div><div class="why">{"".join(f"<div><h3>{e(a)}</h3><p>{e(b)}</p></div>" for a, b in WHY[:3])}</div></div></section>
{cta_band(h2='Build your experience list', lead='Tell us what you would love to do and we will build the route around it.')}'''
    page('experiences.html', 'Safari Experiences in East Africa: Gorillas, Balloons, Game Drives | African Nature Trek Safaris',
         'Gorilla and chimpanzee trekking, hot-air balloon safaris, game drives, boat safaris, walking and Maasai cultural visits in Kenya, Tanzania, Uganda and Rwanda.',
         body, cur='experiences.html', preload='game-drive', graph=[crumbs_ld([('Home', ''), ('Experiences', 'experiences.html')])])

def when():
    notes = [('January and February','Dry, hot and excellent across Kenya and Tanzania. Calving season in the southern Serengeti. A good gorilla window in Rwanda and Uganda.'),
             ('March to May','The long rains, heaviest in April and May. Fewer vehicles and lower lodge rates; some forest trails are muddy and a few camps close.'),
             ('June to October','The classic safari season. Dry, cool mornings, animals gather at water. The Great Migration reaches the Maasai Mara from about July. Book early.'),
             ('November and December','The short rains bring green landscapes, newborn animals and migrant birds, usually as afternoon showers. Busy again over Christmas.')]
    faq = [('What is the best month for a Kenya safari?','July to October for the Great Migration in the Maasai Mara, or January to February for dry, warm weather with fewer crowds.'),
           ('Can I go on safari in the rainy season?','Yes. Rain usually falls in short bursts, the parks are green and quiet and rates are lower. We choose parks and lodges that work well in wet months.'),
           ('When is the best time for gorilla trekking?','June to September and December to February are drier, which makes the hikes easier. Gorillas can be trekked all year.')]
    body = hero('tanzania-hero', 'Sunset over acacia trees in the Serengeti', 'Best time to travel', 'When to go on safari <em>in East Africa</em>',
                'East Africa has two rainy seasons and two dry ones. Here is how they play out in Kenya, Tanzania, Rwanda and Uganda, and where to go each month.',
                crumbs=[('Home', 'index.html'), ('When to go', None)], short=True)
    body += f'''<section class="band"><div class="wrap"><div class="head"><div><span class="eyebrow">Month by month</span><h2>Safari calendar</h2></div><p class="lead">Broad patterns only: weather varies year to year. Tell us your dates and we will suggest the best parks for them.</p></div>
{months_rows(COUNTRIES)}<div class="notes">{"".join(f"<article><h3>{e(a)}</h3><p>{e(b)}</p></article>" for a, b in notes)}</div></div></section>
<section class="band sand"><div class="wrap split" style="align-items:start"><div><span class="eyebrow">Questions</span><h2>Timing your trip</h2></div>{faq_html(faq)}</div></section>
{cta_band()}'''
    page('when-to-go.html', 'Best Time for a Safari in Kenya, Tanzania, Rwanda & Uganda | African Nature Trek Safaris',
         'Month-by-month guide to the best time to visit Kenya, Tanzania, Rwanda and Uganda: Great Migration timing, dry and rainy seasons, and the best months for gorilla trekking.',
         body, cur='when-to-go.html', preload='tanzania-hero', graph=[crumbs_ld([('Home', ''), ('When to go', 'when-to-go.html')]), faq_ld(faq)])

def about():
    why = ''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in WHY)
    body = hero('kenya-red-road', 'Red earth road through Tsavo East National Park', 'About us', 'A Kenyan safari company, <em>built on local knowledge</em>',
                f'African Nature Trek Safaris plans private, custom and tailor-made safaris across Kenya and East Africa from our base in {BASE}.',
                crumbs=[('Home', 'index.html'), ('About', None)], short=True)
    body += f'''<section class="band"><div class="wrap split"><div class="prose"><span class="eyebrow">Our story</span><h2>Safaris designed around you</h2>
<p class="lead">We are local experts who know Kenya\'s parks, lodges and roads first-hand, and we use that knowledge to design each safari around a traveller\'s goals and the type of group they are.</p>
<p>Some guests want to see the Maasai Mara\'s big cats for the first time. Others want Amboseli\'s elephants, a quiet week in Tsavo after the beach, or a gorilla trek in Rwanda or Uganda. Whatever the plan, our trips are private: your own vehicle, your own driver-guide and your own pace.</p>
<p>We keep prices clear. Every itinerary shows a guide price per person, and your written quote lists what is included, from park fees to full board and game drives.</p></div>
<figure>{img('amboseli-elephants', 'Elephant mother and calf in Amboseli National Park')}</figure></div></section>
<section class="band sand"><div class="wrap"><div class="head"><div><span class="eyebrow">What we stand for</span><h2>Why travel with us</h2></div></div><div class="why">{why}</div></div></section>
{cta_band()}'''
    page('about.html', f'About African Nature Trek Safaris | Local Safari Experts in {BASE}',
         'African Nature Trek Safaris is a Kenyan safari company planning private and tailor-made safaris in Kenya, Tanzania, Rwanda and Uganda.',
         body, cur='about.html', preload='kenya-red-road', graph=[crumbs_ld([('Home', ''), ('About', 'about.html')])])

def contact():
    opts = '<option value="">Not sure yet, help me choose</option>' + ''.join(f'<option value="{t["id"]}">{e(t["title"])} ({t["days"]} days)</option>' for t in TRIPS)
    chips = ''.join(f'<label><input type="checkbox" name="countries" value="{c["name"]}"{" checked" if k == "kenya" else ""}>{c["name"]}</label>' for k, c in COUNTRIES.items())
    body = hero('safari-camp', 'Safari tents among acacia trees in a Kenyan conservancy', 'Plan your safari', 'Start planning <em>with us</em>',
                'Tell us a little about your trip. We reply with a written itinerary and price, usually within one working day.',
                crumbs=[('Home', 'index.html'), ('Contact', None)], short=True)
    body += f'''<section class="band"><div class="wrap contact-grid"><div class="form-panel">{img("amboseli-elephants", "", cls="wm")}
<h2>Contact us by <em>sending a message</em></h2>
<form id="enquiry" class="form" novalidate>
<label for="e-name">Full name<input id="e-name" name="name" autocomplete="name" required></label>
<label for="e-email">Email<input id="e-email" name="email" type="email" autocomplete="email" required></label>
<label for="e-phone">Phone or WhatsApp<input id="e-phone" name="phone" type="tel" autocomplete="tel"></label>
<label for="e-trip">Safari<select id="e-trip" name="trip">{opts}</select></label>
<fieldset class="full"><legend>Destinations</legend><div class="chips">{chips}</div></fieldset>
<label for="e-month">Travel month<input id="e-month" name="month" type="month"></label>
<label for="e-nights">Nights<input id="e-nights" name="nights" type="number" min="1" max="30" value="6"></label>
<label for="e-adults">Adults<input id="e-adults" name="adults" type="number" min="1" max="40" value="2" required></label>
<label for="e-children">Children (13 and under)<input id="e-children" name="children" type="number" min="0" max="20" value="0"></label>
<label for="e-vehicle">Vehicle<select id="e-vehicle" name="vehicle"><option>4x4 jeep</option><option>Safari minibus</option><option>No preference</option></select></label>
<label for="e-budget">Budget per person<select id="e-budget" name="budget"><option>Under $1,500</option><option selected>$1,500 to $2,500</option><option>$2,500 to $4,000</option><option>Over $4,000</option></select></label>
<label class="full" for="e-msg">Anything else?<textarea id="e-msg" name="message" placeholder="Celebrations, interests, dietary needs, beach days…"></textarea></label>
<div class="full"><button class="btn clay" type="submit">Prepare my enquiry</button></div>
</form>
<div class="sent" id="sent" role="status"><h3>Your enquiry is ready to send</h3><p>Send it to our team on WhatsApp or by email ({EMAIL}). Nothing has been sent yet.</p><pre id="sent-text"></pre>
<div class="row"><a class="btn clay" id="sent-wa" href="{WA}" rel="noopener">Send on WhatsApp</a><a class="btn dark" id="sent-mail" href="mailto:{EMAIL}">Send by email</a><button class="btn ghost" style="color:var(--earth)" type="button" id="sent-copy">Copy text</button></div></div>
</div>
<aside><div class="contact-card"><h2 style="font-size:1.5rem">Talk to us</h2><dl>
<dt>Phone and WhatsApp</dt><dd><a href="tel:{PHONE_RAW}">{PHONE}</a></dd>
<dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
<dt>Office</dt><dd>{BASE}{', Kenya' if BASE != 'Kenya' else ''}</dd>
<dt>Hours</dt><dd>8:00am to 5:00pm, with 24/7 support for guests on safari</dd>
{('<dt>Social</dt><dd>' + " · ".join(f'<a href="{u}" rel="noopener">{n}</a>' for n, u in SOCIAL.items()) + '</dd>') if SOCIAL else ''}</dl></div>
<div class="faq mt">{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in FAQ_HOME[1:4])}</div></aside></div></section>'''
    page('contact.html', 'Contact African Nature Trek Safaris | Plan Your Safari',
         f'Plan a private safari in Kenya, Tanzania, Rwanda or Uganda. Call or WhatsApp {PHONE}, email {EMAIL}, or send an enquiry. Office in {BASE}.',
         body, cur='contact.html', preload='safari-camp',
         graph=[crumbs_ld([('Home', ''), ('Contact', 'contact.html')]), {'@type': 'ContactPage', 'url': SITE + 'contact.html', 'about': {'@id': SITE + '#organization'}}])

def credits():
    rows = [l for l in open(OUT + 'IMAGE-CREDITS.md').read().splitlines() if l.startswith('| `')]
    import re
    def md(s):
        return re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{e(m.group(2))}" rel="noopener">{e(m.group(1))}</a>', e(s, quote=False).replace('&amp;', '&')) if s else ''
    trs = ''
    for l in rows:
        cells = [x.strip() for x in l.strip().strip('|').split('|')]
        trs += '<tr>' + ''.join(f'<td>{md(x.strip("`"))}</td>' for x in cells) + '</tr>'
    body = f'''<section class="band"><div class="wrap prose" style="max-width:none"><span class="eyebrow">Photo credits</span><h1 style="font-size:clamp(2rem,1.5rem + 2vw,3rem)">Photography</h1>
<p class="lead">Photos on this site are licensed under Creative Commons Attribution 2.0. Thank you to the photographers below.</p>
<div class="scroll"><table class="ptable"><tr><th>File</th><th style="text-align:left">Photographer</th><th style="text-align:left">Title</th><th style="text-align:left">Source</th></tr>{trs}</table></div></div></section>'''
    page('credits.html', 'Photo Credits | African Nature Trek Safaris', 'Photography credits for the African Nature Trek Safaris website.', body)

def not_found():
    body = hero('kenya-red-road', 'Red earth road through Tsavo East National Park', 'Page not found', 'This track <em>goes nowhere</em>',
                'The page you were looking for has moved. Try our itineraries or destinations instead.',
                cta='<div class="cta"><a class="btn clay" href="itineraries.html">View itineraries</a><a class="btn ghost" href="index.html">Home</a></div>', short=True)
    page('404.html', 'Page not found | African Nature Trek Safaris', 'This page could not be found.', body)
    SITEMAP.pop()


# ================================================================ v4: Go2Africa-style depth + animation hooks
# ================================================================ SOUTHERN AFRICA (Dec 2026)
# PLACEHOLDER IMAGES: no Southern Africa photos yet (image hosts blocked). Generic wildlife shots
# with neutral alt text stand in; swap the image names in SA_IMG when real photos arrive.
SA_IMG = {
 'south-africa-hero': ('lions-resting', 'Lions resting in long grass'),
 'south-africa-card': ('rhino-family', 'White rhino grazing with a calf'),
 'botswana-hero': ('boat-safari-hippos', 'Hippos in the water, seen from a safari boat'),
 'botswana-card': ('meru-elephants', 'Elephants gathered near water'),
 'zimzam-hero': ('walking-safari', 'Guests on a guided walking safari'),
 'zimzam-card': ('boat-safari-hippos', 'Hippos in a river, seen on a boat cruise'),
 'namibia-hero': ('tsavo-elephants', 'Elephants coated in dust after a dust bath'),
 'namibia-card': ('savanna-storks', 'Open plains under a wide sky'),
}
def _si(k): return SA_IMG[k]

for _k in COUNTRIES: COUNTRIES[_k].setdefault('region', 'east')

COUNTRIES['south-africa'] = dict(name='South Africa', region='south', hero=_si('south-africa-hero')[0], card=_si('south-africa-card')[0],
   alt_hero=_si('south-africa-hero')[1], alt_card=_si('south-africa-card')[1],
   title='South Africa Safari Tours | Kruger, Sabi Sand & Cape Town',
   desc='Private South Africa safaris: Big Five game drives in the Kruger and the Sabi Sand, Cape Town, Cape Point and the Winelands. Malaria-free options and easy flights.',
   h1='South Africa, <em>the Cape and the Kruger</em>',
   lead='Leopard in the Sabi Sand, the Kruger\'s Big Five, then Table Mountain, Cape Point and the Winelands. South Africa has excellent roads, short flights and lodges at every level, so it is one of the easiest safari countries to plan.',
   tagline='The Kruger, the Sabi Sand and Cape Town',
   best=[1,1,1,1,2,2,2,2,2,2,1,1],
   facts=[('Best time','May to October for game viewing; October to April for Cape Town'),('Ideal length','7 to 12 days'),('Gateways','Johannesburg (JNB), Cape Town (CPT), Skukuza (SZK)'),('Entry','Visa-free for many passports; check yours before travel')],
   parks=[('Kruger National Park and the Sabi Sand','rhino-family','White rhino grazing with a calf','One of Africa\'s great Big Five parks, with private reserves such as the Sabi Sand along its western edge, known for leopard sightings and open-vehicle drives.')],
   more=[('Cape Town and Table Mountain','The cableway or a hike up Table Mountain, the V&A Waterfront and the Bo-Kaap. Most of our South Africa trips start or end here.'),
         ('Cape Point and the peninsula','Chapman\'s Peak Drive, the penguins at Boulders Beach and the cliffs of Cape Point, an easy day from the city.'),
         ('The Cape Winelands','Stellenbosch and Franschhoek, about an hour from Cape Town, for wine tasting and long lunches.'),
         ('The Panorama Route','Blyde River Canyon, God\'s Window and Bourke\'s Luck Potholes, on the escarpment above the Kruger.')],
   faq=[('Is the Kruger malaria-free?','No. The Kruger and the Sabi Sand are low-risk malaria areas, highest in the wet summer months. If you want a malaria-free safari, ask us about Madikwe or the Eastern Cape reserves.'),
        ('Kruger or a private reserve?','The national park is vast and good value, with self-drive and lodges inside. Private reserves such as the Sabi Sand cost more but include open-vehicle drives with a tracker, off-road driving to sightings and very few vehicles.'),
        ('When is the best time to go?','For game viewing, May to October is dry and animals gather at water. For Cape Town, October to April is warm and sunny. Many trips do both and accept a little compromise on one.'),
        ('Can I combine South Africa with East Africa?','Yes. There are direct flights from Johannesburg and Cape Town to Nairobi, so a Kenya safari followed by Cape Town works well.')])

COUNTRIES['botswana'] = dict(name='Botswana', region='south', hero=_si('botswana-hero')[0], card=_si('botswana-card')[0],
   alt_hero=_si('botswana-hero')[1], alt_card=_si('botswana-card')[1],
   title='Botswana Safari Tours | Okavango Delta & Chobe Fly-in Safaris',
   desc='Private Botswana safaris: mokoro trips and walks in the Okavango Delta, elephants and river cruises in Chobe, light-aircraft flights between small camps.',
   h1='Botswana, <em>wild water and elephants</em>',
   lead='The Okavango Delta floods a desert every winter, and Chobe holds some of the largest elephant herds in Africa. Botswana keeps visitor numbers low, so camps are small and you often have sightings to yourself.',
   tagline='The Okavango Delta and Chobe',
   best=[1,1,1,1,2,2,2,2,2,2,1,1],
   facts=[('Best time','May to October, when the Delta floods and animals gather at water'),('Ideal length','6 to 10 days'),('Gateways','Maun (MUB), Kasane (BBK), or by road from Victoria Falls'),('Entry','Visa-free for many passports; check yours before travel')],
   parks=[('Okavango Delta and Moremi','boat-safari-hippos','Hippos in the water, seen from a safari boat','A maze of channels, lagoons and islands where you explore by mokoro dug-out canoe, on foot and by boat, as well as on game drives.'),
          ('Chobe National Park','meru-elephants','Elephants gathered near water','The Chobe riverfront near Kasane, famous for elephant herds at the water and for boat cruises at sunset.')],
   more=[('Khwai and the Moremi woodlands','Private concession land next to Moremi, with night drives and walks.'),
         ('Savute','Dry channel country in the heart of Chobe, known for lion and hyena.'),
         ('The Makgadikgadi Pans','Salt pans with meerkats and zebra migrations in the wet season.'),
         ('Maun','The gateway town on the edge of the Delta, and the start of most flights into the camps.')],
   faq=[('Why does Botswana cost more?','The government keeps tourism low-volume and high-value. Camps are small, many are reached only by light aircraft and the price usually includes all meals, drinks and activities.'),
        ('Is the Okavango Delta reached by road?','Most Delta camps are reached by light aircraft from Maun or Kasane, a flight of 20 to 60 minutes. Here the flights are part of the safari, not a shortcut. Khwai and Chobe can be reached by road.'),
        ('When is the flood in the Okavango?','Rain falls in Angola in summer and reaches the Delta months later, so the water peaks from about June to August, in the dry season. That is the best time for mokoro trips.'),
        ('How strict are the luggage limits?','Light aircraft take soft bags only, usually up to 20 kg per person including hand luggage. We can store extra bags in Maun or Kasane.')])

COUNTRIES['zimbabwe-zambia'] = dict(name='Zimbabwe & Zambia', region='south', hero=_si('zimzam-hero')[0], card=_si('zimzam-card')[0],
   alt_hero=_si('zimzam-hero')[1], alt_card=_si('zimzam-card')[1],
   title='Victoria Falls Tours | Zimbabwe & Zambia Safaris',
   desc='Victoria Falls from Zimbabwe or Zambia: the rainforest walk, sunset cruises on the Zambezi, Chobe day trips and walking safaris. Easy to combine with Botswana or Kenya.',
   h1='Victoria Falls, <em>the smoke that thunders</em>',
   lead='The Zambezi drops more than 100 metres into a narrow gorge on the border between Zimbabwe and Zambia. Two nights here give you the falls, a sunset cruise and an easy hop to Chobe in Botswana.',
   tagline='Victoria Falls and the Zambezi',
   best=[1,1,2,2,2,2,2,2,1,1,1,1],
   facts=[('Best time','March to July for the fullest falls; August to December for clear views and safaris'),('Ideal length','2 to 4 nights, often added to Botswana'),('Gateways','Victoria Falls (VFA), Livingstone (LVI)'),('Entry','Visas for most; the KAZA UniVisa (US$50) covers both countries')],
   parks=[('Victoria Falls','boat-safari-hippos','Hippos in a river, seen on a boat cruise','The falls themselves, the rainforest walk along the gorge, and sunset cruises on the Zambezi above them.')],
   more=[('Livingstone, Zambia','The Zambian side, with Livingstone Island and, in low water, Devil\'s Pool at the edge of the falls.'),
         ('Hwange National Park, Zimbabwe','Zimbabwe\'s largest park, about two hours from Victoria Falls, with big elephant herds.'),
         ('South Luangwa, Zambia','The home of the walking safari, reached by a flight from Lusaka.'),
         ('Lower Zambezi, Zambia','Canoeing past elephants and hippos on the river.')],
   faq=[('Which side of Victoria Falls is better?','Zimbabwe has about three quarters of the falls and the classic rainforest viewpoints. Zambia has Livingstone Island and Devil\'s Pool in low water. With the KAZA UniVisa you can see both.'),
        ('When is the water highest?','The falls are fullest from about March to May, when the spray can hide the view and soak you. From September to December the flow drops, the views are clearer and parts of the Zambian side can run dry.'),
        ('What does it cost to enter the falls?','On the Zimbabwe side the rainforest entry fee for international visitors is US$58 (2026). Our prices include a guided tour with the fee.'),
        ('Can I combine Victoria Falls with Kenya?','Yes. Kenya Airways flies direct from Nairobi to Victoria Falls, so a Maasai Mara safari followed by the falls and Chobe is an easy trip.')])

COUNTRIES['namibia'] = dict(name='Namibia', region='south', hero=_si('namibia-hero')[0], card=_si('namibia-card')[0],
   alt_hero=_si('namibia-hero')[1], alt_card=_si('namibia-card')[1],
   title='Namibia Safari Tours | Sossusvlei, Damaraland & Etosha',
   desc='Private guided Namibia safaris by road: the red dunes of Sossusvlei, Swakopmund, desert-adapted elephants in Damaraland and the waterholes of Etosha.',
   h1='Namibia, <em>desert and wide skies</em>',
   lead='Red dunes at Sossusvlei, the cold Atlantic at Swakopmund, desert-adapted elephants in Damaraland and the white pan of Etosha. Namibia is a road trip on good gravel, with some of the clearest night skies on earth.',
   tagline='Sossusvlei, Damaraland and Etosha',
   best=[1,1,1,1,2,2,2,2,2,2,1,1],
   facts=[('Best time','May to October, dry and cool, with animals at Etosha\'s waterholes'),('Ideal length','10 to 14 days'),('Gateways','Windhoek (WDH), Walvis Bay (WVB)'),('Entry','Visa rules vary by passport; check yours before travel')],
   parks=[('Etosha National Park','tsavo-elephants','Elephants coated in dust after a dust bath','A huge salt pan ringed by waterholes, where elephant, lion, black rhino and giraffe come to drink in the dry months.'),
          ('Sossusvlei and the Namib','savanna-storks','Open plains under a wide sky','The tallest red dunes in the world, Deadvlei\'s dead camelthorn trees and Sesriem Canyon in the Namib-Naukluft park.')],
   more=[('Swakopmund','A small German-era town on the Atlantic, with dune activities, kayaking with seals and Walvis Bay lagoon.'),
         ('Damaraland and Twyfelfontein','Rock engravings thousands of years old and desert-adapted elephants in the dry riverbeds.'),
         ('The Skeleton Coast','Shipwrecks, fog and seal colonies along the northern coast.'),
         ('Windhoek','The small, relaxed capital where most trips begin.')],
   faq=[('Is Namibia a self-drive country?','Many people self-drive, but distances are long and most roads are gravel. A private guide and vehicle means you watch the scenery, not the road, and someone knows where the animals are in Etosha.'),
        ('How far are the drives?','Expect four to six hours on travel days, with stops. We keep at least two nights in each area so that every other day is spent exploring.'),
        ('What are Namibia\'s park fees?','From 1 April 2026, foreign adults pay N$280 a day for Etosha and the Namib-Naukluft park, plus a vehicle fee. Our prices include all park fees.'),
        ('Is Namibia malaria-free?','Most of the central and southern routes, including Sossusvlei and Swakopmund, are malaria-free. Etosha is low risk, mostly in the wet season. Ask your doctor.')])

ORDER[:] = list(ORDER) + ['south-africa', 'botswana', 'zimbabwe-zambia', 'namibia']
PARKS.update({p[0]: (k,) + p for k in ['south-africa', 'botswana', 'zimbabwe-zambia', 'namibia'] for p in COUNTRIES[k]['parks']})

WHY_GO.update({
 'south-africa': [('Leopard country','The Sabi Sand is one of the best places in Africa to see leopard, often at close range from an open vehicle.'),('The Big Five in the Kruger','Lion, leopard, elephant, buffalo and rhino across a park the size of a small country.'),('Cape Town','A city between the mountain and the sea, with food, wine and beaches to match.'),('Easy to travel','Good roads, short domestic flights and lodges at every budget.'),('Malaria-free options','Reserves such as Madikwe and those in the Eastern Cape suit families with young children.')],
 'botswana': [('The Okavango Delta','A flooded desert you explore by mokoro, on foot and by boat, as well as on game drives.'),('Elephants in Chobe','Some of the largest elephant herds in Africa, best seen from a boat on the Chobe River.'),('Small, exclusive camps','Low-volume tourism means few vehicles and small camps.'),('Flying between camps','Light-aircraft flights over the Delta are part of the experience.'),('Wild dog and big cats','Moremi and the private concessions are known for wild dog, lion and leopard.')],
 'zimbabwe-zambia': [('Victoria Falls','One of the largest curtains of falling water on earth.'),('Sunset on the Zambezi','A cruise above the falls, with hippos and elephants on the banks.'),('Easy to combine','An hour from Chobe and a direct flight from Nairobi, Johannesburg or Cape Town.'),('Adventure','Bungee jumping, white-water rafting and helicopter flights over the gorge.'),('Walking safaris','Zambia\'s South Luangwa is where walking safaris began.')],
 'namibia': [('Sossusvlei','Climb red dunes at sunrise and walk into Deadvlei.'),('Etosha\'s waterholes','In the dry months animals come to drink in front of you.'),('Desert-adapted elephants','Elephants that survive in the dry riverbeds of Damaraland.'),('Space and silence','Huge landscapes, very few people and some of the darkest skies anywhere.'),('A road trip','Good gravel roads and small lodges make Namibia ideal for a guided drive.')],
})
ACCOM.update({
 'south-africa': [('Private game lodges','Lodges in the Sabi Sand and other private reserves, with game drives and meals included.'),('Kruger park lodges','Lodges and rest camps inside the national park, the best value.'),('City hotels','Hotels at the V&A Waterfront and in the city centre in Cape Town.'),('Winelands guesthouses','Small guesthouses on wine estates around Stellenbosch and Franschhoek.')],
 'botswana': [('Delta camps','Small tented camps on islands in the Okavango, usually reached by air, with all activities included.'),('Chobe river lodges','Lodges on the Chobe River near Kasane, with boat cruises and game drives.'),('Concession camps','Camps on private land next to Moremi and Chobe, with night drives and walks.'),('Maun lodges','Riverside lodges for the night before you fly into the Delta.')],
 'zimbabwe-zambia': [('Town lodges','Lodges and hotels in Victoria Falls town, within walking distance of the falls.'),('River lodges','Lodges on the Zambezi upstream of the falls, on both sides of the river.'),('Bush camps','Camps in Hwange and South Luangwa for a full safari.'),('Boutique hotels','Small, stylish hotels in Livingstone.')],
 'namibia': [('Desert lodges','Lodges near Sesriem for sunrise at the dunes.'),('Coastal hotels','Hotels in Swakopmund for the Atlantic coast.'),('Damaraland camps','Camps set into the rocks among the mountains of Damaraland.'),('Etosha lodges','Lodges just outside the Etosha gates, with drives inside the park.')],
})
PRACTICAL.update({
 'south-africa': [('Entry','Visa-free for many passports for up to 90 days; check yours before travel.'),('Getting there','OR Tambo (Johannesburg) or Cape Town International, with direct flights from Nairobi.'),('Currency','South African rand (ZAR). Cards are accepted almost everywhere.'),('Language and time','English is widely spoken. South Africa Time, UTC+2.'),('Health','The Kruger is a low-risk malaria area; Cape Town is malaria-free. A yellow fever certificate is needed if you arrive from a yellow fever country, including Kenya.')],
 'botswana': [('Entry','Visa-free for many passports; check yours before travel.'),('Getting there','Fly to Maun or Kasane via Johannesburg, or drive in from Victoria Falls.'),('Currency','Botswana pula (BWP). US dollars are accepted at camps.'),('Language and time','English and Setswana. Central Africa Time, UTC+2.'),('Health','Malaria precautions advised in the north. A yellow fever certificate is needed if you arrive from a yellow fever country.')],
 'zimbabwe-zambia': [('Entry','Visas for most passports; the KAZA UniVisa (US$50) covers Zimbabwe and Zambia and day trips to Chobe.'),('Getting there','Victoria Falls (VFA) or Livingstone (LVI), with direct flights from Nairobi and Johannesburg.'),('Currency','US dollars are widely used in Victoria Falls. Zambia uses the kwacha (ZMW).'),('Language and time','English is widely spoken. Central Africa Time, UTC+2.'),('Health','Malaria precautions advised. A yellow fever certificate may be checked if you arrive from Kenya.')],
 'namibia': [('Entry','Visa rules vary by passport, and some nationalities now need a visa; check before you travel.'),('Getting there','Hosea Kutako International (Windhoek), mostly via Johannesburg or Cape Town.'),('Currency','Namibian dollar (NAD), equal to the rand, which is also accepted.'),('Language and time','English is the official language. Central Africa Time, UTC+2.'),('Health','Sossusvlei and the coast are malaria-free; Etosha is low risk. A yellow fever certificate is needed if you arrive from a yellow fever country.')],
})

def _pg(key, **kw): PG[key] = kw
_pg('kruger', name='Kruger National Park and the Sabi Sand', country='south-africa', img='rhino-family', short='Kruger & Sabi Sand',
  title='Kruger & Sabi Sand Safari Guide: When to Go, Where to Stay | African Nature Trek Safaris',
  desc='Kruger National Park and Sabi Sand safari guide: Big Five, leopard sightings, best time to visit, 2026 conservation fees, lodges and how to get there.',
  h1='The Kruger and the Sabi Sand, <em>Big Five country</em>',
  lead='Nearly two million hectares of bushveld with the Big Five, and along its western edge the private Sabi Sand, where open-vehicle drives with a tracker bring you close to leopard.',
  facts=[('Area','About 19,500 km² of national park, plus private reserves along the western boundary'),('From Johannesburg','About 1 hour by air to Skukuza, or 5 to 6 hours by road'),('Best time','May to October'),('Known for','Leopard, the Big Five, open-vehicle drives')],
  intro=['The Kruger is one of Africa\'s oldest and best-run parks, with tar and gravel roads, rest camps and lodges inside. It suits travellers who want good wildlife at good value, and it is the only major park in Southern Africa where self-drive is easy.',
         'The Sabi Sand shares an unfenced boundary with the Kruger, so the animals move freely between them. Its lodges run drives in open vehicles with a ranger and a tracker, can drive off-road to sightings and limit the number of vehicles at each one. It is known in particular for relaxed leopards.'],
  reasons=[('Leopard','The Sabi Sand is one of the most reliable places in Africa to see leopard, often for long periods.',['Leopards used to vehicles over generations','Off-road driving to sightings in private reserves','Night drives with a spotlight']),
           ('The Big Five','Lion, leopard, elephant, buffalo and rhino all live here, along with wild dog and cheetah.',['Rhino protected by intensive anti-poaching work','Wild dog dens in some years','Over 500 bird species']),
           ('Bush walks','Morning walks with an armed ranger show you tracks, plants and smaller creatures you miss from the vehicle.',['Walks of two to three hours','Offered by most private lodges','Minimum age usually 12']),
           ('The Panorama Route','On the escarpment above the park, the Blyde River Canyon and God\'s Window are an easy half day by road.',['Viewpoints over the canyon','Bourke\'s Luck Potholes','Good on an arrival or departure day'])],
  seasons=[('January to March','Hot and green, with afternoon storms. Many animals have young and birding is excellent, but thick bush makes game harder to spot.'),
           ('April to May','The rains end and the grass starts to thin. Cooler days, good game viewing and fewer visitors.'),
           ('June to October','The dry season and the best time for game. Animals gather at rivers and waterholes and the bush is open.'),
           ('November and December','The first rains and the first young impala. Hot, with fresh green grass.')],
  table=[('Dry, cool mornings, warm days','Hot and humid, with afternoon storms'),('Animals gathered at water, open bush','Newborn animals and migrant birds'),('Busy in school holidays','Quieter, except over Christmas'),('Peak lodge rates','Some lodges offer lower green-season rates')],
  best=[1,1,1,1,2,2,2,2,2,2,1,1],
  tip='May and early June are our favourite: the bush is drying out, the days are mild and lodges are quieter than in August.',
  stay=[('Private lodges in the Sabi Sand','Lodges with all meals and two drives a day included. Arathusa Safari Lodge, overlooking a waterhole, is one we use.'),('Lodges inside the Kruger','Concession lodges in the national park, good value and well placed.'),('Rest camps','Simple SANParks chalets inside the park, the cheapest way to stay.')],
  getting='Airlink flies direct to Skukuza from Cape Town and Johannesburg, and there are flights to Kruger Mpumalanga (Nelspruit) and Hoedspruit. From the airstrip, the lodge transfer takes 30 to 90 minutes. By road, Johannesburg to the Sabi Sand takes about 5 to 6 hours.',
  faq=[('What does the Kruger cost to enter?','From 1 November 2026 the daily conservation fee for international adults is R692 (about US$40). Private reserves such as the Sabi Sand charge their own levy. Our prices include all fees.'),
       ('How many nights do I need?','Three nights in a private reserve gives you six game drives, which is usually enough for the Big Five. Add two nights inside the national park for a broader picture.'),
       ('Kruger or Sabi Sand?','The Sabi Sand is better for leopard and close sightings. The national park is better value and has more variety. Many guests do both.')])

_pg('okavango-delta', name='Okavango Delta and Moremi', country='botswana', img='boat-safari-hippos', short='Okavango Delta',
  title='Okavango Delta Safari Guide: Mokoro, Flood Season & Camps | African Nature Trek Safaris',
  desc='Okavango Delta and Moremi safari guide: mokoro trips, walking, the flood season, best time to visit, park fees, camps and light-aircraft flights from Maun.',
  h1='The Okavango Delta, <em>a flooded desert</em>',
  lead='A river that never reaches the sea spreads into thousands of channels, lagoons and islands in the Kalahari. You explore it by mokoro, on foot and by boat, and fly between camps over the water.',
  facts=[('Area','About 15,000 km² of channels, islands and floodplains'),('From Maun','20 to 45 minutes by light aircraft'),('Best time','June to October'),('Known for','Mokoro trips, walks, wild dog, elephants')],
  intro=['The Okavango River rises in Angola and flows south-east into Botswana, where it spreads out and sinks into the Kalahari sand. The flood arrives months after the rains, so the water is highest in the dry winter months, just when animals need it most.',
         'Most of the Delta is private concessions and the Moremi Game Reserve. Camps are small and many can only be reached by light aircraft, so you see few other people. Water camps focus on mokoro and boat trips. Land camps run game drives and walks.'],
  reasons=[('The mokoro','Glide through the reeds in a dug-out canoe, poled by a local guide, past water lilies, reed frogs and elephants crossing the channels.',['Silent, eye-level with the water','Best from June to September','Run by guides from local communities']),
           ('Walking','Guided walks across islands, tracking animals on foot with an experienced guide.',['Morning walks before it gets hot','Good for birds and tracks','Most camps offer walks']),
           ('Predators','Moremi is known for wild dog, lion and leopard, and for the red lechwe that splash across the floodplains.',['Wild dog packs, especially in winter','Lion prides on the islands','Leopard in the riverine woodland']),
           ('Flying over the Delta','Light-aircraft flights between camps show you the patterns of channels and islands from the air.',['Flights of 20 to 60 minutes','Soft bags, about 20 kg each','Helicopter flights can be added'])],
  seasons=[('December to March','The rainy season. Hot, green and full of young animals, with migrant birds. Water levels are low.'),
           ('April to May','The flood is arriving from Angola. Cooler, with good value rates.'),
           ('June to August','Peak flood and peak season. Cool mornings, the best mokoro trips and animals gathered on the islands.'),
           ('September to November','The water drops and it gets very hot. Excellent game viewing as animals concentrate at the remaining water.')],
  table=[('Dry, cool to hot','Hot and humid, with storms'),('Peak flood, mokoro trips, concentrated game','Green landscapes, young animals, birding'),('Busy and booked well ahead','Quieter, fewer guests'),('Highest rates','Lower green-season rates')],
  best=[1,1,1,1,2,2,2,2,2,2,1,1],
  tip='May and early June catch the first of the flood with lower rates than July and August.',
  stay=[('Water camps','Island camps where activities are mostly by mokoro and boat. Oddballs\' Enclave is one we use.'),('Land camps','Camps in Moremi and the private concessions with game drives and walks.'),('Maun lodges','Riverside lodges in Maun for the night before or after the Delta.')],
  getting='Fly to Maun via Johannesburg, then take a light aircraft to your camp\'s airstrip, usually 20 to 45 minutes. Flights between camps and on to Kasane are booked as part of the safari. Luggage is limited to soft bags of about 20 kg per person.',
  faq=[('What does it cost to enter Moremi?','Under the 2026 tariff, international adults pay BWP 270 (about US$20) a day for Moremi and Chobe. Botswana has announced new fees, so we confirm the rate for your dates. Most Delta camps include fees in their rates.'),
       ('Water camp or land camp?','A water camp gives you the mokoro and quiet channels. A land camp gives you more big game on drives. Two nights in each is the best combination.'),
       ('Is the Delta good for children?','Many camps take children from about 6, some from 12, and mokoro trips have age limits. We choose camps that welcome families.')])

_pg('chobe', name='Chobe National Park', country='botswana', img='meru-elephants', short='Chobe',
  title='Chobe National Park Safari Guide: River Cruises & Elephants | African Nature Trek Safaris',
  desc='Chobe National Park safari guide: elephant herds, Chobe River boat cruises, Savute, best time to visit, park fees, lodges in Kasane and links to Victoria Falls.',
  h1='Chobe, <em>the river of elephants</em>',
  lead='In the dry season thousands of elephants come down to the Chobe River. Seen from a small boat at sunset, with hippos and crocodiles around you, it is one of Africa\'s great sights.',
  facts=[('Area','About 11,700 km²'),('From Victoria Falls','About 1.5 hours by road via the Kazungula border'),('Best time','May to October'),('Known for','Elephants, river cruises, Savute\'s predators')],
  intro=['Chobe\'s riverfront, next to the town of Kasane, is the most visited part of the park. Game drives follow the floodplain, and boat cruises take you close to elephants swimming and drinking, buffalo herds and big crocodiles.',
         'Further south, Savute and Linyanti are wilder and quieter, known for lion and hyena. Because Kasane is so close to Victoria Falls, Chobe is easy to add to a trip there, either for a day or for two or three nights.'],
  reasons=[('Elephants','Chobe has one of the largest elephant populations in Africa, and the herds come to the river in the dry season.',['Herds of a hundred or more at the river','Swimming elephants in the afternoon','Best from July to October']),
           ('River cruises','A small boat puts you at water level with elephants, hippos, crocodiles and water birds.',['Morning and afternoon cruises','Photographic boats with camera mounts available','Sunset over the Namibian floodplain']),
           ('Big cats','Lion hunt buffalo on the floodplains, and Savute is known for its lion and hyena.',['Riverfront drives morning and afternoon','Savute for predators','Leopard in the woodland']),
           ('Easy to combine','An hour and a half from Victoria Falls, and connected by light aircraft to the Okavango Delta.',['Road transfer from Victoria Falls','Day trips from the falls','Flights to the Delta from Kasane'])],
  seasons=[('December to March','Wet and green. Many elephants move inland, but the birding is excellent.'),
           ('April to June','Cooling down, with water still inland. Good value rates.'),
           ('July to October','Dry and hot. Elephant herds crowd the river and game viewing is at its best.'),
           ('November','The first rains, very hot. Herds start moving away from the river.')],
  table=[('Dry, warm to very hot','Hot, with afternoon storms'),('Elephant herds at the river','Green landscapes and migrant birds'),('Busy riverfront','Quiet'),('Highest rates','Lower rates')],
  best=[1,1,1,1,2,2,2,2,2,2,1,1],
  tip='Take an afternoon boat cruise rather than a drive on at least one day. The light and the elephants are best on the water.',
  stay=[('River lodges in Kasane','Lodges on the Chobe River with boat cruises and drives included. Chobe Bakwena Lodge and Chobe Safari Lodge are ones we use.'),('Lodges inside the park','A few lodges inside the park on the riverfront, at a higher price.'),('Savute camps','Camps in the south of the park for a wilder stay.')],
  getting='Kasane has an airport with flights from Johannesburg, and light aircraft connect it with the Okavango Delta. From Victoria Falls it is about an hour and a half by road via the Kazungula border.',
  faq=[('How long should I stay in Chobe?','Two nights gives you two boat cruises and two drives. A day trip from Victoria Falls works if you are short of time.'),
       ('What are the park fees?','Under the 2026 tariff, international adults pay BWP 270 (about US$20) a day. New fees have been announced, so we confirm the rate when you book.'),
       ('Can I do Chobe as a day trip from Victoria Falls?','Yes. A full day with a morning cruise, lunch and an afternoon drive is popular. Staying two nights is better if you can.')])

_pg('victoria-falls', name='Victoria Falls', country='zimbabwe-zambia', img='boat-safari-hippos', short='Victoria Falls',
  title='Victoria Falls Guide: When to Go, Fees, Activities & Where to Stay | African Nature Trek Safaris',
  desc='Victoria Falls travel guide: Zimbabwe or Zambia side, high and low water, 2026 entry fees, sunset cruises, activities, KAZA UniVisa and where to stay.',
  h1='Victoria Falls, <em>Mosi-oa-Tunya</em>',
  lead='The Zambezi drops into a gorge almost 1.7 km wide. Walk the rainforest path opposite the falls, take a sunset cruise upstream, and add Chobe for elephants an hour and a half away.',
  facts=[('Width','About 1.7 km, with a drop of more than 100 metres'),('From Kasane','About 1.5 hours by road'),('Best time','March to July for the fullest flow; August to December for clear views'),('Known for','The falls, Zambezi cruises, adventure activities')],
  intro=['Victoria Falls sits on the border between Zimbabwe and Zambia. Most of the classic viewpoints are on the Zimbabwe side, along a rainforest path facing the falls. The Zambian side gives you Livingstone Island and, when the water is low, Devil\'s Pool on the lip of the falls.',
         'Two nights is the usual stay: a guided tour of the falls, a sunset cruise on the Zambezi, and time for a helicopter flight, rafting in the gorge or a day trip to Chobe in Botswana.'],
  reasons=[('The rainforest walk','A path with sixteen viewpoints facing the falls, through rainforest kept alive by the spray.',['About two hours with a guide','Raincoats needed at high water','Open daily from early morning']),
           ('Sunset on the Zambezi','A cruise on the wide river above the falls, with hippos, crocodiles and elephants on the islands.',['About two and a half hours','Drinks and snacks on board','Departures every afternoon']),
           ('Adventure','The gorge below the falls is famous for white-water rafting, bungee jumping and swings.',['Rafting best from August to December','Bungee from the Victoria Falls Bridge','Helicopter flights over the falls']),
           ('Chobe next door','Elephants and river cruises in Botswana, easy as a day trip or a two-night stay.',['About 1.5 hours by road','KAZA UniVisa allows day trips','Also connects to the Okavango'])],
  seasons=[('January to February','The water is rising after the rains. Hot and humid.'),
           ('March to May','The fullest flow. Thundering water and so much spray that views can be hidden. You will get wet.'),
           ('June to August','Still a strong flow with clearer views. Cool, dry and the most popular time.'),
           ('September to December','Low water. The rock face shows on the Zambian side, Devil\'s Pool opens and rafting is at its best. Very hot by November.')],
  table=[('Full flow, heavy spray','Lower flow, clear views of the gorge'),('Dramatic, you will get soaked','Devil\'s Pool and the best rafting'),('Busy from June to August','Quieter'),('Similar prices all year','Similar prices all year')],
  best=[1,1,2,2,2,2,2,2,1,1,1,1],
  tip='June and July give you strong water with views you can still see through the spray.',
  stay=[('Lodges in town','Hotels and lodges in Victoria Falls town. Ilala Lodge is a ten-minute walk from the falls entrance.'),('River lodges','Lodges on the Zambezi upstream, quieter and with river views.'),('Livingstone hotels','Hotels on the Zambian side, near the falls and the river.')],
  getting='Victoria Falls Airport has direct flights from Johannesburg, Cape Town and Nairobi (Kenya Airways). Livingstone Airport, on the Zambian side, has flights from Johannesburg and Nairobi. Kasane in Botswana is about an hour and a half away by road.',
  faq=[('What does it cost to see the falls?','On the Zimbabwe side the entry fee for international visitors is US$58 (2026). Our prices include a guided tour with the fee.'),
       ('Do I need a visa?','Most visitors need one. The KAZA UniVisa (US$50) covers both Zimbabwe and Zambia and allows day trips to Chobe in Botswana.'),
       ('How many nights do I need?','Two nights is ideal: the falls, a sunset cruise and one activity or a day in Chobe.')])

_pg('etosha', name='Etosha National Park', country='namibia', img='tsavo-elephants', short='Etosha',
  title='Etosha National Park Safari Guide: Waterholes, Season & Lodges | African Nature Trek Safaris',
  desc='Etosha National Park safari guide: floodlit waterholes, black rhino, elephants, the Etosha Pan, best time to visit, 2026 park fees and where to stay.',
  h1='Etosha, <em>the great white place</em>',
  lead='A salt pan you can see from space, ringed by waterholes. In the dry months elephant, lion, black rhino and giraffe come to drink, and all you have to do is wait.',
  facts=[('Area','About 22,900 km², around a 4,800 km² salt pan'),('From Windhoek','About 4.5 to 5 hours by road'),('Best time','June to October'),('Known for','Waterholes, black rhino, elephant, lion')],
  intro=['Etosha is unlike the bush parks of East Africa. Much of it is open, pale grassland and mopane scrub around the great pan, and the wildlife comes to the waterholes, so a good guide parks at the right one and waits.',
         'Stay just outside Andersson Gate in the south or Von Lindequist Gate in the east, or inside at one of the rest camps with a floodlit waterhole, where rhino often come to drink after dark.'],
  reasons=[('The waterholes','Okaukuejo, Halali and Namutoni all have waterholes where animals arrive one after another through the day.',['Elephant herds in the afternoon','Floodlit waterholes at night','Lion waiting for prey']),
           ('Black rhino','Etosha is one of the strongholds of the black rhino, often seen at night at the floodlit waterholes.',['Best seen at Okaukuejo at night','Also white rhino in some areas','Strict protection inside the park']),
           ('The pan','The huge, white salt pan shimmers in the heat and fills with water and flamingos after good rains.',['Viewpoints onto the pan','Flamingos in wet years','Wonderful light at sunset']),
           ('Easy game viewing','Open country and good roads make Etosha a relaxed park, and the animals are easy to see.',['Springbok, oryx and zebra herds','Cheetah on the plains','Good for families'])],
  seasons=[('January to April','The rainy season. Green, with young animals and birds, but game disperses away from the waterholes.'),
           ('May','The rains have ended and the bush dries out. Good value and quiet.'),
           ('June to October','The dry season and the best time. Animals concentrate at the waterholes.'),
           ('November and December','Very hot before the rains. Excellent game at the waterholes, if you can take the heat.')],
  table=[('Dry, cool nights, warm days','Hot and green, with storms'),('Animals concentrated at waterholes','Young animals, migrant birds, flamingos'),('Busy from July to September','Quiet'),('Higher rates','Lower rates')],
  best=[1,1,1,1,2,2,2,2,2,2,1,1],
  tip='Stay three nights and split them between the south and the east of the park, to see different waterholes and avoid long drives.',
  stay=[('Lodges near Andersson Gate','Lodges just outside the southern gate, close to Okaukuejo. Etosha Safari Lodge is one we use.'),('Lodges near Von Lindequist Gate','Lodges near the eastern gate and Namutoni. Mokuti Etosha Lodge is one we use.'),('Rest camps in the park','Okaukuejo, Halali and Namutoni, with floodlit waterholes.')],
  getting='Etosha is about 4.5 to 5 hours by road from Windhoek. Most guests drive in as part of a longer Namibia trip, from Damaraland in the west or the Waterberg in the south. Light aircraft fly to airstrips near the park.',
  faq=[('What are the park fees?','From 1 April 2026, foreign adults pay N$280 a day, plus a vehicle fee. Our prices include all fees.'),
       ('How many nights do I need?','Two to three nights. Three lets you see both the south and the east of the park.'),
       ('Can we drive ourselves?','Yes, the roads are good. A guide knows the waterholes and the animals, which makes a big difference.')])

_pg('sossusvlei', name='Sossusvlei and the Namib', country='namibia', img='savanna-storks', short='Sossusvlei',
  title='Sossusvlei & Deadvlei Guide: Dunes, Best Time & Lodges | African Nature Trek Safaris',
  desc='Sossusvlei and Deadvlei guide: the red dunes of the Namib, sunrise on Dune 45 and Big Daddy, Sesriem Canyon, best time to visit, park fees and lodges.',
  h1='Sossusvlei, <em>the red dunes of the Namib</em>',
  lead='Some of the tallest dunes on earth turn red and orange at sunrise. Walk into Deadvlei, where camelthorn trees have stood dead on a white clay pan for hundreds of years.',
  facts=[('Location','Namib-Naukluft National Park, south-west Namibia'),('From Windhoek','About 5 hours by road'),('Best time','April to October'),('Known for','Red dunes, Deadvlei, night skies')],
  intro=['The dunes of Sossusvlei rise more than 300 metres above the valley floor. Their colour comes from iron oxide, and it is strongest in the low light of early morning and late afternoon.',
         'Most visitors enter through Sesriem Gate at sunrise, drive the 60 km to the dunes and climb before the heat. Staying close to the gate is important, so you are among the first in.'],
  reasons=[('Sunrise on the dunes','Climb Dune 45 or Big Daddy and watch the light move across the sand.',['Enter at the gate at sunrise','Climbs of 45 minutes to 2 hours','Carry water and a hat']),
           ('Deadvlei','A white pan with dark, dead camelthorn trees against red dunes and blue sky.',['A walk of about 1 km from the parking','Best in the morning','A photographer\'s favourite']),
           ('Sesriem Canyon','A narrow canyon cut by the Tsauchab River, cool in the morning and easy to walk.',['About an hour','Close to the gate','Good in the afternoon']),
           ('Dark skies','The Namib is one of the darkest places on earth, and many lodges have telescopes and star talks.',['Milky Way overhead','Star talks at some lodges','Best around the new moon'])],
  seasons=[('December to March','Hot, with temperatures above 35°C at midday. Start very early.'),
           ('April to May','Warm days and cooler nights. A good time with fewer visitors.'),
           ('June to August','Cool to cold mornings, mild days. Clear skies.'),
           ('September to November','Warming up, with clear air and good light.')],
  table=[('Cool mornings, warm days','Very hot middays'),('Comfortable dune climbs','Short, early climbs only'),('Busier in July and August','Quieter'),('Higher rates','Lower rates')],
  best=[1,1,1,2,2,2,2,2,2,2,1,1],
  tip='Stay two nights, so you have one full sunrise morning at the dunes without rushing.',
  stay=[('Lodges near Sesriem','Lodges close to the gate for an early start. Desert Homestead Lodge is one we use.'),('Lodges inside the gate','A few lodges inside the park can enter before sunrise, at a higher price.'),('Private reserves','Reserves nearby with dune drives and stargazing.')],
  getting='Sossusvlei is about 5 hours by road from Windhoek, much of it on gravel through the Khomas Highland. Light aircraft fly to airstrips near Sesriem.',
  faq=[('What are the park fees?','From 1 April 2026, foreign adults pay N$280 a day for the Namib-Naukluft park, plus a vehicle fee. Our prices include all fees.'),
       ('Which dune should I climb?','Dune 45 is shorter and easy to reach. Big Daddy is taller and harder, and you walk down into Deadvlei afterwards.'),
       ('Is it too hot in summer?','From December to February midday temperatures can pass 35°C. Go in at sunrise and be back by late morning.')])

LODGES.update({
 'The Portswood Hotel': 'Hotel in a historic building at the V&A Waterfront in Cape Town, with views of Table Mountain and the harbour.',
 'Arathusa Safari Lodge': 'Lodge in the northern Sabi Sand overlooking a busy waterhole, with game drives, all meals and select drinks included.',
 'Thamalakane River Lodge': 'Lodge on the Thamalakane River just outside Maun, convenient for flights into the Delta.',
 'Oddballs\' Enclave': 'Small tented camp on an island in the Okavango Delta, reached by light aircraft, focused on mokoro trips and walks.',
 'Chobe Bakwena Lodge': 'Tented lodge on the Chobe River near Kasane, with boat cruises and game drives included.',
 'Ilala Lodge': 'Hotel in Victoria Falls town, a ten-minute walk from the entrance to the falls.',
 'Chobe Safari Lodge': 'Lodge on the Chobe River in Kasane, with river views and boat cruises from its own jetty.',
 'Olive Grove Guesthouse': 'Small guesthouse in a quiet suburb of Windhoek, ideal for the first or last night.',
 'Desert Homestead Lodge': 'Lodge in the valley near Sesriem, with views across the plains and the mountains.',
 'The Delight Swakopmund': 'Bright hotel in Swakopmund, a short walk from the beach and the town centre.',
 'Doro Nawas Camp': 'Camp on a rocky outcrop in Damaraland, near Twyfelfontein, with drives to find desert-adapted elephants.',
 'Etosha Safari Lodge': 'Lodge on a ridge just south of Etosha\'s Andersson Gate, about 15 minutes from Okaukuejo.',
 'Mokuti Etosha Lodge': 'Lodge near Etosha\'s eastern Von Lindequist Gate, close to Namutoni and the Fischer\'s Pan area.',
})

SA_INCL = ['Accommodation in hand-picked hotels, lodges and camps as listed', 'Meals as listed for each day', 'All park, reserve and conservation fees', 'Game drives, cruises and activities as listed', 'Flights and road transfers within the trip as listed', '24/7 support from our team']

TRIPS.extend([
 dict(id='cape-town-kruger-safari', title='Cape Town & Kruger Safari', days=8, style='Classic', countries=['south-africa'], img='lions-resting', img_alt='Lions resting in long grass',
      route=['Cape Town','Cape Point','Winelands','Sabi Sand'], price=4250, tags=['Big Five','Leopard','Cape Town'], incl=SA_INCL,
      summary='Four nights in Cape Town with Table Mountain, Cape Point and the Winelands, then a direct flight to Skukuza for three nights of Big Five drives in the Sabi Sand.',
      stops=[('Days 1–4','Cape Town','Table Mountain, a full day around the peninsula to Cape Point and Boulders Beach, and a day in the Winelands.','The Portswood Hotel'),
             ('Days 5–7','Sabi Sand','Direct flight to Skukuza and three nights in the Sabi Sand: two open-vehicle drives a day and a bush walk.','Arathusa Safari Lodge'),
             ('Day 8','Johannesburg','Morning drive, then fly from Skukuza to Johannesburg for your international flight.','')],
      parks=['Kruger National Park and the Sabi Sand']),
 dict(id='okavango-chobe-safari', title='Okavango Delta & Chobe', days=8, style='Adventure', countries=['botswana'], img='boat-safari-hippos', img_alt='Hippos in the water, seen from a safari boat',
      route=['Maun','Okavango Delta','Chobe','Kasane'], price=4350, tags=['Fly-in safari','Mokoro','Elephants'], incl=SA_INCL,
      summary='A fly-in safari: three nights on an island in the Okavango Delta by mokoro and on foot, then three nights on the Chobe River for elephants and boat cruises.',
      stops=[('Day 1','Maun','Arrive in Maun and settle in by the Thamalakane River.','Thamalakane River Lodge'),
             ('Days 2–4','Okavango Delta','Light aircraft into the Delta for mokoro trips, island walks and quiet channels.','Oddballs\' Enclave'),
             ('Days 5–7','Chobe','Fly to Kasane. Boat cruises and game drives along the Chobe River.','Chobe Bakwena Lodge'),
             ('Day 8','Kasane','Morning activity, then fly out of Kasane or transfer to Victoria Falls.','')],
      parks=['Okavango Delta and Moremi','Chobe National Park']),
 dict(id='victoria-falls-chobe-safari', title='Victoria Falls & Chobe Escape', days=5, style='Classic', countries=['zimbabwe-zambia','botswana'], img='meru-elephants', img_alt='Elephants gathered near water',
      route=['Victoria Falls','Zambezi River','Chobe'], price=1750, tags=['Victoria Falls','River cruises','Short break'], incl=SA_INCL,
      summary='A short break that fits on the end of any safari: two nights at Victoria Falls with a guided tour and a sunset cruise, then two nights on the Chobe River.',
      stops=[('Days 1–2','Victoria Falls','A guided walk through the rainforest facing the falls and a sunset cruise on the Zambezi.','Ilala Lodge'),
             ('Days 3–4','Chobe','By road over the Kazungula border to Kasane for boat cruises and game drives.','Chobe Safari Lodge'),
             ('Day 5','Victoria Falls','Back by road to Victoria Falls Airport, or fly out of Kasane.','')],
      parks=['Victoria Falls','Chobe National Park']),
 dict(id='namibia-desert-etosha-safari', title='Namibia: Dunes, Desert & Etosha', days=11, style='Adventure', countries=['namibia'], img='tsavo-elephants', img_alt='Elephants coated in dust after a dust bath',
      route=['Windhoek','Sossusvlei','Swakopmund','Damaraland','Etosha'], price=4690, tags=['Road trip','Dunes','Desert elephants'], incl=SA_INCL + ['Private guided vehicle and driver-guide for the whole route'],
      summary='A private guided road trip: sunrise on the red dunes of Sossusvlei, the Atlantic at Swakopmund, desert elephants in Damaraland and three nights at Etosha\'s waterholes.',
      stops=[('Day 1','Windhoek','Arrive in Windhoek and meet your guide.','Olive Grove Guesthouse'),
             ('Days 2–3','Sossusvlei','Through the Khomas Highland to the Namib. Sunrise at the dunes and Deadvlei.','Desert Homestead Lodge'),
             ('Days 4–5','Swakopmund','Via the Kuiseb Canyon to the coast. Optional kayaking with seals at Walvis Bay.','The Delight Swakopmund'),
             ('Day 6','Damaraland','North into Damaraland for Twyfelfontein\'s rock engravings and desert elephants.','Doro Nawas Camp'),
             ('Days 7–8','Etosha south','Game drives around Okaukuejo and the western waterholes.','Etosha Safari Lodge'),
             ('Days 9–10','Etosha east','Across the park to Halali and Namutoni.','Mokuti Etosha Lodge'),
             ('Day 11','Windhoek','South to Windhoek for your flight.','')],
      parks=['Sossusvlei and the Namib','Etosha National Park']),
 dict(id='cape-falls-delta-safari', title='Cape Town, Victoria Falls & the Okavango', days=11, style='Honeymoon', countries=['south-africa','zimbabwe-zambia','botswana'], img='balloon-safari', img_alt='Hot-air balloon over the plains at dawn',
      route=['Cape Town','Victoria Falls','Chobe','Okavango Delta','Maun'], price=6450, tags=['Three countries','Fly-in safari','Victoria Falls'], incl=SA_INCL,
      summary='Southern Africa\'s classic combination: Cape Town, Victoria Falls, the elephants of Chobe and three nights in the Okavango Delta, joined by short flights and one road transfer.',
      stops=[('Days 1–3','Cape Town','Table Mountain, Cape Point and the V&A Waterfront.','The Portswood Hotel'),
             ('Days 4–5','Victoria Falls','Direct flight from Cape Town. The falls and a sunset cruise.','Ilala Lodge'),
             ('Days 6–7','Chobe','By road to Kasane for boat cruises and game drives.','Chobe Bakwena Lodge'),
             ('Days 8–10','Okavango Delta','Light aircraft into the Delta for mokoro trips and walks.','Oddballs\' Enclave'),
             ('Day 11','Maun','Fly to Maun for your onward flight via Johannesburg.','')],
      parks=['Kruger National Park and the Sabi Sand','Victoria Falls','Chobe National Park','Okavango Delta and Moremi'][1:]),
 dict(id='maasai-mara-victoria-falls-safari', title='Maasai Mara & Victoria Falls', days=9, style='Classic', countries=['kenya','zimbabwe-zambia','botswana'], img='hero-mara-crossing', img_alt='Wildebeest crossing the Mara River during the Great Migration',
      route=['Nairobi','Maasai Mara','Victoria Falls','Chobe'], price=4450, tags=['East meets South','Big cats','Victoria Falls'], incl=SA_INCL,
      summary='East and Southern Africa in one trip: three nights in the Maasai Mara, a direct Kenya Airways flight to Victoria Falls, and two nights on the Chobe River.',
      stops=[('Day 1','Nairobi','Arrive in Nairobi and rest in the leafy suburb of Karen.','Karen Blixen Coffee Garden & Cottages'),
             ('Days 2–4','Maasai Mara','By road to the Mara for three nights of game drives.','Ol-Moran Tented Camp'),
             ('Days 5–6','Victoria Falls','Fly from the Mara to Nairobi, then direct to Victoria Falls. The falls and a sunset cruise.','Ilala Lodge'),
             ('Days 7–8','Chobe','By road to Kasane for elephants on the Chobe River.','Chobe Safari Lodge'),
             ('Day 9','Victoria Falls','Back to Victoria Falls Airport for your flight.','')],
      parks=['Maasai Mara National Reserve','Victoria Falls','Chobe National Park']),
])
for _t in TRIPS[-6:]: TRIP[_t['id']] = _t

DETAIL.update({
 'cape-town-kruger-safari': dict(start='Cape Town International Airport', end='Johannesburg (OR Tambo)', best='May to October for game viewing in the Sabi Sand; October to April for the warmest weather in Cape Town.', level='A Waterfront hotel and a private Sabi Sand lodge',
   overview=['South Africa\'s two great highlights in one week. Four nights in Cape Town give you Table Mountain, a full day on the peninsula to Cape Point and the penguins at Boulders Beach, and a day in the Winelands. Then a direct flight takes you to Skukuza, on the edge of the Kruger.',
             'Three nights in the Sabi Sand include two open-vehicle game drives a day with a ranger and a tracker, all meals and a morning bush walk. The Sabi Sand is famous for leopard, and the Big Five are all here. The only flights are the two that save a long day on the road: Cape Town to Skukuza, and Skukuza to Johannesburg.'],
   highlights=['Table Mountain by cableway or on foot', 'Cape Point, Chapman\'s Peak and the penguins at Boulders Beach', 'Wine tasting in Stellenbosch and Franschhoek', 'Leopard and the Big Five in the Sabi Sand', 'Open-vehicle drives with a ranger and a tracker', 'A guided bush walk'],
   days=[('Arrival in Cape Town','You are met at Cape Town International Airport and driven to the V&A Waterfront, about 25 minutes away. The afternoon is free to walk the waterfront, with the mountain behind the harbour. Dinner on your own at one of the many restaurants nearby.','About 25 minutes',' ','The Portswood Hotel'),
         ('Table Mountain and the city','Your guide collects you early for the cableway up Table Mountain, before the queues and the wind. Walk the paths on top for views over the city, Robben Island and the Twelve Apostles. In the afternoon, the colourful houses of the Bo-Kaap, the Company\'s Garden and the District Six Museum.','City touring',B,'The Portswood Hotel'),
         ('Cape Point and the peninsula','A full day around the peninsula. Over Chapman\'s Peak Drive to Hout Bay and Noordhoek, into the Cape of Good Hope section of Table Mountain National Park for the lighthouse walk at Cape Point, then the African penguins at Boulders Beach and back along False Bay through Simon\'s Town.','Full day, about 160 km',B,'The Portswood Hotel'),
         ('The Cape Winelands','An hour inland to Stellenbosch and Franschhoek, with tastings at three estates, lunch among the vineyards and the old Cape Dutch houses of Stellenbosch\'s oak-lined streets.','About 1 hour each way',B,'The Portswood Hotel'),
         ('Fly to Skukuza and the Sabi Sand','A morning transfer to the airport and the direct Airlink flight to Skukuza, about 2 hours 45 minutes. The lodge transfer takes about an hour, so you arrive for late lunch, then head out on your first afternoon drive, finishing with a drink at sunset and the spotlight on the way back.','Flight about 2 hours 45 minutes, then 1 hour by road',LD,'Arathusa Safari Lodge'),
         ('Sabi Sand','Coffee at 5:30am and out on the morning drive while the predators are active. Your tracker reads the tracks from the seat on the bonnet, and the vehicle can leave the road to follow a leopard. Brunch, time at the pool watching the waterhole, then the afternoon drive into the night.','Two game drives',BLD,'Arathusa Safari Lodge'),
         ('Sabi Sand','A guided walk after the early coffee, looking at tracks, dung and the smaller life of the bush, then a late-morning drive. The afternoon drive is your last chance to fill in the Big Five, with dinner in the boma under the stars.','Walk and game drives',BLD,'Arathusa Safari Lodge'),
         ('Sabi Sand to Johannesburg','A final morning drive and breakfast, then the transfer to Skukuza for the flight to Johannesburg, arriving in time for evening international flights.','About 1 hour by road, then 1 hour by air',B,'')],
   notes=['The Cape Town to Skukuza flight runs on set days, and on other days we route via Johannesburg.', 'Cape Town days can be changed around the weather, as Table Mountain closes in strong wind.', 'From 1 November 2026 the Kruger conservation fee for international adults is R692 a day; the Sabi Sand levy is separate. Both are included.', 'The Sabi Sand is a low-risk malaria area. Ask your doctor about precautions.']),

 'okavango-chobe-safari': dict(start='Maun', end='Kasane', best='June to October, when the Delta floods and the Chobe River draws elephant herds.', level='Small tented camp in the Delta and a river lodge in Kasane',
   overview=['This is how most people experience Botswana: fly in a light aircraft to an island camp deep in the Okavango Delta and spend three days on the water and on foot. Your guide poles a mokoro through the reed channels, and walks across the islands look for elephant, buffalo and antelope.',
             'Then fly north to Kasane for three nights on the Chobe River, where elephants come down to drink and swim in their hundreds in the dry season. Boat cruises put you at water level, and game drives cover the floodplain. The light-aircraft flights are part of the safari here, because most Delta camps have no road access.'],
   highlights=['Mokoro trips through the Okavango\'s reed channels', 'Guided walks on Delta islands', 'Flights over the Delta in a light aircraft', 'Elephant herds on the Chobe River', 'Sunset boat cruises among hippos and crocodiles', 'Optional day at Victoria Falls at the end'],
   days=[('Arrival in Maun','Arrive in Maun from Johannesburg and transfer 15 minutes to your lodge on the Thamalakane River. Dinner on the deck and a briefing about the flights and luggage limits.','About 15 minutes',D,'Thamalakane River Lodge'),
         ('Fly into the Okavango Delta','A short light-aircraft flight over the channels and islands to your camp\'s airstrip, about 30 minutes. Your guide meets you, and after lunch you head out by mokoro to watch the sunset over the floodplain.','Flight about 30 minutes',BLD,'Oddballs\' Enclave'),
         ('Okavango Delta','Out early on foot to explore a nearby island with your guide, reading tracks and looking for elephant, buffalo, giraffe and red lechwe. Back for brunch and a rest in the heat, then a late-afternoon mokoro trip through the water lilies.','Walk and mokoro',BLD,'Oddballs\' Enclave'),
         ('Okavango Delta','A longer mokoro trip to a different island, with a picnic. Your guide picks the route by the water level and where the animals have been. Evening around the fire, listening to hippos and frogs.','Mokoro and walks',BLD,'Oddballs\' Enclave'),
         ('Fly to Kasane and Chobe','A light-aircraft flight north over the Delta and the Linyanti to Kasane, about an hour. Transfer to your lodge on the Chobe River, then an afternoon boat cruise among elephants, hippos and crocodiles.','Flight about 1 hour',BLD,'Chobe Bakwena Lodge'),
         ('Chobe National Park','An early game drive along the Chobe riverfront for lion, buffalo and the elephant herds, then brunch and a rest. Afternoon boat cruise into the sunset.','Game drive and cruise',BLD,'Chobe Bakwena Lodge'),
         ('Chobe National Park','A morning drive and an afternoon cruise, or swap one for a day trip to Victoria Falls, about an hour and a half by road.','Game drive and cruise',BLD,'Chobe Bakwena Lodge'),
         ('Departure from Kasane','A last morning on the river, then transfer to Kasane Airport, or by road to Victoria Falls Airport for your onward flight.','About 15 minutes, or 1.5 hours to Victoria Falls',B,'')],
   notes=['Light aircraft take soft bags only, about 20 kg per person including hand luggage.', 'Oddballs\' Enclave rates rise from July to October; your quote shows the rate for your dates.', 'Delta camp rates include meals, most drinks, activities and park fees.', 'Mokoro trips depend on water levels, and walks have a minimum age, usually 12.']),

 'victoria-falls-chobe-safari': dict(start='Victoria Falls Airport', end='Victoria Falls Airport or Kasane', best='June to October, with strong falls and elephants on the Chobe River.', level='A hotel near the falls and a Chobe river lodge',
   overview=['A short break that works on its own or at the end of a Kenya, South Africa or Botswana safari. Two nights in Victoria Falls give you a guided walk through the rainforest facing the falls and a sunset cruise on the Zambezi above them.',
             'Then you cross by road into Botswana for two nights in Kasane, with boat cruises and game drives in Chobe National Park, home to some of the largest elephant herds in Africa. The road transfer takes about an hour and a half, and there are no internal flights.'],
   highlights=['A guided walk along the rainforest path facing the falls', 'Sunset cruise on the Zambezi', 'Optional helicopter flight or white-water rafting', 'Elephants at the Chobe River', 'Boat cruises among hippos and crocodiles', 'No internal flights'],
   days=[('Arrival at Victoria Falls','Met at Victoria Falls Airport and driven 25 minutes to your lodge in town. In the late afternoon, a sunset cruise on the Zambezi above the falls, with drinks on board and hippos in the shallows.','About 25 minutes',D,'Ilala Lodge'),
         ('Victoria Falls','A guided tour of the falls along the rainforest path, with the main falls, the Devil\'s Cataract and the Victoria Falls Bridge. The afternoon is free for a helicopter flight, the bridge, rafting in the gorge or the craft markets.','Walking',B,'Ilala Lodge'),
         ('Victoria Falls to Chobe','By road to the Kazungula border and into Botswana, about an hour and a half. Lunch at your lodge, then an afternoon boat cruise on the Chobe River.','About 1.5 hours',BLD,'Chobe Safari Lodge'),
         ('Chobe National Park','An early game drive along the riverfront, then a rest at the lodge and a second cruise or drive in the afternoon.','Game drive and cruise',BLD,'Chobe Safari Lodge'),
         ('Departure','Breakfast, then by road back to Victoria Falls Airport, or a short transfer to Kasane Airport.','About 1.5 hours, or 15 minutes to Kasane',B,'')],
   notes=['Most visitors need a visa. The KAZA UniVisa (US$50) covers Zimbabwe and Zambia and makes the Chobe crossing simple.', 'The Zimbabwe rainforest entry fee of US$58 (2026) is included.', 'From March to May the spray is heavy: bring a raincoat and a dry bag for your phone.']),

 'namibia-desert-etosha-safari': dict(start='Windhoek', end='Windhoek', best='May to October, dry and cool, with animals at Etosha\'s waterholes.', level='Guesthouses, desert lodges and Etosha safari lodges',
   overview=['Namibia is best seen by road, and this is a private guided trip in a safari vehicle with your own guide. From Windhoek you cross the Khomas Highland to the Namib, where you climb the red dunes at Sossusvlei at sunrise and walk into Deadvlei.',
             'Then to the Atlantic at Swakopmund, north into the mountains of Damaraland for rock engravings and desert-adapted elephants, and three nights at Etosha, split between the south and the east of the park. Travel days are four to six hours with stops, and every area has time to explore.'],
   highlights=['Sunrise on the dunes at Sossusvlei and the walk into Deadvlei', 'Sesriem Canyon and the Namib night skies', 'Swakopmund and the Walvis Bay lagoon', 'Rock engravings at Twyfelfontein', 'Desert-adapted elephants in Damaraland', 'Three nights at Etosha\'s waterholes'],
   days=[('Arrival in Windhoek','Your guide meets you at Hosea Kutako Airport for the 45-minute drive into Windhoek. Briefing over dinner.','About 45 minutes',D,'Olive Grove Guesthouse'),
         ('Windhoek to Sossusvlei','South-west over the Khomas Highland and down the Spreetshoogte Pass, with huge views over the Namib. Arrive in the afternoon and visit Sesriem Canyon before sunset.','About 5 hours, 330 km',BLD,'Desert Homestead Lodge'),
         ('Sossusvlei and Deadvlei','Through the Sesriem gate at sunrise and 60 km to the dunes. Climb Big Daddy or Dune 45, then walk into Deadvlei among the dead camelthorn trees. Back for lunch and a quiet afternoon, with stargazing after dinner.','Half day in the dunes',BLD,'Desert Homestead Lodge'),
         ('Sossusvlei to Swakopmund','North through Solitaire, the Gaub and Kuiseb canyons and across the gravel plains, then along the coast past the Walvis Bay lagoon and its flamingos to Swakopmund.','About 5 to 6 hours, 350 km',B,'The Delight Swakopmund'),
         ('Swakopmund','A free day. Kayak with Cape fur seals at Walvis Bay, take a Living Desert tour to find the small creatures of the dunes, or walk the old town and the jetty.','Optional activities',B,'The Delight Swakopmund'),
         ('Swakopmund to Damaraland','North up the coast to Henties Bay, then inland past the Brandberg, Namibia\'s highest mountain. Afternoon visit to the rock engravings at Twyfelfontein.','About 5 hours, 340 km',BLD,'Doro Nawas Camp'),
         ('Damaraland to Etosha','A morning drive along the dry riverbeds looking for desert-adapted elephants, then east via Outjo to Etosha\'s Andersson Gate. Sunset at a waterhole.','Morning drive, then about 4 hours',BLD,'Etosha Safari Lodge'),
         ('Etosha south','A full day around Okaukuejo and the western waterholes, with a picnic. Elephant, lion, giraffe and herds of springbok and oryx. Evening at the floodlit Okaukuejo waterhole, where black rhino often come to drink.','Game drives all day',BLD,'Etosha Safari Lodge'),
         ('Etosha south to east','Game viewing all day across the park via Halali and the edge of the pan, ending at the eastern Von Lindequist Gate.','Game drives, about 150 km in the park',BLD,'Mokuti Etosha Lodge'),
         ('Etosha east','The waterholes around Namutoni and Fischer\'s Pan, known for elephant and the smaller Damara dik-dik.','Game drives',BLD,'Mokuti Etosha Lodge'),
         ('Etosha to Windhoek','South through Otjiwarongo and Okahandja, with a stop at the wood-carvers\' market, to Windhoek for your flight.','About 5.5 hours, 530 km',B,'')],
   notes=['From 1 April 2026, foreign adults pay N$280 a day for Etosha and the Namib-Naukluft park, plus a vehicle fee. All fees are included.', 'Distances are long; we keep at least one full day in each main area.', 'Swakopmund can be cool and foggy, even in summer. Bring a warm layer.', 'Evening meals in Swakopmund are not included, so you can try the town\'s restaurants.']),

 'cape-falls-delta-safari': dict(start='Cape Town International Airport', end='Maun', best='May to October, for the Delta flood, strong falls and elephants at Chobe; Cape Town is cooler then.', level='City hotel, falls hotel, river lodge and a Delta camp',
   overview=['Southern Africa\'s classic combination in eleven days. Three nights in Cape Town, then a direct flight to Victoria Falls for the rainforest walk and a sunset cruise. A road transfer of an hour and a half takes you into Botswana and the Chobe River, for elephants from the boat and on drives.',
             'The finale is three nights in the Okavango Delta, reached by light aircraft from Kasane, with mokoro trips and walks among the islands. Each flight replaces a road journey of a day or more, or reaches a camp that has no road.'],
   highlights=['Table Mountain and Cape Point', 'A direct flight from Cape Town to Victoria Falls', 'The falls and a sunset cruise on the Zambezi', 'Elephants on the Chobe River', 'Mokoro trips in the Okavango Delta', 'Three countries in eleven days'],
   days=[('Arrival in Cape Town','Met at the airport and driven to the V&A Waterfront. The afternoon is free.','About 25 minutes',' ','The Portswood Hotel'),
         ('Table Mountain and the peninsula','Up Table Mountain early, then a full day around the peninsula: Chapman\'s Peak Drive, Cape Point and the penguins at Boulders Beach.','Full day',B,'The Portswood Hotel'),
         ('Cape Town','A free day, or a day in the Winelands of Stellenbosch and Franschhoek.','Optional touring',B,'The Portswood Hotel'),
         ('Fly to Victoria Falls','A direct flight from Cape Town to Victoria Falls, about 2 hours 45 minutes. Sunset cruise on the Zambezi.','Flight about 2 hours 45 minutes',D,'Ilala Lodge'),
         ('Victoria Falls','Guided tour of the falls along the rainforest path. The afternoon is free for a helicopter flight or the markets.','Walking',B,'Ilala Lodge'),
         ('Victoria Falls to Chobe','By road into Botswana, about an hour and a half. Afternoon boat cruise on the Chobe River.','About 1.5 hours',BLD,'Chobe Bakwena Lodge'),
         ('Chobe National Park','Morning game drive on the riverfront and an afternoon cruise.','Game drive and cruise',BLD,'Chobe Bakwena Lodge'),
         ('Fly into the Okavango Delta','A light-aircraft flight from Kasane over the Linyanti to the Delta, about an hour. Afternoon mokoro trip.','Flight about 1 hour',BLD,'Oddballs\' Enclave'),
         ('Okavango Delta','A morning island walk and an afternoon in the mokoro.','Walk and mokoro',BLD,'Oddballs\' Enclave'),
         ('Okavango Delta','A full day on the water and islands, with a picnic.','Mokoro and walks',BLD,'Oddballs\' Enclave'),
         ('Fly to Maun','A short flight to Maun to connect with your flight to Johannesburg and home.','Flight about 30 minutes',B,'')],
   notes=['Light aircraft take soft bags only, about 20 kg per person.', 'The KAZA UniVisa (US$50) covers Zimbabwe and Zambia. Botswana is visa-free for many passports; check yours.', 'Cape Town to Victoria Falls flights do not run every day, so your dates may shift by a day.']),

 'maasai-mara-victoria-falls-safari': dict(start='Nairobi', end='Victoria Falls Airport', best='July to October for the Mara migration, strong falls and elephants at Chobe.', level='Nairobi cottages, a Mara tented camp, a falls hotel and a Chobe lodge',
   overview=['East and Southern Africa in nine days. Start with three nights in the Maasai Mara, by road from Nairobi, for the big cats and, from July to October, the Great Migration. Then fly from the Mara to Nairobi and take Kenya Airways\' direct flight to Victoria Falls.',
             'Two nights at the falls and two on the Chobe River in Botswana finish the trip with water, elephants and boat cruises. The short Mara flight saves a long drive on the day of your international connection.'],
   highlights=['Three nights in the Maasai Mara', 'The Great Migration from about July to October', 'A direct flight from Nairobi to Victoria Falls', 'The falls and a sunset cruise on the Zambezi', 'Elephants on the Chobe River', 'Three countries in nine days'],
   days=[('Arrival in Nairobi','Met at Jomo Kenyatta Airport and driven to Karen, about 45 minutes. Dinner in the garden.','About 45 minutes',D,'Karen Blixen Coffee Garden & Cottages'),
         ('Nairobi to the Maasai Mara','Early departure down the escarpment into the Great Rift Valley, through Narok to the Mara. Afternoon game drive.','About 5 to 6 hours',BLD,'Ol-Moran Tented Camp'),
         ('Maasai Mara','A full day in the reserve with a picnic lunch, working towards the Mara River.','Game drives all day',BLD,'Ol-Moran Tented Camp'),
         ('Maasai Mara','Morning and afternoon drives. Optional dawn balloon flight.','Game drives',BLD,'Ol-Moran Tented Camp'),
         ('Fly to Victoria Falls','A morning flight from the Mara to Wilson Airport, about 45 minutes, transfer to Jomo Kenyatta and the direct Kenya Airways flight to Victoria Falls. Transfer to your lodge in town.','Flights about 45 minutes and 3.5 hours',B,'Ilala Lodge'),
         ('Victoria Falls','Guided tour of the falls in the morning and a sunset cruise on the Zambezi.','Walking and cruise',BD,'Ilala Lodge'),
         ('Victoria Falls to Chobe','By road into Botswana, about an hour and a half. Afternoon boat cruise.','About 1.5 hours',BLD,'Chobe Safari Lodge'),
         ('Chobe National Park','Morning game drive and afternoon cruise.','Game drive and cruise',BLD,'Chobe Safari Lodge'),
         ('Departure','By road back to Victoria Falls Airport for your flight home.','About 1.5 hours',B,'')],
   notes=['The Nairobi to Victoria Falls flight is included in economy class; times are confirmed when you book.', 'Maasai Mara reserve fees are higher from July to December.', 'A yellow fever certificate may be checked on arrival in Zimbabwe and Botswana after Kenya; carry yours.']),
})

PSLUG = {v['name']: k for k, v in PG.items()}
for _k, _v in PG.items():
    assert _v['name'] in PARKS, _v['name']

def park_href(name):
    return PSLUG[name] + '.html' if name in PSLUG else PARKS[name][0] + '.html'

def lodge_note(stay):
    return LODGES.get(stay, '')

NAV = [('Destinations', None), ('Itineraries', 'itineraries.html'), ('Experiences', 'experiences.html'), ('Guides', 'G'), ('About', 'about.html'), ('Contact', 'contact.html')]
GUIDES = [('park-guides.html', 'Park guides', '18 parks and reserves'), ('when-to-go.html', 'When to go', 'Travel by month'), ('safari-cost.html', 'Safari costs', 'Fees, permits and budgets'), ('safari-guide.html', 'Safari 101', 'Planning, packing, tipping')]

def header(cur):
    dd = ''.join(f'<li><a href="{k}.html"{" aria-current=page" if cur == k else ""}>{c["name"]} <small>{e(c["tagline"].split(",")[0])}</small></a></li>' for k, c in COUNTRIES.items())
    dd += '<li><a href="park-guides.html">All park guides <small>Mara, Serengeti, Bwindi and more</small></a></li>'
    gd = ''.join(f'<li><a href="{h}"{" aria-current=page" if cur == h else ""}>{n} <small>{s}</small></a></li>' for h, n, s in GUIDES)
    links = ''
    for label, href in NAV:
        if href is None:
            links += f'<div class="dd"><button type="button" aria-expanded="false">Destinations</button><ul>{dd}</ul></div>'
        elif href == 'G':
            links += f'<div class="dd"><button type="button" aria-expanded="false">Guides</button><ul>{gd}</ul></div>'
        else:
            links += f'<a href="{href}"{" aria-current=page" if cur == href else ""}>{label}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<div class="topbar"><div class="wrap"><span><a href="tel:{PHONE_RAW}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></span><span class="hide-s">{BASE}{', Kenya' if BASE != 'Kenya' else ''} · Open 8:00am to 5:00pm · 24/7 support on safari</span></div></div>
<header class="site-head"><div class="wrap">
<a class="logo" href="index.html" aria-label="{BRAND} home"><b>African Nature Trek <i>Safaris</i></b><small>East & Southern Africa</small></a>
<button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span></button>
<nav id="nav" class="nav" aria-label="Main">{links}<a class="btn clay" href="contact.html">Plan my safari</a>
<div class="nav-extra"><span>Talk to a safari planner</span><a href="tel:{PHONE_RAW}">{PHONE}</a><a href="{WA}" rel="noopener">Chat on WhatsApp</a><a href="mailto:{EMAIL}">{EMAIL}</a></div></nav>
</div></header>'''

def footer():
    dest = ''.join(f'<li><a href="{k}.html">{c["name"]} safaris</a></li>' for k, c in COUNTRIES.items())
    tr = ''.join(f'<li><a href="{t["id"]}.html">{e(t["title"])}</a></li>' for t in TRIPS[:5])
    pk = ''.join(f'<li><a href="{k}.html">{e(PG[k]["short"])}</a></li>' for k in ['masai-mara', 'serengeti', 'amboseli', 'ngorongoro', 'bwindi', 'volcanoes'])
    gd = ''.join(f'<li><a href="{h}">{n}</a></li>' for h, n, s in GUIDES)
    soc = ''.join(f'<li><a href="{u}" rel="noopener">{n}</a></li>' for n, u in SOCIAL.items())
    return f'''<section class="talk" aria-labelledby="talk-h"><div class="wrap"><h2 id="talk-h">Talk to a <em>safari planner</em></h2><div><small>Call or WhatsApp</small><a href="tel:{PHONE_RAW}">{PHONE}</a></div><div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div><a class="btn clay" href="contact.html">Send an enquiry</a></div></section>
<footer class="site-foot"><div class="wrap grid g5">
<div><a class="logo" href="index.html"><b>African Nature Trek <i>Safaris</i></b><small>East & Southern Africa</small></a>
<p class="mt">Private, custom and tailor-made safaris in Kenya, Tanzania, Rwanda and Uganda, planned by a Kenyan team.</p>
{f'<p><a class="link" href="{NEWS}" rel="noopener">Join our mailing list</a></p>' if NEWS else ''}</div>
<div><h2>Destinations</h2><ul>{dest}{pk}<li><a href="park-guides.html">All park guides</a></li></ul></div>
<div><h2>Itineraries</h2><ul>{tr}<li><a href="itineraries.html">All itineraries</a></li><li><a href="safari-styles.html">Safari styles</a></li></ul></div>
<div><h2>Inspiration</h2><ul><li><a href="inspiration.html">All inspiration</a></li><li><a href="experiences.html">Experiences</a></li>{gd}</ul></div>
<div><h2>Contact</h2><ul><li>{BASE}{', Kenya' if BASE != 'Kenya' else ''}</li><li><a href="tel:{PHONE_RAW}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{WA}" rel="noopener">WhatsApp us</a></li><li><a href="contact.html">Enquiry form</a></li></ul>{f'<h2 class="mt">Follow</h2><ul>{soc}</ul>' if soc else ''}</div>
</div><div class="wrap base"><span>© 2026 African Nature Trek Safaris | All rights reserved</span><span><a href="about.html">About</a> · <a href="contact.html">Contact</a> · <a href="credits.html">Photo credits</a> · <a href="sitemap.xml">Sitemap</a></span></div></footer>
<a class="wa" href="{WA}" rel="noopener" aria-label="Chat with us on WhatsApp"><span class="wa-ico">{WA_SVG}</span><span class="wa-txt">Chat with us</span></a>
<button class="totop" type="button" aria-label="Back to top">↑</button>
<script src="js/main.js" defer></script>'''

def month_bar(best, label):
    lab = {2: 'Best', 1: 'Good', 0: 'Rainy'}
    cells = ''.join(f'<li class="m{v}" style="--i:{i}"><b>{MONTHS[i]}</b><span>{lab[v]}</span></li>' for i, v in enumerate(best))
    return f'<ol class="mbar" aria-label="{e(label)}">{cells}</ol>'

def park_card(k):
    p = PG[k]
    return f'''<a class="pcard" href="{k}.html"><figure>{img(p["img"], PARKS[p["name"]][3])}</figure><div><small class="ctry">{e(COUNTRIES[p["country"]]["name"])}</small><h3>{e(p["short"])}</h3><p>{e(p["facts"][3][1])}</p><em>Read the guide</em></div></a>'''

def park_page(k):
    p = PG[k]; c = COUNTRIES[p['country']]
    facts = ''.join(f'<div><small>{e(a)}</small><b>{e(b)}</b></div>' for a, b in p['facts'])
    tabs = [('why', 'Why go'), ('when', 'When to go'), ('stay', 'Where to stay'), ('getting', 'Getting there'), ('trips', 'Itineraries'), ('faq', 'FAQs')]
    tabnav = '<nav class="subnav" aria-label="On this page"><div class="wrap">' + ''.join(f'<a href="#{a}">{b}</a>' for a, b in tabs) + '</div></nav>'
    reasons = ''.join(f'''<article class="reason rv"><span class="num">{i + 1:02d}</span><div><h3>{e(t)}</h3><p>{e(x)}</p><ul class="ticks">{"".join(f"<li>{e(b)}</li>" for b in bl)}</ul></div></article>''' for i, (t, x, bl) in enumerate(p['reasons']))
    seasons = ''.join(f'<article class="rv"><h3>{e(a)}</h3><p>{e(b)}</p></article>' for a, b in p['seasons'])
    rows = ['Weather', 'Wildlife', 'Crowds', 'Rates']
    table = '<div class="tbl-wrap"><table class="season"><thead><tr><th scope="col"></th><th scope="col">High season</th><th scope="col">Low / green season</th></tr></thead><tbody>' + ''.join(f'<tr><th scope="row">{r}</th><td>{e(h)}</td><td>{e(l)}</td></tr>' for r, (h, l) in zip(rows, p['table'])) + '</tbody></table></div>'
    stay = ''.join(f'<div class="rv"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in p['stay'])
    trips = [t for t in TRIPS if p['name'] in t['parks']] or [t for t in TRIPS if p['country'] in t['countries']][:3]
    others = [x for x in PG if x != k and PG[x]['country'] == p['country']][:4]
    body = hero(p['img'], PARKS[p['name']][3], f'{c["name"]} · Park guide', p['h1'], e(p['lead']),
                cta=f'<div class="cta"><a class="btn clay" href="contact.html">Plan {"an" if p["short"][0] in "AEIOU" else "a"} {e(p["short"])} safari</a><a class="btn ghost" href="#trips">See itineraries</a></div>',
                crumbs=[('Home', 'index.html'), (c['name'], p['country'] + '.html'), ('Park guides', 'park-guides.html'), (p['short'], None)], short=True)
    body += tabnav + f'''
<section class="band" id="why" aria-labelledby="why-h"><div class="wrap">
<div class="facts rv">{facts}</div>
<div class="split intro mt2" style="align-items:start"><div><span class="eyebrow">Why go</span><h2 id="why-h">Why visit {e(p["short"])}?</h2></div><div>{"".join(f"<p class='lead'>{e(x)}</p>" for x in p["intro"])}</div></div>
<div class="reasons">{reasons}</div></div></section>
<section class="band sand" id="when" aria-labelledby="when-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">When to go</span><h2 id="when-h">The best time to visit {e(p["short"])}</h2></div><p class="lead">{e(p["facts"][2][1])} is the most reliable window, but every season has something to offer.</p></div>
{month_bar(p["best"], "Best months to visit " + p["short"])}
<div class="key"><span><i class="m2"></i>Best</span><span><i class="m1"></i>Good</span><span><i class="m0"></i>Rainy</span></div>
<div class="notes mt2">{seasons}</div>
{table}
<aside class="tip rv"><b>From our team</b><p>{e(p["tip"])}</p></aside></div></section>
<section class="band" id="stay" aria-labelledby="stay-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Accommodation</span><h2 id="stay-h">Where to stay in {e(p["short"])}</h2></div><p class="lead">We match lodges to your budget and style, and confirm the exact properties in your written quote.</p></div>
<div class="svc">{stay}</div></div></section>
<section class="band earth" id="getting" aria-labelledby="get-h"><div class="wrap split" style="align-items:start">
<div><span class="eyebrow">Getting there</span><h2 id="get-h">How to reach {e(p["short"])}</h2></div><p class="lead" style="color:#e2e5d6">{e(p["getting"])}</p></div></section>
<section class="band sand" id="trips" aria-labelledby="trips-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Tours and safaris</span><h2 id="trips-h">Itineraries visiting {e(p["short"])}</h2></div><p class="lead">Each one is a starting point: we change nights, lodges and order to suit you.</p></div>
<div class="trip-grid">{"".join(trip_card(t) for t in trips[:3])}</div></div></section>
<section class="band" id="faq" aria-labelledby="faq-h"><div class="wrap split" style="align-items:start">
<div><span class="eyebrow">Questions</span><h2 id="faq-h">{e(p["short"])} FAQs</h2></div>{faq_html(p["faq"])}</div></section>
<section class="band sand" aria-labelledby="more-h"><div class="wrap"><div class="head"><div><span class="eyebrow">Keep exploring</span><h2 id="more-h">More of {c["name"]}</h2></div><p><a class="link" href="{p["country"]}.html">{c["name"]} safari guide</a></p></div>
<div class="pgrid">{"".join(park_card(x) for x in others)}</div></div></section>
{cta_band(h2=f'Plan your {e(p["short"])} safari')}'''
    graph = [crumbs_ld([('Home', ''), (c['name'] + ' safaris', p['country'] + '.html'), ('Park guides', 'park-guides.html'), (p['short'], k + '.html')]), faq_ld(p['faq']),
             {'@type': 'TouristAttraction', 'name': p['name'], 'description': p['lead'], 'url': SITE + k + '.html', 'image': SITE + 'images/' + p['img'] + '.webp',
              'containedInPlace': {'@type': 'Country', 'name': c['name']}, 'touristType': ['Wildlife safari', 'Nature travel']}]
    page(k + '.html', p['title'], p['desc'], body, cur=p['country'], graph=graph, preload=p['img'])

def park_index():
    groups = ''
    for ck in ORDER:
        ks = [k for k in PG if PG[k]['country'] == ck]
        groups += f'<section class="pgroup" aria-labelledby="g-{ck}"><div class="head"><div><span class="eyebrow">{COUNTRIES[ck]["tagline"]}</span><h2 id="g-{ck}">{COUNTRIES[ck]["name"]}</h2></div><p><a class="link" href="{ck}.html">{COUNTRIES[ck]["name"]} overview</a></p></div><div class="pgrid">{"".join(park_card(k) for k in ks)}</div></section>'
    body = hero('serengeti-migration', 'Wildebeest herds in the Serengeti', 'Park and reserve guides', 'East Africa\'s great parks, <em>explained</em>',
                f'In-depth guides to {len(PG)} parks, reserves and islands across Kenya, Tanzania, Rwanda and Uganda: why go, the best months, where to stay and how to get there.',
                crumbs=[('Home', 'index.html'), ('Park guides', None)], short=True)
    body += f'<section class="band"><div class="wrap">{groups}</div></section>{cta_band()}'
    page('park-guides.html', 'Safari Park Guides: Maasai Mara, Serengeti, Bwindi & More | African Nature Trek Safaris',
         'Guides to 18 safari parks in Kenya, Tanzania, Rwanda and Uganda: Maasai Mara, Amboseli, Serengeti, Ngorongoro, Volcanoes, Bwindi, Kibale and more. When to go and where to stay.',
         body, cur='park-guides.html', preload='serengeti-migration',
         graph=[crumbs_ld([('Home', ''), ('Park guides', 'park-guides.html')]), {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + k + '.html', 'name': PG[k]['name']} for i, k in enumerate(PG)]}])

def destination(k):
    c = COUNTRIES[k]
    facts = ''.join(f'<div><small>{e(a)}</small><b>{e(b)}</b></div>' for a, b in c['facts'])
    guided = [PSLUG[n] for n, *_ in c['parks'] if n in PSLUG]
    extra = ''.join(f'<article class="rv"><figure>{img(i, alt)}</figure><h3>{e(n)}</h3><p>{e(d)}</p><a class="link" href="experiences.html">See experiences</a></article>' for n, i, alt, d in c['parks'] if n not in PSLUG)
    more = ''
    if c['more']:
        more = '<div class="more">' + ''.join(f'<div><h3>{e(n)}</h3><p>{e(d)}</p></div>' for n, d in c['more']) + '</div>'
    why = ''.join(f'<article class="reason rv"><span class="num">{i + 1:02d}</span><div><h3>{e(a)}</h3><p>{e(b)}</p></div></article>' for i, (a, b) in enumerate(WHY_GO[k]))
    trips = [t for t in TRIPS if k in t['countries']]
    others = [t for t in TRIPS if k not in t['countries']][:3]
    acc = ''.join(f'<div class="rv"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in ACCOM[k])
    prac = ''.join(f'<div class="rv"><small>{e(a)}</small><p>{e(b)}</p></div>' for a, b in PRACTICAL[k])
    tabs = [('why', 'Why go'), ('parks', 'Parks'), ('when', 'When to go'), ('stay', 'Where to stay'), ('practical', 'Travel advice'), ('trips', 'Itineraries'), ('faq', 'FAQs')]
    tabnav = '<nav class="subnav" aria-label="On this page"><div class="wrap">' + ''.join(f'<a href="#{a}">{b}</a>' for a, b in tabs) + '</div></nav>'
    body = hero(c['hero'], c['alt_hero'], f'{c["name"]} safaris', c['h1'], e(c['lead']),
                cta=f'<div class="cta"><a class="btn clay" href="contact.html">Plan {"an" if c["name"][0] in "AEIOU" else "a"} {c["name"]} safari</a><a class="btn ghost" href="#trips">See itineraries</a></div>',
                crumbs=[('Home', 'index.html'), ('Destinations', 'park-guides.html'), (c['name'], None)], short=True)
    body += tabnav + f'''
<section class="band" id="why" aria-labelledby="ov-h"><div class="wrap">
<div class="facts rv">{facts}</div>
<div class="head mt2"><div><span class="eyebrow">Why go</span><h2 id="ov-h">Five reasons to visit {c["name"]}</h2></div><p class="lead">{e(c["tagline"])}.</p></div>
<div class="reasons">{why}</div></div></section>
<section class="band sand" id="parks" aria-labelledby="parks-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Where to go</span><h2 id="parks-h">Parks and highlights in {c["name"]}</h2></div><p class="lead">Open any park for a full guide: why go, the best months, lodges and how to get there.</p></div>
<div class="pgrid">{"".join(park_card(x) for x in guided)}</div>
{f'<div class="parks mt2">{extra}</div>' if extra else ''}{more}</div></section>
<section class="band" id="when" aria-labelledby="w-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">When to go</span><h2 id="w-h">The best time to visit {c["name"]}</h2></div><p class="lead">{e(c["facts"][0][1])} is the most reliable window. Shoulder months bring lower rates and fewer vehicles.</p></div>
{month_bar(c["best"], "Best months to visit " + c["name"])}<div class="key"><span><i class="m2"></i>Best</span><span><i class="m1"></i>Good</span><span><i class="m0"></i>Rainy</span></div>
<p class="mt"><a class="link" href="when-to-go.html#months">Where to go in each month</a></p></div></section>
<section class="band sand" id="stay" aria-labelledby="acc-h"><div class="wrap"><div class="head"><div><span class="eyebrow">Where you stay</span><h2 id="acc-h">Accommodation in {c["name"]}</h2></div></div><div class="svc">{acc}</div></div></section>
<section class="band earth" id="practical" aria-labelledby="pr-h"><div class="wrap"><div class="head"><div><span class="eyebrow">Travel advice</span><h2 id="pr-h">Before you travel to {c["name"]}</h2></div><p><a class="link" style="color:#d9d49e" href="safari-guide.html">Read our Safari 101 guide</a></p></div><div class="prac">{prac}</div></div></section>
<section class="band" id="trips" aria-labelledby="t-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Itineraries</span><h2 id="t-h">{c["name"]} itineraries</h2></div><p><a class="link" href="itineraries.html#{k}">Filter all itineraries</a></p></div>
<div class="trip-grid">{"".join(trip_card(t) for t in trips)}</div><p class="note mt">Every itinerary is a starting point: we tailor routes, lodges and pace to you.</p></div></section>
<section class="band sand" id="faq" aria-labelledby="f-h"><div class="wrap split" style="align-items:start">
<div><span class="eyebrow">{c["name"]} questions</span><h2 id="f-h">Good to know</h2><p><a class="link" href="safari-cost.html">What does a safari cost?</a></p></div>{faq_html(c["faq"])}</div></section>
<section class="band" aria-labelledby="o-h"><div class="wrap"><div class="head"><div><span class="eyebrow">Combine it</span><h2 id="o-h">Add another country</h2></div></div>
<div class="trip-grid">{"".join(trip_card(t) for t in others)}</div></div></section>
{cta_band(h2=f'Plan your {c["name"]} safari')}'''
    graph = [crumbs_ld([('Home', ''), (c['name'] + ' safaris', k + '.html')]), faq_ld(c['faq']),
             {'@type': 'TouristDestination', 'name': c['name'], 'description': c['lead'], 'url': SITE + k + '.html',
              'image': SITE + 'images/' + c['hero'] + '.webp',
              'includesAttraction': [{'@type': 'TouristAttraction', 'name': p[0], **({'url': SITE + PSLUG[p[0]] + '.html'} if p[0] in PSLUG else {})} for p in c['parks']] + [{'@type': 'TouristAttraction', 'name': p[0]} for p in c['more']]}]
    page(k + '.html', c['title'], c['desc'], body, cur=k, graph=graph, preload=c['hero'])

def trip(t):
    d = DETAIL[t['id']]
    tags = ''.join(f'<li>{e(x)}</li>' for x in t['tags'])
    incl = t.get('incl', INCL) + t.get('extra', [])
    excl = ['International flights and departure taxes', 'Visas and travel insurance', 'Drinks other than water on safari', 'Tips for guides and lodge staff', 'Optional activities such as balloon flights, unless listed']
    nights = sum(1 for x in d['days'] if x[4])
    glance = [('Duration', f'{t["days"]} days, {nights} nights'), ('Starts', d['start']), ('Ends', d['end']), ('Countries', cname(t)), ('Style', t['style']), ('Accommodation', d['level']), ('Best time', d['best'].split(';')[0]), ('Price', f'From ${t["price"]:,} per person')]
    gl = ''.join(f'<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in glance)
    days = ''
    for i, (title, text, travel, meals, stay) in enumerate(d['days']):
        note = lodge_note(stay)
        stay_html = f'<div class="dstay"><small>Overnight</small><b>{e(stay)}</b>{f"<p>{e(note)}</p>" if note else ""}</div>' if stay else '<div class="dstay"><small>Overnight</small><b>End of safari</b></div>'
        days += f'''<li class="day rv" id="day-{i + 1}"><span class="dnum" aria-hidden="true">{i + 1}</span><details{" open" if i < 2 else ""}><summary><small>Day {i + 1}</small><h3>{e(title)}</h3></summary>
<p>{e(text)}</p><dl class="dmeta"><div><dt>Travel</dt><dd>{e(travel)}</dd></div><div><dt>Meals</dt><dd>{e(meals)}</dd></div></dl>{stay_html}</details></li>'''
    route = ''.join(f'<li class="rv" style="--i:{i}"><small>{e(lbl)}</small><b>{e(place)}</b></li>' for i, (lbl, place, txt, stay) in enumerate(t['stops']))
    parks = ''.join(f'''<a class="pcard" href="{park_href(n)}"><figure>{img(PARKS[n][2], PARKS[n][3])}</figure><div><small class="ctry">{e(COUNTRIES[PARKS[n][0]]["name"])}</small><h3>{e(n)}</h3><p>{e(PARKS[n][4])}</p><em>{"Read the park guide" if n in PSLUG else "Explore " + e(COUNTRIES[PARKS[n][0]]["name"])}</em></div></a>''' for n in t['parks'] if n in PARKS)
    related = [x for x in TRIPS if x['id'] != t['id'] and (set(x['countries']) & set(t['countries']) or x['style'] == t['style'])][:3]
    faq = TRIP_FAQ + [('When is the best time for this trip?', d['best'])]
    tabs = [('overview', 'Overview'), ('itinerary', 'Day by day'), ('included', 'Included'), ('parks', 'Parks'), ('faq', 'FAQs')]
    tabnav = '<nav class="subnav" aria-label="On this page"><div class="wrap">' + ''.join(f'<a href="#{a}">{b}</a>' for a, b in tabs) + '</div></nav>'
    body = hero(t['img'], t['img_alt'], f'{t["days"]} days · {t["style"]} · {cname(t)}', e(t['title']), e(" → ".join(t["route"])) + '. ' + e(t['summary']),
                cta=f'<ul class="tags light">{tags}</ul>',
                crumbs=[('Home', 'index.html'), ('Itineraries', 'itineraries.html'), (t['title'], None)], short=True)
    body += tabnav + f'''
<section class="band" id="overview"><div class="wrap trip-top"><div>
<span class="eyebrow">Overview</span><h2>About this safari</h2>
{"".join(f"<p class='lead'>{e(x)}</p>" for x in d["overview"])}
<h2 class="mt2">Tour highlights</h2><ul class="ticks two">{"".join(f"<li>{e(x)}</li>" for x in d["highlights"])}</ul>
<h2 class="mt2">Route at a glance</h2><ol class="route-line">{route}</ol>
</div>
<aside class="price-card"><h2>At a glance</h2><dl class="sum">{gl}</dl>
<a class="btn clay" href="contact.html#{t["id"]}">Plan this safari</a><a class="btn ghost" style="color:var(--earth)" href="{WA}" rel="noopener">Enquire on WhatsApp</a>
<p class="note mt">Guide price per person sharing for a private trip. We confirm lodges and the exact price for your dates in writing.</p></aside>
</div></section>
<section class="band sand" id="itinerary" aria-labelledby="it-h"><div class="wrap narrow">
<div class="head"><div><span class="eyebrow">Day by day</span><h2 id="it-h">Your {t["days"]}-day itinerary</h2></div><p><button class="link btnlink" type="button" data-toggle-days>Expand all days</button></p></div>
<ol class="days">{days}</ol></div></section>
<section class="band" id="included" aria-labelledby="in-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">The details</span><h2 id="in-h">What is included</h2></div></div>
<div class="incl3"><div><h3>Included</h3><ul class="yes">{"".join(f"<li>{e(x)}</li>" for x in incl)}</ul></div><div><h3>Not included</h3><ul class="no">{"".join(f"<li>{e(x)}</li>" for x in excl)}</ul></div>
<div><h3>Good to know</h3><ul class="ticks">{"".join(f"<li>{e(x)}</li>" for x in d["notes"])}</ul><p class="note">{e(CHILD)}</p></div></div></div></section>
<section class="band sand" id="parks" aria-labelledby="pk-h"><div class="wrap"><div class="head"><div><span class="eyebrow">On this route</span><h2 id="pk-h">Parks you will visit</h2></div></div><div class="pgrid">{parks}</div></div></section>
<section class="band" id="faq" aria-labelledby="fq-h"><div class="wrap split" style="align-items:start"><div><span class="eyebrow">Questions</span><h2 id="fq-h">About this trip</h2><p><a class="link" href="safari-guide.html">Safari 101: planning and packing</a></p></div>{faq_html(faq)}</div></section>
<section class="band sand" aria-labelledby="rl-h"><div class="wrap"><div class="head"><div><span class="eyebrow">More journeys</span><h2 id="rl-h">You may also like</h2></div></div>
<div class="trip-grid">{"".join(trip_card(x) for x in related)}</div></div></section>
{cta_band(h2='Make this journey yours', lead='Add nights, change lodges, add the beach or another country. Tell us what you have in mind.')}'''
    desc = f'{t["days"]}-day {t["style"].lower()} safari in {cname(t)}: ' + ' → '.join(t['route']) + f'. Day-by-day itinerary, lodges and meals. Private, tailor-made, from ${t["price"]:,} per person.'
    tl = trip_ld(t)
    tl['itinerary'] = {'@type': 'ItemList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'item': {'@type': 'TouristAttraction', 'name': f'Day {i + 1}: {x[0]}', 'description': x[1]}} for i, x in enumerate(d['days'])]}
    page(t['id'] + '.html', f'{t["title"]}: {t["days"]}-Day {cname(t)} Safari | African Nature Trek Safaris', desc, body, cur='itineraries.html', preload=t['img'],
         graph=[crumbs_ld([('Home', ''), ('Itineraries', 'itineraries.html'), (t['title'], t['id'] + '.html')]), tl, faq_ld(faq)])

def month_panels():
    tabs = ''.join(f'<button type="button" role="tab" id="mt-{i}" aria-controls="mp-{i}" aria-selected="{"true" if i == 0 else "false"}" data-month="{i}">{m[:3]}</button>' for i, (m, *_) in enumerate(MONTH_GUIDE))
    panels = ''
    for i, (m, weather, top, why, also) in enumerate(MONTH_GUIDE):
        p = PG[top]
        also_html = ''.join(f'<li><a href="{a}.html">{e(PG[a]["short"])}</a></li>' for a in also)
        panels += f'''<div class="mpanel" role="tabpanel" id="mp-{i}" aria-labelledby="mt-{i}"{"" if i == 0 else " hidden"}><figure>{img(p["img"], PARKS[p["name"]][3])}</figure><div>
<span class="eyebrow">{m} · Top pick</span><h3><a href="{top}.html">{e(p["short"])}, {COUNTRIES[p["country"]]["name"]}</a></h3><p class="lead">{e(why)}</p><p><b>Weather:</b> {e(weather)}</p><p><b>Also good in {m}:</b></p><ul class="chips">{also_html}</ul></div></div>'''
    return f'<div class="months-tabs" data-months><div class="mtabs" role="tablist" aria-label="Choose a month">{tabs}</div>{panels}</div>'

def when():
    notes = [('January and February','Dry, hot and excellent across Kenya and Tanzania. Calving season in the southern Serengeti. A good gorilla window in Rwanda and Uganda.'),
             ('March to May','The long rains, heaviest in April and May. Fewer vehicles and lower lodge rates; some forest trails are muddy and a few camps close.'),
             ('June to October','The classic safari season. Dry, cool mornings, animals gather at water. The Great Migration reaches the Maasai Mara from about July. Book early.'),
             ('November and December','The short rains bring green landscapes, newborn animals and migrant birds, usually as afternoon showers. Busy again over Christmas.')]
    faq = [('What is the best month for a Kenya safari?','July to October for the Great Migration in the Maasai Mara, or January to February for dry, warm weather with fewer crowds.'),
           ('Can I go on safari in the rainy season?','Yes. Rain usually falls in short bursts, the parks are green and quiet and rates are lower. We choose parks and lodges that work well in wet months.'),
           ('When is the best time for gorilla trekking?','June to September and December to February are drier, which makes the hikes easier. Gorillas can be trekked all year.'),
           ('Where is the Great Migration each month?','Roughly: the southern Serengeti from December to March, the western Serengeti from May to July, and the northern Serengeti and Maasai Mara from July to October.')]
    mig = [('Dec to Mar','Southern Serengeti','Calving on the Ndutu plains','serengeti'),('Apr to May','Central Serengeti','The herds move north-west in the rains','serengeti'),('Jun to Jul','Western Corridor','Grumeti River crossings','serengeti'),('Jul to Oct','Northern Serengeti and Maasai Mara','Mara River crossings','masai-mara'),('Nov','Heading south','Back through the eastern Serengeti','serengeti')]
    migh = ''.join(f'<li class="rv" style="--i:{i}"><small>{e(a)}</small><b><a href="{s}.html">{e(b)}</a></b><p>{e(c)}</p></li>' for i, (a, b, c, s) in enumerate(mig))
    body = hero('tanzania-hero', 'Sunset over acacia trees in the Serengeti', 'Best time to travel', 'When to go on safari <em>in East Africa</em>',
                'East Africa has two rainy seasons and two dry ones. Here is how they play out in Kenya, Tanzania, Rwanda and Uganda, where the migration is, and our top pick for every month.',
                cta='<div class="cta"><a class="btn clay" href="#months">Travel by month</a><a class="btn ghost" href="#migration">Migration calendar</a></div>',
                crumbs=[('Home', 'index.html'), ('When to go', None)], short=True)
    body += f'''<section class="band" id="months" aria-labelledby="m-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">Travel by month</span><h2 id="m-h">Where to go, month by month</h2></div><p class="lead">Pick a month to see our top park, the weather and other good options.</p></div>
{month_panels()}</div></section>
<section class="band earth" id="migration" aria-labelledby="mg-h"><div class="wrap">
<div class="head"><div><span class="eyebrow">The Great Migration</span><h2 id="mg-h">Following the herds</h2></div><p class="lead" style="color:#e2e5d6">About 1.5 million wildebeest circle the Serengeti and the Maasai Mara each year. Timing shifts with the rains.</p></div>
<ol class="mig">{migh}</ol></div></section>
<section class="band sand"><div class="wrap"><div class="head"><div><span class="eyebrow">Country by country</span><h2>Safari calendar</h2></div><p class="lead">Broad patterns only: weather varies year to year. Tell us your dates and we will suggest the best parks for them.</p></div>
{months_rows(COUNTRIES)}<div class="notes">{"".join(f"<article class='rv'><h3>{e(a)}</h3><p>{e(b)}</p></article>" for a, b in notes)}</div></div></section>
<section class="band"><div class="wrap split" style="align-items:start"><div><span class="eyebrow">Questions</span><h2>Timing your trip</h2></div>{faq_html(faq)}</div></section>
{cta_band()}'''
    page('when-to-go.html', 'Best Time for a Safari in East Africa: Month-by-Month Guide | African Nature Trek Safaris',
         'Month-by-month safari guide for Kenya, Tanzania, Rwanda and Uganda: where to go each month, Great Migration timing, dry and rainy seasons and the best months for gorilla trekking.',
         body, cur='when-to-go.html', preload='tanzania-hero', graph=[crumbs_ld([('Home', ''), ('When to go', 'when-to-go.html')]), faq_ld(faq)])

def cost_page():
    tiers = ''.join(f'<article class="tier rv"><small>{e(a)}</small><b>{e(b)}</b><span>per person per day</span><p>{e(c)}</p></article>' for a, b, c in COST['tiers'])
    parts = ''.join(f'<div class="rv"><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in COST['parts'])
    rows = ''.join(f'<tr><th scope="row"><a href="{t["id"]}.html">{e(t["title"])}</a></th><td>{t["days"]} days</td><td>{e(cname(t))}</td><td>${t["price"]:,}</td><td>${round(t["price"] / t["days"]):,}</td></tr>' for t in sorted(TRIPS, key=lambda x: x['price']))
    body = hero('safari-camp', 'Safari tents among acacia trees', 'Safari costs', 'What does a safari <em>really cost?</em>',
                'An honest breakdown of East African safari prices: park fees, gorilla permits, lodges, vehicles and flights, with our own itinerary prices for comparison.',
                crumbs=[('Home', 'index.html'), ('Guides', 'safari-guide.html'), ('Safari costs', None)], short=True)
    body += f'''<section class="band"><div class="wrap"><div class="head"><div><span class="eyebrow">Budget levels</span><h2>Typical prices per person per day</h2></div><p class="lead">Rough guides for a private safari with two people sharing, including lodges, meals, park fees, vehicle and guide.</p></div>
<div class="tiers">{tiers}</div></div></section>
<section class="band sand"><div class="wrap"><div class="head"><div><span class="eyebrow">Where the money goes</span><h2>What makes up the price</h2></div></div><div class="svc">{parts}</div></div></section>
<section class="band"><div class="wrap"><div class="head"><div><span class="eyebrow">Our prices</span><h2>African Nature Trek Safaris itineraries compared</h2></div><p class="lead">Guide prices per person sharing for a private trip.</p></div>
<div class="tbl-wrap"><table class="season"><thead><tr><th scope="col">Itinerary</th><th scope="col">Length</th><th scope="col">Countries</th><th scope="col">From</th><th scope="col">Per day</th></tr></thead><tbody>{rows}</tbody></table></div></div></section>
<section class="band earth"><div class="wrap split" style="align-items:start"><div><span class="eyebrow">Spend less</span><h2>Ways to save</h2></div><ul class="ticks light">{"".join(f"<li>{e(x)}</li>" for x in COST["save"])}</ul></div></section>
<section class="band"><div class="wrap split" style="align-items:start"><div><span class="eyebrow">Questions</span><h2>Safari cost FAQs</h2></div>{faq_html(COST["faq"])}</div></section>
{cta_band(h2='Get a clear, written price', lead='Tell us your dates, group and wish list, and we reply with an itinerary and an exact price.')}'''
    page('safari-cost.html', 'How Much Does a Safari Cost in East Africa? 2026 Guide | African Nature Trek Safaris',
         'Safari costs in Kenya, Tanzania, Rwanda and Uganda explained: 2026 park fees, gorilla and chimpanzee permits, lodge levels, flights and price per day, with ways to save.',
         body, cur='safari-cost.html', preload='safari-camp', graph=[crumbs_ld([('Home', ''), ('Safari costs', 'safari-cost.html')]), faq_ld(COST['faq'])])

def guide_page():
    toc = ''.join(f'<li><a href="#g{i}">{e(a)}</a></li>' for i, (a, b) in enumerate(GUIDE))
    secs = ''.join(f'<section class="gsec rv" id="g{i}"><span class="num">{i + 1:02d}</span><div><h2>{e(a)}</h2><p>{e(b)}</p></div></section>' for i, (a, b) in enumerate(GUIDE))
    body = hero('game-drive', 'Open safari vehicle parked under trees', 'Safari 101', 'Everything you need <em>before your safari</em>',
                'Choosing a trip, vehicles, a day on safari, packing, health, visas, tipping and photography: our practical guide for first-time and returning travellers.',
                crumbs=[('Home', 'index.html'), ('Guides', None), ('Safari 101', None)], short=True)
    body += f'''<section class="band"><div class="wrap guide"><aside class="toc"><b>In this guide</b><ol>{toc}</ol><a class="btn clay" href="contact.html">Ask us anything</a></aside><div>{secs}</div></div></section>
<section class="band sand"><div class="wrap"><div class="head"><div><span class="eyebrow">Related guides</span><h2>Keep planning</h2></div></div>
<div class="svc"><div><h3><a href="when-to-go.html">When to go</a></h3><p>Where to go each month, and where the migration is.</p></div><div><h3><a href="safari-cost.html">Safari costs</a></h3><p>Park fees, permits, lodges and budgets explained.</p></div><div><h3><a href="park-guides.html">Park guides</a></h3><p>Eighteen parks and reserves in depth.</p></div><div><h3><a href="experiences.html">Experiences</a></h3><p>Gorillas, balloons, walks and boat safaris.</p></div></div></div></section>
<section class="band"><div class="wrap split" style="align-items:start"><div><span class="eyebrow">Questions</span><h2>Safari FAQs</h2></div>{faq_html(GUIDE_FAQ)}</div></section>
{cta_band()}'''
    page('safari-guide.html', 'Safari 101: How to Plan an East Africa Safari (Packing, Visas, Tipping) | African Nature Trek Safaris',
         'Practical safari planning guide: choosing a safari, vehicles, a typical day, what to pack, health, visas, tipping, safety, photography and travelling with children in East Africa.',
         body, cur='safari-guide.html', preload='game-drive', graph=[crumbs_ld([('Home', ''), ('Safari 101', 'safari-guide.html')]), faq_ld(GUIDE_FAQ)])

LIVE = [(m, PG[top]['short'], top, why) for m, w, top, why, also in MONTH_GUIDE]

# ---------------------------------------------------------------- run
# ---------------------------------------------------------------- v15: safari styles, inspiration, new nav
SSTYLES = [
 ('migration', 'Great Migration safaris', 'wildebeest-herd', 'Wildebeest herds on the Serengeti plains',
  'Follow two million wildebeest and zebra around the Serengeti and the Maasai Mara.',
  'The herds move in a loop all year. From July to October they cross the Mara River between the northern Serengeti and the Maasai Mara, and from January to March they calve on the short-grass plains of the southern Serengeti. We place your camp where the herds are likely to be that month, and drive you across the Isebania border when the trip covers both countries.',
  'Jul to Oct for river crossings; Jan to Mar for calving', '7 to 13 days',
  ['serengeti-migration-safari', 'east-africa-grand-safari', 'classic-kenya-safari']),
 ('gorilla', 'Gorilla and primate trekking', 'gorilla-trekking', 'Mountain gorilla among forest leaves',
  'An hour with a mountain gorilla family, and chimpanzees in the Kibale forest.',
  'Rangers lead groups of up to eight through Bwindi in Uganda or Volcanoes in Rwanda. Treks take from one to six hours, and the hour with the family is unforgettable. Uganda adds chimpanzee tracking in Kibale and tree-climbing lions in Queen Elizabeth. Permits are limited, so book three to six months ahead.',
  'Jun to Sep and Dec to Feb, the drier months', '4 to 11 days',
  ['rwanda-gorilla-express', 'uganda-gorillas-chimpanzees-safari', 'ultimate-primate-safari']),
 ('classic', 'Classic Big Five safaris', 'lions-resting', 'Lions resting in the grass of the Maasai Mara',
  'Lion, leopard, elephant, buffalo and rhino, on a first safari that covers the best parks.',
  'The classic route links three or four very different parks: Amboseli for elephants under Kilimanjaro, Lake Nakuru for rhino, and the Maasai Mara or the Serengeti for big cats. Two or three nights in each park keeps the pace easy, with game drives at dawn and late afternoon.',
  'Jun to Oct, and Jan to Feb', '7 to 10 days',
  ['classic-kenya-safari', 'east-africa-grand-safari', 'serengeti-migration-safari']),
 ('beach', 'Bush and beach', 'zanzibar-stone-town', 'Narrow street in Stone Town, Zanzibar',
  'Finish the dust and early starts with white sand on the Indian Ocean.',
  'Pair a safari with Diani on the Kenyan coast or the island of Zanzibar. Tsavo sits on the road to the coast, and Zanzibar is a short flight from Arusha. The beach days give the trip a slower ending, with time for snorkelling, dhow sailing or Stone Town.',
  'Jun to Oct, and Dec to Mar', '9 to 12 days',
  ['bush-and-beach-kenya-safari', 'tanzania-safari-and-zanzibar', 'kenya-honeymoon-safari']),
 ('family', 'Family safaris', 'elephant-calf', 'Elephant and calf in Samburu, Kenya',
  'Shorter drives, family rooms, a pool after the morning drive and guides who love children.',
  'We choose camps that welcome children, with family tents and flexible meal times. Drives are shorter, and there is always something to do back at camp, from tracking footprints to meeting a Maasai warrior. Kenya works best for younger children, with good roads and short distances.',
  'School holidays: Jul to Aug, and Dec to Jan', '7 to 10 days',
  ['family-kenya-safari', 'bush-and-beach-kenya-safari', 'classic-kenya-safari']),
 ('honeymoon', 'Honeymoon safaris', 'balloon-safari', 'Hot-air balloon over the plains at dawn',
  'Small camps, private dinners, a balloon at dawn and a few nights by the sea.',
  'A honeymoon safari moves more slowly. We choose intimate camps with views, add a hot-air balloon flight and a bush dinner, and fly between parks where the road would take most of a day. Most couples finish with three or four nights on the coast.',
  'Jun to Oct, and Dec to Mar', '9 to 12 days',
  ['kenya-honeymoon-safari', 'tanzania-safari-and-zanzibar', 'bush-and-beach-kenya-safari']),
]
SSTYLE = {s[0]: s for s in SSTYLES}

INSPIRE = [
 ('experiences.html', 'game-drive', 'Open safari vehicle parked under trees', 'Experiences', 'Safari experiences beyond the game drive', 'Balloons at dawn, boat safaris, walking with Maasai guides and gorilla treks.'),
 ('when-to-go.html', 'serengeti-migration', 'Wildebeest herds grazing in the Serengeti', 'When to go', 'Where to go, month by month', 'The best parks for every month, and when the migration is where.'),
 ('safari-guide.html', 'kenya-red-road', 'Red dirt road across the Kenyan savanna', 'First safari', 'Your first safari, explained', 'How long to go, what to pack, visas, tipping and staying safe.'),
 ('safari-styles.html#gorilla', 'volcanoes-gorilla', 'Mountain gorilla in Volcanoes National Park', 'Gorillas', 'Gorilla trekking in Rwanda and Uganda', 'Permits, fitness, what the trek is like and where to stay.'),
 ('park-guides.html', 'ngorongoro-crater', 'The floor of the Ngorongoro Crater', 'Park guides', '18 parks and reserves', 'What to see in each park, the best months and where to stay.'),
 ('safari-cost.html', 'safari-camp', 'Safari tents among acacia trees', 'Costs', 'What a safari really costs', '2026 park fees, permits, budget levels and how to save.'),
 ('safari-styles.html#migration', 'hero-mara-crossing', 'Wildebeest crossing the Mara River', 'The Great Migration', 'Following the herds', 'River crossings, calving season and where to be each month.'),
 ('safari-styles.html#beach', 'zanzibar-stone-town', 'Narrow street in Stone Town, Zanzibar', 'Bush and beach', 'Safari, then the sea', 'Diani and Zanzibar, and how to fit the coast into your trip.'),
]

NAV = [('Destinations', None), ('When to go', 'when-to-go.html'), ('Safari styles', 'S'), ('Trips', 'itineraries.html'), ('Inspiration', 'I'), ('About', 'about.html')]

def header(cur):
    dd = ''.join(f'<li><a href="{k}.html"{" aria-current=page" if cur == k else ""}>{c["name"]} <small>{e(c["tagline"].split(",")[0])}</small></a></li>' for k, c in COUNTRIES.items())
    dd += '<li><a href="park-guides.html">All park guides <small>Mara, Serengeti, Bwindi and more</small></a></li>'
    sd = ''.join(f'<li><a href="safari-styles.html#{k}">{e(n)}</a></li>' for k, n, *_ in SSTYLES) + '<li><a href="safari-styles.html">All safari styles</a></li>'
    idd = '<li><a href="inspiration.html">All inspiration <small>Ideas, guides and experiences</small></a></li>' + ''.join(f'<li><a href="{h}">{e(lab)} <small>{e(t)}</small></a></li>' for h, _i, _a, lab, t, _d in INSPIRE if '#' not in h)
    links = ''
    for label, href in NAV:
        if href is None:
            links += f'<div class="dd"><button type="button" aria-expanded="false">Destinations</button><ul>{dd}</ul></div>'
        elif href == 'S':
            links += f'<div class="dd"><button type="button" aria-expanded="false">Safari styles</button><ul>{sd}</ul></div>'
        elif href == 'I':
            links += f'<div class="dd"><button type="button" aria-expanded="false">Inspiration</button><ul>{idd}</ul></div>'
        else:
            links += f'<a href="{href}"{" aria-current=page" if cur == href else ""}>{label}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<div class="topbar"><div class="wrap"><span><a href="tel:{PHONE_RAW}">{PHONE}</a><a href="mailto:{EMAIL}">{EMAIL}</a></span><span class="hide-s"><a href="contact.html">Contact us</a> · 24/7 support on safari</span></div></div>
<header class="site-head"><div class="wrap">
<a class="logo" href="index.html" aria-label="{BRAND} home"><b>African Nature Trek <i>Safaris</i></b><small>East & Southern Africa</small></a>
<button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span></button>
<nav id="nav" class="nav" aria-label="Main">{links}<a class="btn clay" href="contact.html">Make an enquiry</a>
<div class="nav-extra"><span>Talk to a safari planner</span><a href="tel:{PHONE_RAW}">{PHONE}</a><a href="{WA}" rel="noopener">Chat on WhatsApp</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="contact.html">Contact page</a></div></nav>
</div></header>'''

def style_tiles(cls='style-tiles'):
    return f'<div class="{cls}">' + ''.join(f'<a href="safari-styles.html#{k}"><figure>{img(i, alt)}</figure><span><b>{e(n)}</b><small>{e(short)}</small></span></a>' for k, n, i, alt, short, *_ in SSTYLES) + '</div>'

def styles_page():
    body = hero('walking-safari', 'Guests on a walking safari with a ranger', 'Safari styles', 'Find your <em>kind of safari</em>',
                'The migration, gorillas, a first Big Five safari, a family trip, a honeymoon or bush and beach. Choose a style, then we shape the route around you.',
                crumbs=[('Home', 'index.html'), ('Safari styles', None)], short=True)
    body += f'''<section class="band"><div class="wrap"><div class="head"><div><span class="eyebrow">Six ways to travel</span><h2>Choose a <em>style</em></h2></div><p class="lead">Each style below has its own best months, length and sample itineraries. Most trips mix two, such as gorillas with a classic safari, or the migration with a beach.</p></div>
{style_tiles()}</div></section>'''
    for n_, (k, n, i, alt, short, long_, best, length, trips) in enumerate(SSTYLES):
        cards = ''.join(trip_card(TRIP[x]) for x in trips)
        body += f'''<section class="band style-sec{' sand' if n_ % 2 else ''}" id="{k}" aria-labelledby="st-{k}"><div class="wrap">
<div class="style-split{' flip' if n_ % 2 else ''}"><figure class="rv">{img(i, alt)}</figure><div class="rv"><span class="eyebrow">Safari style</span><h2 id="st-{k}">{e(n)}</h2><p class="lead">{e(short)}</p><p>{e(long_)}</p>
<dl class="style-facts"><div><dt>Best time</dt><dd>{e(best)}</dd></div><div><dt>Typical length</dt><dd>{e(length)}</dd></div></dl></div></div>
<h3 class="style-trips-h">Itineraries for this style</h3><div class="trip-grid three">{cards}</div></div></section>'''
    body += cta_band(h2='Not sure which style fits?', lead='Tell us who is travelling, when, and what you most want to see. We will suggest a style and a route, with a clear price.')
    page('safari-styles.html', 'Safari Styles: Migration, Gorilla, Family, Honeymoon & Beach Safaris | African Nature Trek Safaris',
         'Choose your kind of East Africa safari: Great Migration, gorilla and primate trekking, classic Big Five, family, honeymoon, and bush and beach, with sample itineraries.',
         body, cur='safari-styles.html', preload='walking-safari', graph=[crumbs_ld([('Home', ''), ('Safari styles', 'safari-styles.html')])])

def inspire_tiles(items, cls='insp-grid'):
    return f'<div class="{cls}">' + ''.join(f'<a href="{h}"><figure>{img(i, alt)}</figure><small class="ctry">{e(lab)}</small><h3>{e(t)}</h3><p>{e(d)}</p></a>' for h, i, alt, lab, t, d in items) + '</div>'

def inspiration_page():
    body = hero('balloon-safari', 'Hot-air balloon over the plains at dawn', 'Inspiration', 'Ideas for your <em>safari</em>',
                'Where to go and when, what it costs, what to pack and the experiences worth adding. Written by the people who plan and run the trips.',
                crumbs=[('Home', 'index.html'), ('Inspiration', None)], short=True)
    m0 = int(TODAY[5:7]) - 1
    lm, ls, lk, lw = LIVE[m0]
    body += f'''<section class="band"><div class="wrap"><div class="head"><div><span class="eyebrow">Get inspired</span><h2>Read, then <em>plan</em></h2></div><p class="lead">Start with the month you can travel, or with the one thing you most want to see.</p></div>
{inspire_tiles(INSPIRE)}</div></section>
<section class="band sand"><div class="wrap now-grid"><figure class="rv">{img(PG[lk]['img'], 'Safari scene in ' + ls)}</figure><div class="rv"><span class="eyebrow">Right now · {lm}</span><h2>This month, go to <em>{e(ls)}</em></h2><p class="lead">{e(lw)}</p><p class="now-links"><a class="btn dark" href="{lk}.html">Read the park guide</a><a class="link" href="when-to-go.html#months">Where to go every month</a></p></div></div></section>
<section class="band"><div class="wrap"><div class="head"><div><span class="eyebrow">Safari styles</span><h2>Find your <em>kind of safari</em></h2></div><p class="lead"><a class="link" href="safari-styles.html">Compare all six styles</a></p></div>{style_tiles()}</div></section>'''
    page('inspiration.html', 'Safari Inspiration: Ideas, Guides & Experiences in East Africa | African Nature Trek Safaris',
         'Safari ideas and guides for Kenya, Tanzania, Rwanda and Uganda: when to go, costs, first-safari advice, gorilla trekking, the Great Migration and bush and beach trips.',
         body, cur='inspiration.html', preload='balloon-safari', graph=[crumbs_ld([('Home', ''), ('Inspiration', 'inspiration.html')])])

def home():
    dest = ''.join(f'''<a class="dest" href="{k}.html"><figure>{img(c["card"], c["alt_card"], sizes="25vw")}</figure><div><h3>{c["name"]}</h3><p>{e(c["tagline"])}.</p><p class="when">Best: {e(c["facts"][0][1])}</p><span class="more">Explore {c["name"]} <span aria-hidden="true">→</span></span></div></a>''' for k, c in COUNTRIES.items())
    trips = ''.join(trip_card(TRIP[x]) for x in ['classic-kenya-safari', 'serengeti-migration-safari', 'uganda-gorillas-chimpanzees-safari', 'bush-and-beach-kenya-safari'])
    import json as _j
    m0 = int(TODAY[5:7]) - 1
    live_data = [[m, w, k, why, PG[k]['img']] for m, w, k, why in LIVE]
    lm, ls, lk, lw, li = live_data[m0]
    months = ''.join(f'<a href="{k}.html"{" class=on" if i == m0 else ""}><b>{m[:3]}</b><span>{e(w)}</span></a>' for i, (m, w, k, why, _im) in enumerate(live_data))
    diff = [
        ('Honest advice', 'We tell you when a park is too crowded, a camp is not worth the price or a route has too much driving. You get our real opinion, not a sales pitch.'),
        ('Support on the ground', 'We are based in Kenya and reachable 24 hours a day while you travel. If a flight is late or a road is closed, we sort it out on the spot.'),
        ('Private by default', 'Every trip has its own vehicle and its own driver-guide. You set the pace, stay longer with a sighting and stop whenever you like.'),
        ('A named camp every night', 'Before you book, you see exactly where you sleep each night, chosen to fit your budget. No "or similar" surprises.'),
        ('Our people', 'The planners who help you choose the camps are the same people who look after you on the road, and they have driven every route we sell.'),
    ]
    diffh = ''.join(f'<div><h3>{e(a)}</h3><p>{e(b)}</p></div>' for a, b in diff)
    strip = [('inspiration.html', 'balloon-safari', 'Hot-air balloon over the plains at dawn', 'Safari inspiration'),
             ('safari-guide.html', 'kenya-red-road', 'Red dirt road across the Kenyan savanna', 'Your first safari'),
             ('safari-styles.html#gorilla', 'volcanoes-gorilla', 'Mountain gorilla in Volcanoes National Park', 'Gorilla trekking'),
             ('safari-styles.html#migration', 'serengeti-migration', 'Wildebeest herds grazing in the Serengeti', 'The Great Migration')]
    striph = ''.join(f'<a href="{h}"><figure>{img(i, alt)}</figure><span>{e(t)} <i aria-hidden="true">→</i></span></a>' for h, i, alt, t in strip)
    body = f'''
{hero_slider()}

<section class="band intro-yz" aria-labelledby="intro-h"><div class="wrap narrow rv">
<h2 id="intro-h">A safari that fits <em>you</em></h2>
<p class="lead">African Nature Trek Safaris is a Kenyan team that plans private safaris across East and Southern Africa, from the Maasai Mara and the Serengeti to the Okavango Delta, Victoria Falls and Cape Town. We start with how you like to travel, then build the route, the camps and the pace around it.</p>
<details class="readmore"><summary><span class="o">Read more</span><span class="c">Read less</span></summary>
<p>Some people want the Great Migration at its peak. Others want an hour with a gorilla family, a first safari with the children or a honeymoon that ends on the Indian Ocean. Every itinerary on this site is a starting point, and we change the parks, the camps and the number of nights until it is right.</p>
<p>Because we are based here, we know which camps are worth the money, which roads are slow after the rains and where the herds were last week. That knowledge goes into every quote, along with a clear price and no hidden extras.</p></details>
<div class="cta center"><a class="btn dark" href="contact.html">Talk to a safari planner</a><a class="btn line" href="inspiration.html">Get inspired</a></div></div></section>

<div class="wrap"><ul class="trust-row" aria-label="Why travel with us"><li>Kenyan team</li><li>Private vehicle and guide</li><li>A named camp every night</li><li>24/7 support on safari</li></ul></div>

<section class="band" id="destinations" aria-labelledby="dest-h"><div class="wrap">
<div class="head-yz"><h2 id="dest-h">Popular destinations</h2><a class="link" href="park-guides.html">View all {len(PG)} park guides</a></div>
<div class="dest-grid">{dest}</div></div></section>

<section class="band sand" aria-labelledby="diff-h"><div class="wrap">
<div class="head-yz"><h2 id="diff-h">The African Nature Trek <em>difference</em></h2><span class="links"><a class="link" href="about.html">About us</a><a class="link" href="contact.html">Make an enquiry</a></span></div>
<div class="diff-grid">{diffh}</div></div></section>

<section class="band" aria-label="Safari ideas"><div class="wrap"><div class="strip">{striph}</div></div></section>
<section class="quote-yz">{img('wildebeest-herd', 'Wildebeest herd on the open plains')}<div class="wrap"><blockquote><p>Stay longer in fewer places. Three nights in one camp will show you more than a different lodge every night.</p><cite>The African Nature Trek Safaris team</cite></blockquote></div></section>

<section class="band" aria-labelledby="trips-h"><div class="wrap">
<div class="head-yz"><h2 id="trips-h">Popular trips</h2><a class="link" href="itineraries.html">View all {len(TRIPS)} trips</a></div>
<div class="trip-grid four">{trips}</div></div></section>

<section class="band earth" aria-labelledby="styles-h"><div class="wrap">
<div class="head-yz"><h2 id="styles-h">Safari styles</h2><a class="link" href="safari-styles.html">See all safari styles</a></div>
{style_tiles()}</div></section>

<section class="band now" aria-labelledby="now-h" data-live='{e(_j.dumps(live_data))}'><div class="wrap">
<div class="head-yz"><h2 id="now-h-2">Where to go, month by month</h2><a class="link" href="when-to-go.html#months">Full month-by-month guide</a></div>
<div class="months-yz">{months}</div>
<div class="now-grid"><figure class="rv">{img(li, 'Safari scene in ' + ls, cls='now-img')}</figure>
<div class="rv"><span class="eyebrow">Right now · <span data-live-month>{lm}</span></span>
<h3 class="h2" id="now-h">This month, go to <em data-live-where>{e(ls)}</em></h3>
<p class="lead" data-live-why>{e(lw)}</p>
<p class="now-links"><a class="btn dark" data-live-link href="{lk}.html">Read the park guide</a></p></div></div></div></section>

<section class="band sand plan" aria-labelledby="plan-h"><div class="wrap plan-grid">
<div class="plan-intro rv"><h2 id="plan-h">Safari planning</h2>
<p class="lead">Straight answers from the team that plans and runs your trip. Open one, or <a class="link" href="inspiration.html">browse all our safari ideas</a>.</p>
<figure>{img('safari-camp', 'Safari tents among acacia trees in a Kenyan conservancy')}</figure></div>
<div class="plan-list rv">
<details open><summary>First-time safari</summary><p>Most first safaris are seven to ten days in one or two countries, with two or three nights in each park so you are not packing every morning. Kenya alone, or Kenya with the Serengeti, is the easiest start.</p><a class="link" href="safari-guide.html">Your first safari</a></details>
<details><summary>Best time to visit</summary><p>June to October is dry and the easiest for game viewing across all four countries. January and February are a second dry window, and the Serengeti calving season. April and May bring the long rains and the lowest prices.</p><a class="link" href="when-to-go.html">When to go</a></details>
<details><summary>Family safaris</summary><p>We choose camps that welcome families, keep drives shorter and add a pool or a beach day. Gorilla trekking has a minimum age of 15.</p><a class="link" href="safari-styles.html#family">Family safaris</a></details>
<details><summary>Honeymoons</summary><p>Fewer driving days, smaller camps and a few nights on the Indian Ocean coast. We can fly you between parks where the road would take most of a day.</p><a class="link" href="safari-styles.html#honeymoon">Honeymoon safaris</a></details>
<details><summary>The Great Migration</summary><p>The river crossings usually run from July to October, in the northern Serengeti and the Maasai Mara. Calving happens in the southern Serengeti from January to March.</p><a class="link" href="safari-styles.html#migration">Migration safaris</a></details>
<details><summary>What a safari costs</summary><p>Park fees, the camp and the vehicle make up most of the price. A private mid-range safari usually runs at about $300 to $450 per person a day, and gorilla permits are extra.</p><a class="link" href="safari-cost.html">Safari costs</a></details>
<details><summary>Why African Nature Trek</summary><p>A Kenyan team, a private vehicle and guide on every trip, a named camp for every night and support around the clock while you travel.</p><a class="link" href="about.html">About us</a></details>
</div></div></section>'''
    page('index.html', 'Kenya Safari Tours & East Africa Safaris | African Nature Trek Safaris',
         'Private, tailor-made safaris in Kenya, Tanzania, Rwanda and Uganda from a Kenyan safari team: the Maasai Mara, the Serengeti migration, Amboseli and gorilla trekking.',
         body, cur='index.html', preload='hero-mara-crossing',
         graph=[{'@type': 'ItemList', 'name': 'Safari itineraries', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': SITE + t['id'] + '.html', 'name': t['title']} for i, t in enumerate(TRIPS)]}])


# ---------------------------------------------------------------- v18: Yellow Zebra-style header, mega menu, hero slider
REGION_LINE = 'East & Southern Africa'
TOP_AREAS = ['masai-mara', 'serengeti', 'okavango-delta', 'kruger', 'volcanoes', 'victoria-falls']

def header(cur):
    def lk(h, n):
        return f'<li><a href="{h}"{" aria-current=page" if cur == h.split("#")[0] else ""}>{e(n)}</a></li>'
    def col(title, items):
        return f'<div class="mm-col"><b>{e(title)}</b><ul>{"".join(lk(h, n) for h, n in items)}</ul></div>'
    east = [(f'{k}.html', c['name']) for k, c in COUNTRIES.items() if c.get('region') == 'east']
    south = [(f'{k}.html', c['name']) for k, c in COUNTRIES.items() if c.get('region') == 'south']
    top = [(f'{k}.html', PG[k]['short']) for k in TOP_AREAS]
    dest = col('Top safari areas', top) + col('East Africa', east) + col('Southern Africa', south) + col('Plan', [('park-guides.html', f'All {len(PG)} park guides'), ('when-to-go.html', 'When to go'), ('safari-cost.html', 'Safari costs')])
    et = [(f'{t["id"]}.html', t['title']) for t in TRIPS if all(COUNTRIES[c].get('region') == 'east' for c in t['countries'])]
    st = [(f'{t["id"]}.html', t['title']) for t in TRIPS if any(COUNTRIES[c].get('region') == 'south' for c in t['countries'])]
    trips = col('East Africa trips', et[:6]) + col('Southern Africa trips', st) + col('By length', [('itineraries.html#short', 'Up to 7 days'), ('itineraries.html#medium', '8 to 10 days'), ('itineraries.html#long', '11 days or more'), ('itineraries.html', 'All trips')])
    styles = col('Safari styles', [(f'safari-styles.html#{k}', n) for k, n, *_ in SSTYLES]) + col('Popular', [('safari-styles.html#migration', 'The Great Migration'), ('safari-styles.html#gorilla', 'Gorilla trekking'), ('safari-styles.html', 'All safari styles')])
    insp = col('Inspiration', [(h, t) for h, _i, _a, lab, t, _d in INSPIRE if '#' not in h]) + col('More ideas', [('inspiration.html', 'All inspiration'), ('experiences.html', 'Experiences'), ('safari-styles.html', 'Safari styles')])
    first = col('Your first safari', [('safari-guide.html', 'Safari 101: planning and packing'), ('safari-cost.html', 'What a safari costs'), ('when-to-go.html', 'When to go'), ('safari-styles.html#classic', 'A classic first safari')])
    def mega(label, inner, foot):
        return f'<div class="dd mega"><button type="button" aria-expanded="false">{label}</button><div class="mm"><div class="mm-cols">{inner}</div><div class="mm-foot">{foot}</div></div></div>'
    arrow = ' <span aria-hidden="true">→</span>'
    links = mega('Destinations', dest, f'<a href="park-guides.html">All destinations{arrow}</a><a href="when-to-go.html">When to go{arrow}</a>')
    links += f'<a href="when-to-go.html"{" aria-current=page" if cur == "when-to-go.html" else ""}>When to go</a>'
    links += mega('Trip ideas', trips, f'<a href="itineraries.html">All trips{arrow}</a>')
    links += mega('Safari styles', styles, f'<a href="safari-styles.html">All safari styles{arrow}</a>')
    links += mega('Inspiration', insp, f'<a href="inspiration.html">All inspiration{arrow}</a>')
    links += mega('Your first safari', first, f'<a href="safari-guide.html">Safari 101{arrow}</a>')
    return f'''<a class="skip" href="#main">Skip to content</a><div class="progress" aria-hidden="true"></div>
<div class="topbar"><div class="wrap"><span class="tb-left">Private safaris in {REGION_LINE}</span><span class="tb-right"><a href="inspiration.html">Inspiration</a><a href="about.html">About us</a><a href="contact.html">Contact</a><a href="tel:{PHONE_RAW}">{PHONE}</a><a href="{WA}" rel="noopener">WhatsApp</a></span></div></div>
<header class="site-head"><div class="wrap">
<a class="logo" href="index.html" aria-label="{BRAND} home"><b>African Nature Trek <i>Safaris</i></b><small>{REGION_LINE}</small></a>
<button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="Menu"><span></span></button>
<nav id="nav" class="nav" aria-label="Main">{links}<a class="btn clay" href="contact.html">Make an enquiry</a>
<div class="nav-extra"><span>Talk to a safari planner</span><a href="tel:{PHONE_RAW}">{PHONE}</a><a href="{WA}" rel="noopener">Chat on WhatsApp</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="about.html">About us</a><a href="contact.html">Contact page</a></div></nav>
</div></header>'''

HERO_SLIDES = [('Kenya Safari Holidays', 'hero-mara-crossing', 'Wildebeest crossing the Mara River during the Great Migration', 'kenya.html'),
               ('Tanzania Safari Holidays', 'serengeti-migration', 'Wildebeest herds grazing in the Serengeti', 'tanzania.html'),
               ('Rwanda Gorilla Safaris', 'volcanoes-gorilla', 'Mountain gorilla in Volcanoes National Park', 'rwanda.html'),
               ('Uganda Safari Holidays', 'murchison-falls', 'The Nile forcing through the gorge at Murchison Falls', 'uganda.html'),
               ('Botswana Safari Holidays', 'boat-safari-hippos', 'Hippos in the water, seen from a safari boat', 'botswana.html')]

def hero_slider():
    import json as _j
    t0, i0, a0, h0 = HERO_SLIDES[0]
    data = _j.dumps([[t, i, a, h] for t, i, a, h in HERO_SLIDES])
    thumbs = ''.join(f'<button type="button" class="th{" on" if n == 0 else ""}" data-i="{n}" aria-label="Show {e(t)}"{" aria-current=true" if n == 0 else ""}><img src="images/{i}.webp" alt="" loading="lazy" decoding="async"></button>' for n, (t, i, a, h) in enumerate(HERO_SLIDES))
    return f'''<section class="hero yz slider" data-slides='{e(data)}'>{img(i0, a0, eager=True, cls='slide-img')}<div class="wrap">
<h1 class="sr">Private, tailor-made safaris in East and Southern Africa</h1>
<p class="slide-title"><a href="{h0}" data-slide-link>{e(t0)}</a></p>
<div class="thumbs"><button type="button" class="arr" data-dir="-1" aria-label="Previous">←</button><div class="th-row">{thumbs}</div><button type="button" class="arr" data-dir="1" aria-label="Next">→</button></div>
</div></section>'''

home()
for k in COUNTRIES: destination(k)
itineraries()
experiences()
for t in TRIPS: trip(t)
when(); about(); contact(); credits(); not_found()
for k in PG: park_page(k)
park_index(); cost_page(); guide_page(); styles_page(); inspiration_page()

pri = {'index.html': '1.0', 'itineraries.html': '0.9', 'kenya.html': '0.9', 'park-guides.html': '0.8', 'when-to-go.html': '0.8'}
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
for url, f in SITEMAP:
    if f == 'credits.html': continue
    p = pri.get(f, '0.8' if f in [k + '.html' for k in COUNTRIES] or f in TRIP or f[:-5] in TRIP else '0.6')
    sm.append(f'  <url><loc>{url}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>')
sm.append('</urlset>')
open(OUT + 'sitemap.xml', 'w').write('\n'.join(sm) + '\n')
open(OUT + 'robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
open(OUT + 'favicon.svg', 'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#2b1f18"/><path d="M14 40h36" stroke="#b8502a" stroke-width="3"/><path d="M20 40c0-10 6-18 12-18s12 8 12 18" fill="none" stroke="#f5eee4" stroke-width="3"/><circle cx="32" cy="17" r="4" fill="#b8502a"/></svg>')
print(len(SITEMAP), 'pages')

# ---- keep the enquiry form's WhatsApp number and email in js/main.js in step with the constants above
_js = OUT + 'js/main.js'
_src = open(_js, encoding='utf-8').read()
_src = re.sub(r"const WA = '[^']*';", "const WA = '%s';" % PHONE_RAW.lstrip('+'), _src)
_src = re.sub(r"const EMAIL = '[^']*';", "const EMAIL = '%s';" % EMAIL, _src)
_src = re.sub(r"'Safari enquiry from [^']*'", "'Safari enquiry from %s'" % SITE.split('//')[1].strip('/').replace('www.', ''), _src)
open(_js, 'w', encoding='utf-8').write(_src)
