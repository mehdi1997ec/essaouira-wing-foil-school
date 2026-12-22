"""Regenerate the 5 activity subpages: python scripts/build_subpages.py (run from the project root)."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from site_kit import (booking, certs, faq, facts, gallery, hero, included, intro, levels, offers, package_calculator,
                      packs, page, prices, related, reviews)

ROOT = pathlib.Path(__file__).resolve().parent.parent

WING_LOGOS = [("assets/logos/iwo-white.png", "IWO"), ("assets/logos/isa-white.svg", "ISA"), (None, "VDWS"),
              ("assets/logos/duotone-white.svg", "Duotone"), ("assets/logos/eleveight-white.svg", "Eleveight")]

WING_CERTS = [
    ("assets/logos/iwo-white.png", "IWO", "IWO — International Wingfoil Organization",
     "Wing foil specific instructor certification: progression method, wing handling, self-rescue and on-water safety."),
    ("assets/logos/isa-white.svg", "ISA", "ISA — International Surfing Association",
     "Water-safety, rescue and coaching standards recognised worldwide for board sports instruction."),
    (None, "VDWS", "VDWS — German Water Sports Association",
     "Internationally recognised instructor licence with a structured, step-by-step teaching system."),
    ("assets/logos/duotone-white.svg", "Duotone", "2027 Duotone equipment",
     "Latest-season wings, foil boards and foils — lightweight, stable and easy to learn on."),
    ("assets/logos/eleveight-white.svg", "Eleveight", "2027 Eleveight equipment",
     "A second premium quiver so every rider gets the right wing size and board volume for the day."),
    ("icon:quad", "QUAD + RADIO", "Beach quad & radio helmets",
     "Beach quad support along the bay and waterproof walkie-talkie helmets for live coaching on the water."),
]

WING_GALLERY = [
    ("assets/gallery/wingfoil-18.webp", "Instructor coaching a beginner wing foil waterstart in Essaouira"),
    ("assets/gallery/wingfoil-07.jpg", "Two riders cruising side by side during a semi-private wing foil lesson"),
    ("assets/gallery/wingfoil-04.png", "Beginner wing foil lesson with instructor in shallow water"),
    ("assets/gallery/wingfoil-01.jpg", "Wing foil flight over Atlantic chop in Essaouira"),
    ("assets/gallery/wingfoil-11.jpg", "Two riders foiling with orange and teal wings in Essaouira"),
    ("assets/gallery/wingfoil-08.jpg", "Golden sunset wing foil session over Essaouira bay"),
    ("assets/gallery/wingfoil-15.jpg", "Synchronised wing foil flights during a semi-private session"),
    ("assets/gallery/wingfoil-12.jpg", "Smooth upwind wing foil glide in Essaouira"),
    ("assets/gallery/wingfoil-03.jpg", "Rider cruising on an orange wing foil in Essaouira"),
    ("assets/gallery/wingfoil-14.jpg", "Two wings cruising together on Essaouira Main Beach"),
    ("assets/gallery/wingfoil-17.jpg", "Steady wing foil flight in Essaouira trade winds"),
    ("assets/gallery/wingfoil-02.jpg", "Beachfront wing foil session in Essaouira bay"),
]

RENTAL_GALLERY = [
    ("assets/gallery/wingfoil-19.webp", "Full speed wing foil flight under sunny Essaouira skies"),
    ("assets/gallery/wingfoil-16.webp", "High wing foil freestyle jump over blue Atlantic water"),
    ("assets/gallery/wingfoil-06.jpg", "Carving turn on a 2027 wing foil setup in Essaouira"),
    ("assets/gallery/wingfoil-13.png", "Riding an Atlantic wave on a wing foil near Essaouira"),
    ("assets/gallery/wingfoil-10.jpg", "Freestyle wing foil progression in Essaouira"),
    ("assets/gallery/wingfoil-05.jpg", "Wave riding wing foil session on Atlantic swell"),
    ("assets/gallery/wingfoil-09.png", "Solo wing foil flight over turquoise Atlantic water"),
    ("assets/gallery/wingfoil-17.jpg", "Steady wing foil flight in Essaouira trade winds"),
]

WING_REVIEWS = [
    ("Zero prior foil experience and I was flying on my third session. The radio helmet feedback made a massive difference.",
     "Claire M.", "Lyon, France · Group Lessons", "assets/reviews/claire.jpg", "object-center", "Tripadvisor"),
    ("Super patient instructors and brand-new gear. The whole progression felt safe and really well structured.",
     "Sofia L.", "Madrid, Spain · Semi-Private Lessons", "assets/reviews/sarah.jpg", "object-center", "Civitatis"),
    ("Two private sessions to unlock my foiling jibes, then a downwinder with the team. Warmest welcome in Essaouira.",
     "Daniel R.", "London, UK · Private Coaching", "assets/reviews/daniel.jpg", "object-[50%_18%]", "BookSurfCamps"),
]

RENTAL_REVIEWS = [
    ("Swapping from a 5 m² in the morning to a 3.5 m² when the afternoon wind kicked in — right on Main Beach — unbeatable.",
     "Thomas K.", "Zurich, Switzerland · Weekly Rental", "assets/reviews/thomas.jpg", "object-center", "GetYourGuide"),
    ("Brand-new 2027 boards and wings, a clear briefing on the zones and quick help from the beach team. Rented 3 days in a row.",
     "Jonas B.", "Berlin, Germany · 3-Day Rental", "assets/reviews/jonas.jpg", "object-top", "Viator"),
    ("I travelled with just a boardbag of clothes and rented everything here. Perfectly matched sizes for my weight.",
     "Daniel R.", "London, UK · Full-Day Rental", "assets/reviews/daniel.jpg", "object-[50%_18%]", "Tripadvisor"),
]

STD_CONDITIONS = [
    ("Session duration", "2 hours per session, scheduled in the best wind and tide window of the day (09:00–19:00)."),
    ("Free reschedule", "If the wind or sea isn't safe for your level, we move your session free of charge or credit your hours."),
    ("Booking", "Reserve on WhatsApp; we confirm your exact time the day before based on the forecast."),
    ("Languages", "Coaching in English, French and Arabic."),
]


# =====================================================================  WING FOIL LESSONS

LESSON_FAQ = [
    ("How long is a wing foil lesson in Essaouira?", "Every lesson lasts 2 hours on the water and on the beach. You can book a single session or a multi-hour pack of 4, 6, 8, 10 or 12 hours and split it across your stay."),
    ("How much does a wing foil lesson cost?", "A 2-hour lesson costs €60 per person in a group, €90 per person in semi-private (2 riders) and €110 for a private 1-on-1 session. Multi-hour packs are cheaper per hour, down to €315 for 12 hours in a group."),
    ("What is the difference between group, semi-private and private lessons?", "Group lessons gather 3 to 4 riders with 1 instructor and 2 riders share one gear set. Semi-private lessons are for 2 riders, each with their own gear. Private lessons are 1-on-1 with a dedicated instructor for the fastest progression."),
    ("Why do two people share one set in group lessons?", "Sharing one set between 2 riders lets you rest and watch while your partner rides, which is how most people learn fastest at the beginning. It also keeps the group price low at €60 per person."),
    ("Do I need any experience to start?", "No. Complete beginners are welcome. We start with wing handling on the sand, then move to a large, stable board before introducing the foil. Kite, windsurf, surf or SUP experience helps but is not required."),
    ("How many lessons do I need to foil on my own?", "Most beginners need 6 to 12 hours to ride on the foil, and around 10 to 15 hours to ride upwind independently. Private and semi-private lessons with radio helmets shorten this considerably."),
    ("What is the minimum age for wing foil lessons?", "The minimum age is 12 years. Younger riders can try our surf lessons, which start at 6 years old."),
    ("Do I need to know how to swim?", "Yes, basic swimming ability is required. You always wear an impact vest and helmet, and the instructor stays close to you during the whole session."),
    ("What equipment is included?", "Everything: 2027 Duotone and Eleveight wing, foil board and foil, wetsuit, helmet, impact vest and leashes. You only bring swimwear, a towel, sunscreen and water."),
    ("What are walkie-talkie radio helmets?", "They are waterproof helmets with a built-in radio. Your instructor talks to you in real time while you ride, so you correct your stance and wing position instantly instead of waiting to come back to the beach."),
    ("Is there a rescue boat?", "We don't use a boat. The school works with a beach quad that follows riders along the bay, instructors stay close in the water, and riders keep contact through walkie-talkie radio helmets. Lessons take place in safe zones adapted to your level."),
    ("Who are the instructors?", "Our wing foil coaches hold three qualifications: IWO (International Wingfoil Organization), ISA (International Surfing Association) and VDWS. They teach in English, French and Arabic."),
    ("When is the best season to learn?", "Essaouira has wind all year round. The trade winds are most consistent from April to September; May, June and September are ideal for beginners, while July and August are stronger. Winter offers lighter, more variable days that are great for first sessions."),
    ("What wind speed is needed for a lesson?", "Wing foil lessons work from roughly 12 to 25 knots. We choose the wing size (2.5 to 6 m²) according to the wind and your weight, and we schedule your session in the best window of the day."),
    ("What happens if there is no wind?", "If the conditions are not safe or not good enough for your level, we reschedule your lesson free of charge or credit your remaining hours."),
    ("Where do the lessons take place?", "On Essaouira Main Beach, the large sandy bay in front of the city. It offers side-shore wind, plenty of space and a shallow area that is ideal for beginners."),
    ("Can I combine wing foil with surf or kitesurf?", "Yes. We also teach surf and kitesurf lessons, and many guests mix activities during their stay. Ask us on WhatsApp for a combined plan."),
    ("Can we book a lesson as a couple or with friends?", "Yes. Couples and friends usually choose semi-private lessons (2 riders, own gear each) or a group lesson (up to 4 riders). We match riders by level."),
    ("Do you offer video analysis?", "Yes, on request during private and semi-private lessons. Seeing yourself ride is one of the quickest ways to fix stance and wing position."),
    ("Is wing foiling hard to learn?", "Wing foiling is one of the most accessible wind sports: the wing is light, safe and easy to depower. Getting up on the foil takes some practice, but with good coaching most people enjoy their first flights within a few sessions."),
    ("What should I wear and bring?", "Bring swimwear, a towel, reef-safe sunscreen, sunglasses with a strap if you like, and a water bottle. We provide the wetsuit adapted to the water temperature."),
    ("How do I book a lesson?", "Use the booking form on this page or message us on WhatsApp at +212 601-182921 with your dates, number of people and level. We reply quickly with availability."),
    ("Can I split a lesson pack over several days?", "Yes. Multi-hour packs are designed to be split across your stay, at your own pace, around the best wind days."),
    ("Is insurance included?", "Yes, school third-party insurance is included in every lesson. We recommend having your own travel insurance covering water sports."),
    ("What level can I reach in one week?", "With 8 to 12 hours over a week, most beginners go from wing handling to their first stable flights. Riders with board-sport experience often reach upwind riding."),
]

LESSONS = dict(
    file="wing-foil-lessons.html", crumb="Wing Foil Lessons", activity="Wing Foil Lessons",
    title="Wingfoil Lessons Essaouira | From €60 (2h, Radio Helmet)",
    description="Wing foil lessons in Essaouira: 2h group (€60), semi-private (€90) & private (€110) with IWO/ISA/VDWS coaches, radio helmets & 2027 Duotone/Eleveight gear.",
    service_name="Wing Foil Lessons Essaouira", service_type="Wing foil lessons",
    offers=[("Group Wing Foil Lesson (2h, per person)", 60), ("Semi-Private Wing Foil Lesson (2h, per person)", 90),
            ("Private Wing Foil Lesson (2h)", 110), ("Group pack 12h", 315), ("Semi-private pack 12h", 445), ("Private pack 12h", 563)],
    hero_img="assets/gallery/wingfoil-18.webp", hero_alt="Instructor coaching a wing foil student in Essaouira", hero_pos="object-[center_40%]",
    hero_eyebrow="IWO · ISA · VDWS certified coaches", h1='Wing Foil Lessons in <span class="text-gold">Essaouira</span>',
    hero_lead="Three 2-hour formats — Group, Semi-Private and Private — on Main Beach with 2027 Duotone & Eleveight gear, walkie-talkie radio helmets and beach quad support.",
    hero_cta="Book a wing foil lesson",
    hero_chips=[("clock", "Session", "2 hours"), ("users", "Group from", "€60 / person"), ("radio", "Coaching", "Radio helmets"), ("wind", "Season", "All year")],
    hero_logos=WING_LOGOS,
    book_img="assets/gallery/wingfoil-07.jpg", book_title="Book your wing foil lesson",
)


def build_lessons():
    p = LESSONS
    p["faq"] = LESSON_FAQ
    body = hero(p)
    body += facts([
        ("clock", "2-hour sessions", "Group, semi-private or private, between 09:00 and 19:00."),
        ("award", "3 diplomas per coach", "IWO, ISA and VDWS certified wing foil instructors."),
        ("board", "2027 equipment", "Latest Duotone & Eleveight wings, boards and foils."),
        ("radio", "Walkie-talkie helmets", "Live coaching in your ear while you ride."),
        ("quad", "Beach quad", "Support and gear transport along the bay."),
        ("sun", "Wind all year", "Consistent trade winds on Essaouira Main Beach."),
    ])
    body += intro(dict(
        eyebrow="Learn wing foiling in Morocco", title="The fastest, safest way to learn wing foiling in Essaouira",
        paras=["Essaouira is one of the best places in the world to learn wing foiling: a huge sandy bay, side-shore trade winds and space for everyone. Our lessons follow a clear step-by-step method, from handling the wing on the sand to your first flights above the water.",
               "Every session is 2 hours, fully equipped and adapted to the wind of the day. Choose the format that suits you — a social group, a semi-private session for two, or 1-on-1 private coaching."],
        bullets=["Clear progression from beach to flight", "Wing sizes from 2.5 to 6 m² matched to your weight", "Free reschedule if the wind isn't right", "Coaching in English, French and Arabic"],
        img="assets/intro-wingfoil-lesson.webp", alt="Wing foil instructor coaching a student on Essaouira beach", pos="object-[center_35%]",
        stats=[("2 h", "per session"), ("12+", "minimum age"), ("3", "diplomas")]))
    body += offers(dict(eyebrow="Wing Foil Lessons Essaouira", title="Choose your wing foil lesson format",
                        lead="Three 2-hour formats with full 2027 equipment and safety cover included.", cards=[
        dict(img="assets/lesson-group.jpg", alt="Group wing foil lesson on Essaouira beach", tag="Group · Max 4", icon="users",
             chip="2 riders share 1 set · Price per person", title="Group Wing Foil Lesson", meta="2 hours · 3 to 4 riders · 1 certified instructor",
             desc="A fun, social way to discover wing foiling. Learn beach wing handling, wind theory and your first board rides together at a relaxed pace.",
             bullets=["Ideal for beginners & groups of friends", "Beach wing control, safety & first waterstarts", "2027 Duotone & Eleveight gear (1 set shared per 2 riders)", "Beach quad support along Essaouira bay"],
             price_label="2 h / person", price="€60", service="Group Wing Foil Lesson (2h)", cta="Book Group"),
        dict(img="assets/lesson-semiprivate.jpg", alt="Two riders during a semi-private wing foil lesson in Essaouira", pos="object-[center_30%]",
             tag="Semi-Private · 2 Riders", icon="pair", featured=True, popular="Most Popular", title="Semi-Private Lesson",
             meta="2 hours · 2 riders · 1 certified instructor",
             desc="The best balance of personal coaching and value — perfect for couples, friends or solo travellers matched by level. Zero gear sharing.",
             bullets=["Own 2027 wing, board & foil per rider", "Waterproof walkie-talkie radio coaching", "First flights, waterstarts & upwind progression", "Wetsuit, helmet, impact vest & beach quad"],
             price_label="2 h / person", price="€90", service="Semi-Private Wing Foil Lesson (2h)", cta="Book Semi-Private"),
        dict(img="assets/lesson-private.png", alt="Private 1-on-1 wing foil coaching in Essaouira", tag="Private · 1-on-1", icon="user",
             title="Private Wing Foil Lesson", meta="2 hours · 1-on-1 · flexible schedule",
             desc="A dedicated instructor and real-time radio helmet feedback — the fastest way to progress, from first flights to foiling jibes and wave riding.",
             bullets=["Fastest progression tailored to your goal", "1-on-1 walkie-talkie coaching", "Beginner flights, jibes, tacks or wave riding", "Full 2027 gear, wetsuit & beach quad"],
             price_label="2 h session", price="€110", service="Private Wing Foil Lesson (2h)", cta="Book Private"),
    ]))
    body += prices(dict(eyebrow="Wing foil lesson prices", title="Multi-hour packs — save on every hour",
                        lead="All prices in EUR per person, with all equipment, wetsuit, helmet, impact vest and insurance included.", tables=[
        dict(caption="Wing foil lesson packs (EUR / person, all gear included)",
             headers=["Hours", "Group (3–4 riders)", "Semi-Private (2 riders)", "Private (1-on-1)"],
             rows=[["2 hours", "€60", "€90", "€110"], ["4 hours", "€115", "€165", "€206"], ["6 hours", "€165", "€242", "€301"],
                   ["8 hours", "€215", "€310", "€394"], ["10 hours", "€265", "€380", "€489"], ["12 hours", "€315", "€445", "€563"]],
             highlight=(3, 2), note="Group lessons: 2 riders share 1 gear set and the price is per person. Packs can be split across your stay."),
    ], after='<div class="reveal mt-8 grid gap-4 sm:grid-cols-3">'
             '<div class="rounded-2xl bg-ocean-light/60 p-6"><p class="font-display text-3xl font-semibold text-ocean">−12%</p><p class="mt-1 text-sm text-ink/70">Group price per hour with a 12-hour pack</p></div>'
             '<div class="rounded-2xl bg-ocean-light/60 p-6"><p class="font-display text-3xl font-semibold text-ocean">8 h</p><p class="mt-1 text-sm text-ink/70">Our most booked semi-private pack</p></div>'
             '<div class="rounded-2xl bg-ocean-light/60 p-6"><p class="font-display text-3xl font-semibold text-ocean">€0</p><p class="mt-1 text-sm text-ink/70">Extra for gear, wetsuit, helmet or insurance</p></div></div>'))
    body += included(dict(inc_title="Everything provided — just bring swimwear", included=[
        ("board", "2027 Duotone & Eleveight gear", "wing (2.5–6 m²), board, foil and leashes matched to your weight and the wind."),
        ("shield", "Full safety kit", "wetsuit, impact vest and helmet for every session."),
        ("radio", "Walkie-talkie radio helmets", "live waterproof communication with your instructor."),
        ("quad", "Beach quad", "support and gear transport along Essaouira Main Beach."),
        ("award", "Certified instructor & insurance", "IWO, ISA and VDWS qualified coaches and school insurance."),
    ], con_title="Clear, flexible booking conditions", conditions=STD_CONDITIONS + [
        ("Requirements", "Basic swimming ability and minimum age 12. No previous experience needed."),
        ("Group lessons", "2 riders share 1 gear set; the price is per person."),
    ]))
    body += levels(dict(eyebrow="Your progression", title="From the beach to your first flights",
                        lead="A step-by-step wing foil method used by IWO and VDWS schools. Every rider progresses at their own pace.", cols="lg:grid-cols-5", steps=[
        ("Discovery", "2 h", "Wind window, safety and handling the wing on the sand.", ["Wing control", "Safety rules", "Wind theory"]),
        ("Board & water", "2–4 h", "Wing handling on a big, stable board — kneeling then standing.", ["Kneel to stand", "Steering", "Self-rescue"]),
        ("First flights", "4–8 h", "Introducing the foil: pumping, take-off and short flights.", ["Pumping", "Take-off", "Balance"]),
        ("Upwind & control", "8–12 h", "Longer flights, riding upwind and returning to your start point.", ["Upwind", "Stable flight", "Independence"]),
        ("Advanced", "12 h +", "Foiling jibes, tacks, wave riding and downwinders.", ["Jibes", "Tacks", "Waves"]),
    ], note="Typical hours for an adult beginner. Board-sport experience usually speeds things up."))
    body += certs(dict(eyebrow="Diplomas & equipment", title="Certified coaches, premium 2027 gear",
                       lead="Each wing foil instructor holds three qualifications — IWO, ISA and VDWS.", items=WING_CERTS))
    body += gallery(dict(eyebrow="Wing foil gallery", title="Lessons on Essaouira Main Beach", photos=WING_GALLERY))
    body += reviews(dict(eyebrow="Rider experiences", title="What our students say",
                         lead="From first-timers to foiling jibes, riders rate their Essaouira wing foil lessons 5.0/5.", items=WING_REVIEWS))
    body += faq(dict(title="Wing foil lessons: your questions answered"), LESSON_FAQ)
    body += booking(p)
    body += related(p["file"])
    return page(p, body)


# =====================================================================  WING FOIL RENTAL

RENTAL_FAQ = [
    ("How much does wing foil rental cost in Essaouira?", "A full pack costs €25 per hour, €60 for a half-day (up to 4 hours), €90 for a full day and €525 for one week."),
    ("What is included in the full rental pack?", "A 2027 Duotone or Eleveight wing, foil board, foil and wetsuit. Helmet and impact vest are available on request at no extra cost."),
    ("Which level do I need to rent?", "You must be independent: able to waterstart, ride on the foil, go upwind, come back to your launch point and handle falls safely. If not, choose a lesson or supervised session first."),
    ("Can I change wing size during my rental?", "Yes. With full-day and multi-day rentals you can swap wing sizes (2.5 to 6 m²) as the wind changes during opening hours."),
    ("What wing sizes and boards are available?", "Wings from 2.5 to 6 m², foil boards from about 40 to 140 litres, and foils adapted to beginners, intermediates and advanced riders."),
    ("Do I need to book rental gear in advance?", "We recommend booking on WhatsApp, especially from April to September, so we can reserve the right sizes for your weight and level."),
    ("Is there a briefing before renting?", "Yes. Every rental starts with a short briefing on the riding zones, wind direction, right-of-way rules and the day's conditions."),
    ("What are the rental opening hours?", "Every day from 09:00 to 19:00. Full-day rental covers the whole opening period."),
    ("Can I store my own gear at the school?", "Weekly renters get free gear storage at the beach. For storing your own equipment, ask us on WhatsApp."),
    ("Is there a deposit?", "We may ask for an ID or a deposit when you collect the equipment. Details are confirmed when you book."),
    ("What happens if I break something?", "Normal wear is covered. Damage caused by misuse or riding outside the briefed zones may be charged. Tell us immediately if anything happens."),
    ("Is rental insurance included?", "School third-party insurance applies. We recommend your own travel insurance that covers water sports."),
    ("Can I rent if I have my own board?", "Yes, you can rent only the wing, board or foil. Ask us on WhatsApp for single-item prices."),
    ("What if there is no wind on my rental day?", "If there is no rideable wind we move your rental to another day or credit it, so you never pay for a day without wind."),
    ("Is Essaouira good for wing foil rental?", "Yes. Essaouira has wind all year, a large sandy bay with side-shore wind and plenty of space, which makes it a great place to ride independently."),
    ("Is there support on the beach during rentals?", "Yes. Our team watches the water from the beach and the beach quad supports riders along the bay during opening hours."),
    ("Can I combine rental with a lesson?", "Yes. Many riders take a private session first to check their level, then rent for the rest of their stay."),
    ("Which wetsuit do I need?", "We provide 4/3 or 3/2 wetsuits depending on the season and water temperature."),
    ("Do you rent kitesurf gear too?", "Yes, independent kitesurfers can rent a full kite pack for €40 for 2 hours. See our kitesurf page."),
    ("How do I reserve rental gear?", "Use the booking form below or message us on WhatsApp at +212 601-182921 with your dates, weight and level."),
]

RENTAL = dict(
    file="wing-foil-rental.html", crumb="Wing Foil Rental", activity="Wing Foil Rental",
    title="Wing Foil Rental Essaouira | 2027 Duotone & Eleveight",
    description="Rent 2027 Duotone & Eleveight wing foil gear on Essaouira Main Beach: from €25/h, €60 half-day, €90 full day & €525/week. Wing, board, foil & wetsuit included.",
    service_name="Wing Foil Rental Essaouira", service_type="Wing foil equipment rental",
    offers=[("Hourly Wing Foil Rental", 25), ("Half-Day Wing Foil Rental", 60), ("Full-Day Wing Foil Rental", 90),
            ("Weekly Wing Foil Rental", 525)],
    hero_img="assets/gallery/wingfoil-19.webp", hero_alt="Rider flying a wing foil at full speed in Essaouira",
    hero_eyebrow="2027 Duotone & Eleveight quiver", h1='Wing Foil Rental in <span class="text-gold">Essaouira</span>',
    hero_lead="Premium 2027 wings, foil boards and foils, ready on Main Beach. Swap sizes as the wind builds and ride the trade winds all year round.",
    hero_cta="Reserve your gear",
    hero_chips=[("clock", "From", "€25 / hour"), ("swap", "Wing sizes", "2.5 – 6 m²"), ("board", "Boards", "40 – 140 L"), ("calendar", "Open", "09:00 – 19:00")],
    hero_logos=[("assets/logos/duotone-white.svg", "Duotone"), ("assets/logos/eleveight-white.svg", "Eleveight"), ("assets/logos/iwo-white.png", "IWO")],
    book_img="assets/gallery/wingfoil-16.webp", book_title="Reserve your wing foil rental",
)


def build_rental():
    p = RENTAL
    p["faq"] = RENTAL_FAQ
    body = hero(p)
    body += facts([
        ("board", "Full pack", "Wing, foil board, foil and wetsuit included."),
        ("swap", "Swap sizes", "Change wing size as the wind picks up."),
        ("shield", "Helmet & vest", "Available on request, free of charge."),
        ("quad", "Beach quad support", "Our team and quad watch the bay during opening hours."),
        ("storage", "Free storage", "Weekly renters keep their gear at the beach."),
        ("wind", "Wind all year", "Side-shore trade winds in a huge sandy bay."),
    ])
    body += intro(dict(
        eyebrow="Travel light, ride more", title="Arrive with a swimsuit — we have the rest",
        paras=["Flying with a foil is bulky, expensive and risky for your equipment. Renting on Essaouira Main Beach means you arrive with just your swimsuit and ride brand-new 2027 gear matched to your weight and the wind of the day.",
               "Every rental starts with a briefing on the zones, wind and right-of-way rules, so you can focus on riding."],
        bullets=["2027 Duotone & Eleveight wings, boards and foils", "Sizes matched to your weight and level", "Free reschedule if there is no wind", "Support from the beach team and beach quad"],
        img="assets/gallery/wingfoil-06.jpg", alt="Rider carving on 2027 wing foil rental gear in Essaouira",
        stats=[("€25", "per hour"), ("€90", "full day"), ("€525", "1 week")]))
    body += offers(dict(eyebrow="Wing foil rental options", title="Pick your rental duration",
                        lead="Full pack: wing + foil board + foil + wetsuit. Helmet and impact vest on request.", cols="lg:grid-cols-4", cards=[
        dict(img="assets/gallery/wingfoil-12.jpg", alt="Wing foil rental session in Essaouira", tag="Hourly", icon="clock",
             title="Hourly Rental", meta="Short session · full pack", desc="Perfect for a quick session in the best wind window of the day.",
             bullets=["Wing + board + foil", "Wetsuit included", "Spot briefing"], price_label="per hour", price="€25", service="Wing Foil Rental — Hourly", cta="Reserve"),
        dict(img="assets/rental-halfday.jpg", alt="Wing foil gear for half-day rental in Essaouira", pos="object-[center_35%]", tag="Half-Day", icon="sun",
             title="Half-Day Rental", meta="Up to 4 hours", desc="Morning or afternoon session with time to try different sizes.",
             bullets=["Wing + board + foil", "Wetsuit & harness lines", "Spot briefing"], price_label="up to 4 h", price="€60", service="Wing Foil Rental — Half-Day", cta="Reserve"),
        dict(img="assets/rental-fullday.jpg", alt="Sunset wing foil session on full-day rental gear", pos="object-[center_25%]", tag="Full Day", icon="sun",
             featured=True, popular="Best value", title="Full-Day Rental", meta="09:00 – 19:00",
             desc="Ride all day and swap wing sizes whenever the wind changes.",
             bullets=["Unlimited wing size swaps", "Wetsuit, helmet & vest", "Beach quad support"], price_label="full day", price="€90", service="Wing Foil Rental — Full Day", cta="Reserve"),
        dict(img="assets/rental-weekly.webp", alt="Freestyle wing foil jump on weekly rental gear", pos="object-[center_15%] md:object-top", tag="Weekly", icon="calendar",
             title="Weekly Rental", meta="7 consecutive days", desc="Your own quiver for the whole week, with daily wind advice.",
             bullets=["Full quiver access", "Free gear storage at the beach", "Daily wind & spot advice"], price_label="7 days", price="€525", service="Wing Foil Rental — Weekly", cta="Reserve"),
    ]))
    body += prices(dict(eyebrow="Rental prices", title="Wing foil rental price list", two_cols=True,
                        lead="Simple, transparent prices in EUR. Full pack = wing + foil board + foil + wetsuit.", tables=[
        dict(caption="Wing foil rental prices", headers=["Duration", "Full pack", "Price / day"], minw="min-w-[420px]",
             rows=[["1 hour", "€25", "—"], ["Half-day (up to 4 h)", "€60", "—"], ["Full day", "€90", "€90"], ["1 week (7 days)", "€525", "€75"]],
             highlight=(2, 1), note="Helmet and impact vest on request, free of charge."),
        dict(caption="Our 2027 rental quiver", headers=["Equipment", "Range"], minw="min-w-[420px]",
             rows=[["Wings", "2.5 – 6 m² (Duotone & Eleveight)"], ["Foil boards", "40 – 140 L"], ["Foils", "Beginner to high-aspect"],
                   ["Wetsuits", "4/3 & 3/2, all sizes"], ["Safety", "Helmets & impact vests"]],
             note="Sizes are matched to your weight, level and the wind of the day."),
    ], after=(
        '<div class="reveal mt-10 grid gap-6 sm:grid-cols-3">'
        '<article class="flex flex-col items-center rounded-2xl bg-white p-6 text-center shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:ring-gold/40">'
        '<div class="flex h-56 w-full items-center justify-center rounded-xl bg-white p-3"><img src="assets/gallery/rental-wing.jpg" alt="2027 Duotone orange inflatable wing for rental in Essaouira" class="h-full w-auto object-contain" loading="lazy" /></div>'
        '<span class="mt-4 rounded-full bg-gold/10 px-3 py-1 text-xs font-extrabold uppercase tracking-[0.14em] text-gold">2.5 – 6 m²</span>'
        '<h3 class="mt-2 font-display text-2xl font-bold text-ink">2027 Wings</h3>'
        '<p class="mt-1 text-sm text-ink/65">Latest Duotone &amp; Eleveight wings — swap sizes anytime as the Essaouira Alizés pick up.</p>'
        '</article>'
        '<article class="flex flex-col items-center rounded-2xl bg-white p-6 text-center shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:ring-gold/40">'
        '<div class="flex h-56 w-full items-center justify-center overflow-hidden rounded-xl bg-white"><img src="assets/gallery/rental-foilboard.jpg" alt="Orange wing foil board and carbon hydrofoil on the beach" class="h-full w-full object-cover" loading="lazy" /></div>'
        '<span class="mt-4 rounded-full bg-gold/10 px-3 py-1 text-xs font-extrabold uppercase tracking-[0.14em] text-gold">40 – 140 L</span>'
        '<h3 class="mt-2 font-display text-2xl font-bold text-ink">Foil Boards &amp; Foils</h3>'
        '<p class="mt-1 text-sm text-ink/65">High-volume beginner boards to compact carbon shapes, paired with beginner to high-aspect foils.</p>'
        '</article>'
        '<article class="flex flex-col items-center rounded-2xl bg-white p-6 text-center shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:ring-gold/40">'
        '<div class="flex h-56 w-full items-center justify-center rounded-xl bg-white p-3"><img src="assets/surf/rental-wetsuit.jpg" alt="Soöruz orange and black wetsuit included with wing foil rental" class="h-full w-auto object-contain" loading="lazy" /></div>'
        '<span class="mt-4 rounded-full bg-ocean-light px-3 py-1 text-xs font-extrabold uppercase tracking-[0.14em] text-ocean">Included · €0 extra</span>'
        '<h3 class="mt-2 font-display text-2xl font-bold text-ink">Wetsuit, Helmet &amp; Vest</h3>'
        '<p class="mt-1 text-sm text-ink/65">4/3 or 3/2 wetsuit, helmet, impact vest, leashes, beach storage &amp; shower all included.</p>'
        '</article>'
        '</div>'
    )))
    body += included(dict(inc_title="What every rental includes", included=[
        ("board", "2027 full pack", "wing, foil board, foil and leashes from Duotone and Eleveight."),
        ("thermo", "Wetsuit", "4/3 or 3/2 depending on the season."),
        ("shield", "Helmet & impact vest", "available on request, free of charge."),
        ("pin", "Spot briefing", "zones, wind direction and right-of-way rules before you ride."),
        ("quad", "Beach support", "our beach team and quad during opening hours."),
    ], con_title="Who can rent independently?", conditions=[
        ("Level", "You must waterstart, foil, ride upwind and return to your launch point on your own."),
        ("Not independent yet?", "Take a private lesson or a supervised session first — we'll get you there faster and safely."),
        ("Shared bay", "Kitesurfers, surfers and swimmers share the bay: respect the briefed zones and priorities."),
        ("Opening hours", "Rental gear is collected and returned between 09:00 and 19:00."),
        ("No wind", "If there is no rideable wind, your rental is moved or credited."),
    ]))
    body += levels(dict(eyebrow="How it works", title="Rent in 4 easy steps", cols="lg:grid-cols-4", steps=[
        ("Message us", "1 min", "Send your dates, weight and level on WhatsApp or with the form below.", ["Dates", "Weight", "Level"]),
        ("We match your pack", "Same day", "We reserve the right wing size, board volume and foil for you.", ["Wing size", "Board", "Foil"]),
        ("Briefing", "10 min", "Zones, wind and right-of-way rules for the day on Main Beach.", ["Zones", "Wind", "Safety"]),
        ("Ride & swap", "All day", "Ride and swap sizes as the wind changes during opening hours.", ["Swap sizes", "Support", "Fun"]),
    ]))
    body += certs(dict(eyebrow="Premium equipment", title="2027 gear, checked every day", cols="lg:grid-cols-3", items=[
        WING_CERTS[3], WING_CERTS[4],
        ("icon:quad", "QUAD", "Beach quad & team", "Our beach team watches the water and the quad supports riders along the bay during opening hours."),
    ]))
    body += gallery(dict(eyebrow="Rental riders", title="Ride Essaouira on our gear", photos=RENTAL_GALLERY))
    body += reviews(dict(eyebrow="Rider experiences", title="Renters love the gear",
                         lead="Fresh 2027 equipment, perfectly matched sizes and a friendly beach team.", items=RENTAL_REVIEWS))
    body += faq(dict(title="Wing foil rental: your questions answered"), RENTAL_FAQ)
    body += booking(p)
    body += related(p["file"])
    return page(p, body)


# =====================================================================  WING FOIL PACKAGES

PACKAGE_FAQ = [
    ("What is included in a wing foil package?", "Packages combine accommodation with breakfast and wing foil lessons or rental, with all equipment, wetsuit, helmet and impact vest included."),
    ("Where do we stay?", "Packages include a stay in a traditional riad in the Essaouira medina, a few minutes from Main Beach. Other accommodation can be arranged on request."),
    ("Are the package prices per person?", "Semi-Private and Private package prices are per person, based on a shared room. Group package prices are the total for 2 people sharing one gear set. Ask us for single-room supplements."),
    ("Can I customise my package?", "Yes. You can change the number of nights, the number of hours or switch lessons to rental. Message us on WhatsApp with your dates and level."),
    ("Are packages suitable for complete beginners?", "Yes. All our wing foil & riad packages (from 2 nights + 4h to 6 nights + 12h) are adapted to complete beginners as well as intermediate riders, with a clear step-by-step progression."),
    ("Can a non-riding partner join?", "Yes. Non-riding partners can share the accommodation, and they can also join a surf lesson or simply enjoy Essaouira."),
    ("What happens if there is no wind during my package?", "We plan your sessions around the forecast. If a session cannot take place, we reschedule it during your stay or credit your hours."),
    ("Do you organise airport transfers?", "Transfers from Essaouira-Mogador or Marrakech airport can be arranged on request. Ask us when you book."),
    ("When is the best time to book a wing foil package?", "Essaouira has wind all year. April to September is the most consistent period; May, June and September are ideal for beginners."),
    ("How do I book a package?", "Use the booking form below or send us a WhatsApp message at +212 601-182921 with your dates, number of people and level."),
    ("Can I combine wing foil with surf or kitesurf?", "Yes, mixed packages are possible. Many guests add a surf lesson on lighter wind days."),
    ("Is there a deposit to confirm?", "A deposit may be requested to confirm your accommodation. Details are given when you book."),
    ("What should I bring for a package week?", "Swimwear, a towel, sunscreen, a light jacket for the evenings and a water bottle. All riding equipment is provided."),
    ("Is there a rescue boat?", "We don't use a boat. Safety is ensured by our beach quad, instructors in the water with you and walkie-talkie radio helmets."),
    ("Can groups or families book packages?", "Yes. Groups of friends, couples and families are welcome. Contact us for group prices."),
]

PACKAGES = dict(
    file="wing-foil-packages.html", crumb="Wing Foil Packages", activity="Wing Foil Packages",
    title="Wingfoil Camp & Packages Essaouira | 2–6 Nights + Riad",
    description="Wing foil & riad packages in Essaouira (2–6 nights, 4–12h): Group for 2 from €320, Semi-Private from €220/p, Private from €260/p. 2027 gear included.",
    service_name="Wing Foil Packages Essaouira", service_type="Wing foil holiday packages",
    offers=[("Group Package for 2 — 2 nights + 4h", 320), ("Group Package for 2 — 5 nights + 10h", 800),
            ("Semi-Private Package — 2 nights + 4h", 220), ("Semi-Private Package — 5 nights + 10h", 550),
            ("Private 1-on-1 Package — 2 nights + 4h", 260), ("Private 1-on-1 Package — 5 nights + 10h", 650)],
    hero_img="assets/gallery/riad-terrace-pool-hero.jpg", hero_alt="Moroccan riad rooftop terrace with turquoise pool, sun loungers and palm tree in Essaouira",
    hero_eyebrow="Wing foil & riad packages", h1='Wing Foil Packages in <span class="text-gold">Essaouira</span>',
    hero_lead="Stay in a riad in the medina, ride with IWO, ISA & VDWS coaches on Main Beach and choose your format — Group for 2, Semi-Private or Private 1-on-1.",
    hero_cta="Book a package",
    hero_chips=[("home", "Stay", "2 – 6 nights"), ("breakfast", "Included", "Breakfast"), ("board", "Gear", "2027 quiver"), ("calendar", "From", "€220 / person")],
    hero_logos=WING_LOGOS,
    book_img="assets/gallery/wingfoil-08.jpg", book_title="Book your wing foil package",
)


def build_packages():
    p = PACKAGES
    p["faq"] = PACKAGE_FAQ
    body = hero(p)
    body += facts([
        ("home", "Riad accommodation", "Traditional riad in the Essaouira medina, close to the beach."),
        ("breakfast", "Breakfast included", "Moroccan breakfast every morning."),
        ("award", "Certified coaching", "IWO, ISA and VDWS qualified instructors."),
        ("board", "2027 equipment", "Duotone & Eleveight gear, wetsuit, helmet and vest."),
        ("radio", "Radio helmets", "Live walkie-talkie coaching on the water."),
        ("route", "Planned around the wind", "We schedule your sessions in the best windows."),
    ])
    body += intro(dict(
        eyebrow="All-inclusive wing foil holidays", title="Your wing foil trip to Morocco, fully organised",
        paras=["Our Wing Foil & Riad packages combine a comfortable stay in Essaouira with 2 to 6 sessions (4h to 12h) of wing foil lessons on Main Beach. You focus on riding; we take care of the accommodation, breakfast, 2027 equipment and wind planning.",
               "Pick the coaching format that fits you best: Group packages for couples & friends (total price for 2 people), Semi-Private packages (2 riders, own gear each), or Private 1-on-1 packages."],
        bullets=["Riad accommodation with breakfast every morning", "2 to 6 sessions (4h to 12h) with all 2027 gear included", "3 formats: Group (for 2), Semi-Private & Private 1-on-1", "Sessions planned around the daily wind forecast"],
        img="assets/gallery/wingfoil-packages-aerial.jpg", alt="Aerial view of a wing foil rider with an orange wing on turquoise Atlantic water in Essaouira",
        stats=[("2–6", "nights"), ("4–12 h", "wing foil"), ("3", "formats")]))
    body += packs(dict(
        eyebrow="Group packages · Couples & friends", title="Group Wing Foil Packages (2 People)", cols="lg:grid-cols-5",
        quick_nav=[
            ("prices", "01 · Couples & Friends", "Group (2 People)", "From €320"),
            ("semi-private-packages", "02 · Most Balanced", "Semi-Private", "From €220/p"),
            ("private-packages", "03 · Fastest Progress", "Private 1-on-1", "From €260/p"),
        ],
        banner=dict(num="01", step="Couples & Friends · Group",
                    title_html='<span class="text-gold">Group</span> Wing Foil Packages',
                    chips=[("users", "Format", "2 People"), ("board", "Gear", "1 Shared Set"), ("star", "From", "€320 total")]),
        lead="Ideal for couples or friends coming together — total price for 2 guests, sharing 1 set of 2027 wing foil equipment during each session.",
        items=[
            dict(title="2 nights", meta="2 sessions · 4h wing foil", icon="users", price="€320", price_label="total for 2 people", service="Group Wing Foil Package (2 people) — 2 nights + 4h (€320)",
                 features=["2 nights riad (2 guests)", "Breakfast included", "2 × 2h group sessions", "1 shared 2027 gear set"]),
            dict(title="3 nights", meta="3 sessions · 6h wing foil", icon="users", price="€480", price_label="total for 2 people", service="Group Wing Foil Package (2 people) — 3 nights + 6h (€480)",
                 features=["3 nights riad (2 guests)", "Breakfast included", "3 × 2h group sessions", "1 shared 2027 gear set"]),
            dict(title="4 nights", meta="4 sessions · 8h wing foil", icon="users", price="€640", price_label="total for 2 people", service="Group Wing Foil Package (2 people) — 4 nights + 8h (€640)",
                 features=["4 nights riad (2 guests)", "Breakfast included", "4 × 2h group sessions", "1 shared 2027 gear set"]),
            dict(title="5 nights", meta="5 sessions · 10h wing foil", icon="star", popular=True, price="€800", price_label="total for 2 people", service="Group Wing Foil Package (2 people) — 5 nights + 10h (€800)",
                 features=["5 nights riad (2 guests)", "Breakfast included", "5 × 2h group sessions", "1 shared 2027 gear set"]),
            dict(title="6 nights", meta="6 sessions · 12h wing foil", icon="users", price="€960", price_label="total for 2 people", service="Group Wing Foil Package (2 people) — 6 nights + 12h (€960)",
                 features=["6 nights riad (2 guests)", "Breakfast included", "6 × 2h group sessions", "1 shared 2027 gear set"]),
        ],
        note="Prices shown are the total for 2 people together (couples or friends). You share 1 wing foil set per session. Wetsuits, helmets, vests & radio coaching included."),
        sid="prices")
    body += packs(dict(
        eyebrow="Semi-private packages · 2 riders, own gear", title="Semi-Private Wing Foil Packages", cols="lg:grid-cols-5", bg="bg-white",
        banner=dict(num="02", step="Most Balanced · Semi-Private",
                    title_html='<span class="text-gold">Semi-Private</span> Wing Foil Packages',
                    chips=[("pair", "Format", "2 Riders · 1 Coach"), ("board", "Gear", "Own Gear Each"), ("star", "From", "€220 / person")]),
        lead="Ride with 1 other rider and 1 certified instructor — each rider has their own complete 2027 wing foil equipment (no sharing).",
        items=[
            dict(title="2 nights", meta="2 sessions · 4h wing foil", icon="pair", price="€220", price_label="per person", service="Semi-Private Wing Foil Package — 2 nights + 4h (€220/p)",
                 features=["2 nights riad + breakfast", "2 × 2h semi-private sessions", "2 riders · 1 instructor", "Own 2027 gear per rider"]),
            dict(title="3 nights", meta="3 sessions · 6h wing foil", icon="pair", price="€330", price_label="per person", service="Semi-Private Wing Foil Package — 3 nights + 6h (€330/p)",
                 features=["3 nights riad + breakfast", "3 × 2h semi-private sessions", "2 riders · 1 instructor", "Own 2027 gear per rider"]),
            dict(title="4 nights", meta="4 sessions · 8h wing foil", icon="pair", price="€440", price_label="per person", service="Semi-Private Wing Foil Package — 4 nights + 8h (€440/p)",
                 features=["4 nights riad + breakfast", "4 × 2h semi-private sessions", "2 riders · 1 instructor", "Own 2027 gear per rider"]),
            dict(title="5 nights", meta="5 sessions · 10h wing foil", icon="star", popular=True, price="€550", price_label="per person", service="Semi-Private Wing Foil Package — 5 nights + 10h (€550/p)",
                 features=["5 nights riad + breakfast", "5 × 2h semi-private sessions", "2 riders · 1 instructor", "Own 2027 gear per rider"]),
            dict(title="6 nights", meta="6 sessions · 12h wing foil", icon="pair", price="€660", price_label="per person", service="Semi-Private Wing Foil Package — 6 nights + 12h (€660/p)",
                 features=["6 nights riad + breakfast", "6 × 2h semi-private sessions", "2 riders · 1 instructor", "Own 2027 gear per rider"]),
        ],
        note="Semi-private: 2 riders with 1 instructor, each with their own complete 2027 equipment, wetsuit, helmet, impact vest and walkie-talkie radio."),
        sid="semi-private-packages")
    body += packs(dict(
        eyebrow="Private 1-on-1 packages · Face-to-face coaching", title="Private Wing Foil Packages", cols="lg:grid-cols-5",
        banner=dict(num="03", step="Fastest Progress · Private 1-on-1",
                    title_html='<span class="text-gold">Private 1-on-1</span> Wing Foil Packages',
                    chips=[("user", "Format", "Face-to-Face"), ("radio", "Coaching", "Dedicated Coach"), ("star", "From", "€260 / person")]),
        lead="Face-to-face coaching with your own dedicated instructor and full 2027 equipment for the fastest progression.",
        items=[
            dict(title="2 nights", meta="2 sessions · 4h wing foil", icon="user", price="€260", price_label="per person", service="Private Wing Foil Package — 2 nights + 4h (€260/p)",
                 features=["2 nights riad + breakfast", "2 × 2h private 1-on-1 sessions", "Dedicated personal coach", "Full 2027 gear & radio helmet"]),
            dict(title="3 nights", meta="3 sessions · 6h wing foil", icon="user", price="€390", price_label="per person", service="Private Wing Foil Package — 3 nights + 6h (€390/p)",
                 features=["3 nights riad + breakfast", "3 × 2h private 1-on-1 sessions", "Dedicated personal coach", "Full 2027 gear & radio helmet"]),
            dict(title="4 nights", meta="4 sessions · 8h wing foil", icon="user", price="€520", price_label="per person", service="Private Wing Foil Package — 4 nights + 8h (€520/p)",
                 features=["4 nights riad + breakfast", "4 × 2h private 1-on-1 sessions", "Dedicated personal coach", "Full 2027 gear & radio helmet"]),
            dict(title="5 nights", meta="5 sessions · 10h wing foil", icon="star", popular=True, price="€650", price_label="per person", service="Private Wing Foil Package — 5 nights + 10h (€650/p)",
                 features=["5 nights riad + breakfast", "5 × 2h private 1-on-1 sessions", "Dedicated personal coach", "Full 2027 gear & radio helmet"]),
            dict(title="6 nights", meta="6 sessions · 12h wing foil", icon="user", price="€780", price_label="per person", service="Private Wing Foil Package — 6 nights + 12h (€780/p)",
                 features=["6 nights riad + breakfast", "6 × 2h private 1-on-1 sessions", "Dedicated personal coach", "Full 2027 gear & radio helmet"]),
        ],
        note="Private 1-on-1: face-to-face coaching tailored to your exact level and goals. Riad accommodation, breakfast, 2027 gear and beach quad support included."),
        sid="private-packages")
    body += levels(dict(eyebrow="Sample Progression Camp", title="What a package week looks like", cols="lg:grid-cols-5", steps=[
        ("Arrival", "Day 1", "Check in to your riad, meet the team on Main Beach and get your gear sized.", ["Welcome", "Gear fitting", "Wind briefing"]),
        ("Discovery", "Day 2", "Wing handling on the beach, safety and first rides on a big board.", ["Wing control", "Safety"]),
        ("On the board", "Day 3", "Standing up with the wing and steering on the board.", ["Balance", "Steering"]),
        ("First flights", "Day 4–5", "Introducing the foil with radio helmet coaching.", ["Pumping", "Take-off"]),
        ("Ride & enjoy", "Day 6", "Longer flights, upwind work and a final session to celebrate.", ["Upwind", "Video"]),
    ], note="Sessions are moved to the best wind days of your stay."))
    body += included(dict(inc_title="What every package includes", included=[
        ("home", "Accommodation", "riad in the Essaouira medina (shared room), a few minutes from Main Beach."),
        ("breakfast", "Breakfast", "every morning of your stay."),
        ("board", "Equipment", "2027 Duotone & Eleveight wing, board, foil, wetsuit, helmet and impact vest."),
        ("award", "Coaching", "IWO, ISA and VDWS certified instructors with walkie-talkie radio helmets."),
        ("quad", "Beach quad", "support and gear transport along the bay."),
    ], con_title="Package conditions", conditions=[
        ("Prices", "Semi-Private and Private: per person, based on a shared room. Group: total for 2 people. Single supplement on request."),
        ("Wind guarantee", "Sessions are rescheduled during your stay or credited if conditions aren't safe."),
        ("Not included", "Flights, airport transfers (available on request), lunches and dinners."),
        ("Requirements", "Basic swimming ability and minimum age 12 for wing foil."),
        ("Booking", "Send your dates on WhatsApp; a deposit may be requested to confirm the accommodation."),
    ]))
    body += certs(dict(eyebrow="Diplomas & equipment", title="Certified coaches, premium 2027 gear",
                       lead="Each wing foil instructor holds three qualifications — IWO, ISA and VDWS.", items=WING_CERTS))
    body += gallery(dict(eyebrow="Package moments", title="A week of wing foiling in Essaouira", photos=WING_GALLERY[:4] + RENTAL_GALLERY[:4],
                         credit='Hero photo: Dutch Morocco Investments SARL via <a href="https://commons.wikimedia.org/wiki/File:11_Terrace_pool_11.jpg" target="_blank" rel="noopener" class="underline hover:text-gold">Wikimedia Commons</a> (CC BY-SA 4.0).'))
    body += reviews(dict(eyebrow="Rider experiences", title="Guests who came for a week",
                         lead="Riders rate their Essaouira wing foil packages 5.0/5.", items=[
        ("Booked a 3-night package: lessons, wind briefings and great vibes. Already planning to come back next season.",
         "Jonas B.", "Berlin, Germany · Wing Foil Package", "assets/reviews/jonas.jpg", "object-top", "Viator"),
        WING_REVIEWS[0], RENTAL_REVIEWS[0]]))
    body += faq(dict(title="Wing foil packages: your questions answered"), PACKAGE_FAQ)
    body += booking(p)
    body += related(p["file"])
    return page(p, body)


# =====================================================================  SURF

SURF_FAQ = [
    ("How much does a surf lesson cost in Essaouira?", "A 2-hour surf lesson costs €30 per person in a group, €40 per person in semi-private and €50 in private. Packs go from €58 (4 hours, group) to €275 (12 hours, private)."),
    ("Is Essaouira good for beginner surfers?", "Yes. Essaouira's Main Beach has long, gentle sandy-bottom waves that are perfect for learning, while nearby spots like Sidi Kaouki offer more powerful waves for advanced surfers."),
    ("How long is a surf lesson?", "Each surf lesson lasts 2 hours, including a beach warm-up, theory and practice in the water."),
    ("Do you teach kids?", "Yes. Kids from 6 to 12 years old have dedicated sessions of maximum 2 hours, with a kids' week pack of 3 lessons from €87."),
    ("What is included in a surf lesson?", "The surfboard (soft-top for beginners), wetsuit, a certified ISA instructor, beach theory and insurance."),
    ("Do I need to know how to swim?", "Yes, you should be comfortable in the water. Beginner lessons take place in shallow water with the instructor close by."),
    ("How many lessons do I need to stand up?", "Most beginners stand up on whitewater waves during their first or second lesson. The beginner course of 3 × 2 hours covers ocean safety, paddling, the pop-up and catching waves."),
    ("What is the best season for surfing in Essaouira?", "October to April brings the biggest Atlantic swells (1.5 to 3 m), ideal for intermediates and advanced surfers. Summer has smaller waves that suit beginners."),
    ("What time of day is best for surfing?", "Mornings are usually cleaner, before the afternoon trade winds pick up. We schedule lessons around the tide and wind."),
    ("What is the water temperature?", "About 19 to 22 °C in summer and cooler in winter. We provide the right wetsuit for the season."),
    ("What are surf and riad packages?", "Packages combine accommodation in a riad with breakfast and surf lessons, equipment included: from €120 for 2 nights + 4 hours to €359 for 6 nights + 12 hours."),
    ("Which surf package is the most popular?", "The 5 nights + 10 hours package at €299 per person is our most popular choice for a full surf week."),
    ("Are your surf instructors certified?", "Yes. Our surf coaches are ISA (International Surfing Association) certified and teach in English, French and Arabic."),
    ("What level is the intermediate course?", "The intermediate course (5 × 2 hours with video analysis) is for surfers who already catch whitewater waves and want to work on line-up positioning, turning and reading sets."),
    ("Do you offer advanced coaching?", "Yes. Advanced surfers can book private coaching, often at Sidi Kaouki or other spots depending on the swell."),
    ("Where are the surf lessons held?", "Mainly on Essaouira Main Beach. Depending on the swell and wind, we may move to nearby beaches such as Sidi Kaouki."),
    ("Can I rent a surfboard?", "Yes, ask us on WhatsApp for surfboard and wetsuit rental for independent surfers."),
    ("Can families take lessons together?", "Yes. Families can book a private or semi-private lesson, and kids can join dedicated sessions adapted to their age."),
    ("What should I bring to a surf lesson?", "Swimwear, a towel, sunscreen and water. We provide the board and wetsuit."),
    ("Can I combine surf and wing foil?", "Yes. Many guests surf in the morning when the sea is cleaner and wing foil in the afternoon when the wind picks up."),
    ("Is surfing safe in Essaouira?", "Yes, with an instructor. We choose safe zones for your level, teach ocean safety first and keep small groups."),
    ("What is the semi-private surf lesson?", "A semi-private lesson is for 2 people with one instructor, at €40 per person for 2 hours — more personal attention than a group."),
    ("Do you offer video analysis?", "Yes, video analysis is included in the intermediate course and available on request for private lessons."),
    ("How do I book a surf lesson?", "Use the booking form on this page or send us a WhatsApp message at +212 601-182921 with your dates, level and number of people."),
    ("What happens if the waves are too big or too small?", "We adapt the spot or reschedule your session, so you always surf in conditions that suit your level."),
]

SURF = dict(
    file="surf-essaouira.html", crumb="Surf Lessons", activity="Surf Lessons",
    title="Surf Lessons Essaouira | ISA Surf School from €30",
    description="Surf lessons in Essaouira with ISA coaches: 2h group €30, semi-private €40, private €50, kids 6–12 & surf + riad packages from €120. Board & wetsuit included.",
    service_name="Surf Lessons Essaouira", service_type="Surf lessons",
    offers=[("Group Surf Lesson (2h)", 30), ("Semi-Private Surf Lesson (2h)", 40), ("Private Surf Lesson (2h)", 50),
            ("Surf & Riad 2 nights + 4h", 120), ("Surf & Riad 5 nights + 10h", 299), ("Surf & Riad 6 nights + 12h", 359)],
    hero_img="assets/surf/surf-hero-wave.jpg", hero_alt="Surfer in an orange rashguard riding a whitewater wave on Essaouira beach",
    hero_eyebrow="ISA certified surf coaches", h1='Surf Lessons in <span class="text-gold">Essaouira</span>',
    hero_lead="Learn to surf on Essaouira's long, gentle waves — or level up with video coaching and advanced sessions. All boards and wetsuits included.",
    hero_cta="Book a surf lesson",
    hero_chips=[("clock", "Session", "2 hours"), ("users", "Group from", "€30 / person"), ("child", "Kids", "6 – 12 years"), ("wave", "Swell", "1.5 – 3 m (winter)")],
    hero_logos=[("assets/logos/isa-white.svg", "ISA")],
    book_img="assets/surf/surf-06.jpg", book_title="Book your surf lesson",
)


def build_surf():
    p = SURF
    p["faq"] = SURF_FAQ
    body = hero(p)
    body += facts([
        ("award", "ISA certified", "Qualified surf coaches teaching in English, French and Arabic."),
        ("wave", "Perfect learning waves", "Long, gentle sandy-bottom waves on Main Beach."),
        ("child", "Kids 6–12", "Dedicated 2-hour sessions and a kids' week pack."),
        ("board", "Boards & wetsuits", "Soft-tops for beginners, performance boards for experienced surfers."),
        ("video", "Video analysis", "Included in the intermediate course."),
        ("thermo", "19–22 °C water", "In summer — wetsuits provided all year."),
    ])
    body += intro(dict(
        eyebrow="Surf school in Morocco", title="Surf Essaouira with certified coaches",
        paras=["Essaouira's wide sandy bay is one of Morocco's best places to learn to surf, with gentle waves on Main Beach and more powerful breaks nearby for experienced surfers. Our ISA certified coaches teach ocean safety first, then paddling, the pop-up and catching your own waves.",
               "From October to April the Atlantic swell builds to 1.5–3 m, ideal for progressing surfers. Mornings are usually the cleanest, so we schedule lessons around the tide and wind."],
        bullets=["Beginner, intermediate, advanced and kids' courses", "Small groups and private coaching", "Boards, wetsuits and insurance included", "Surf + riad packages available"],
        img="assets/surf/surf-intro-briefing.jpg", alt="Surf coach demonstrating the pop-up on the sand to students in orange rashguards in Essaouira",
        stats=[("€30", "group 2 h"), ("6+", "kids age"), ("ISA", "certified")]))
    body += offers(dict(eyebrow="Surf lessons Essaouira", title="Choose your surf lesson format",
                        lead="2-hour sessions with board, wetsuit and a certified ISA instructor.", cols="lg:grid-cols-4", cards=[
        dict(img="assets/surf/surf-hero-group-hd.jpg", alt="Happy surf group in orange rashguards with surfboards on Essaouira beach", tag="Group", icon="users",
             title="Group Surf Lesson", meta="2 hours · small group", desc="Learn the basics with other beginners in a fun, motivating group.",
             bullets=["Ocean safety & theory", "Paddling & pop-up", "Soft-top board & wetsuit"], price_label="2 h / person", price="€30", service="Group Surf Lesson (2h)", cta="Book"),
        dict(img="assets/surf/surf-semiprivate.jpg", alt="Surf coach in orange rashguard guiding a student on a wave during a semi-private lesson in Essaouira", tag="Semi-Private", icon="pair", featured=True,
             popular="Most Popular", title="Semi-Private Lesson", meta="2 hours · 2 surfers", desc="Two surfers, one coach — more waves and personal feedback.",
             bullets=["Personal corrections", "Wave selection", "Board & wetsuit"], price_label="2 h / person", price="€40", service="Semi-Private Surf Lesson (2h)", cta="Book"),
        dict(img="assets/surf/surf-intro-rider-hd.jpg", alt="Smiling surfer in an orange rashguard riding a wave during private coaching in Essaouira", tag="Private", icon="user",
             title="Private Surf Lesson", meta="2 hours · 1-on-1", desc="Fully personalised coaching for the fastest progression at any level.",
             bullets=["Tailored to your goals", "Video on request", "Spot chosen for you"], price_label="2 h session", price="€50", service="Private Surf Lesson (2h)", cta="Book"),
        dict(img="assets/surf/surf-kids.jpg", alt="Young kid in an orange rashguard standing on a yellow surfboard with a coach in gentle waves", tag="Kids 6–12", icon="child",
             title="Kids Surf Lesson", meta="Max 2 hours · ages 6–12", desc="Safe, playful sessions in shallow water with a patient coach.",
             bullets=["Private €50 · semi €40 · group €30", "Week pack of 3 lessons from €87", "Small soft-top boards"], price_label="per child / lesson", price="from €30", service="Kids Surf Lesson", cta="Book"),
    ]))
    body += prices(dict(eyebrow="Surf lesson prices", title="Surf lesson packs", lead="All prices in EUR per person, board and wetsuit included.", tables=[
        dict(caption="Surf lesson packs (EUR / person)", headers=["Hours", "Group", "Semi-Private", "Private"],
             rows=[["2 hours", "€30", "€40", "€50"], ["4 hours", "€58", "€75", "€95"], ["6 hours", "€87", "€110", "€140"],
                   ["8 hours", "€112", "€145", "€185"], ["10 hours", "€139", "€180", "€230"], ["12 hours", "€166", "€215", "€275"]],
             highlight=(2, 2), note="Packs can be split across your stay."),
        dict(caption="Kids surf lessons (ages 6–12)", headers=["Format", "Per lesson", "Week pack (3 lessons)"], minw="min-w-[460px]",
             rows=[["Private", "€50", "€140"], ["Semi-Private", "€40", "€110"], ["Group", "€30", "€87"]],
             note="Kids' sessions last a maximum of 2 hours."),
    ]))
    body += prices(dict(
        eyebrow="Surf equipment rental", title="Rent a surfboard in Essaouira",
        lead="Softboards for easy cruising and hardboards for performance surfing — wetsuit, leash, secure storage and shower all included.",
        tables=[dict(
            caption="Surfboard rental prices (EUR · wetsuit, leash, storage & shower included)",
            headers=["Duration", "Softboard", "Hardboard"], minw="min-w-[460px]",
            rows=[["2 hours", "€10", "€20"], ["3 hours", "€15", "€25"], ["Full day", "€25", "€35"]],
            highlight=(2, 1),
            note="Every rental includes wetsuit, leash, board storage, changing room and shower at our beachfront school.",
        )],
        after=(
            '<div class="reveal mt-10 grid gap-6 sm:grid-cols-3">'
            '<article class="flex flex-col items-center rounded-2xl bg-white p-6 text-center shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:ring-gold/40">'
            '<div class="flex h-56 w-full items-center justify-center rounded-xl bg-white p-3"><img src="assets/surf/rental-softboard.jpg" alt="Orange softboard for surf rental in Essaouira" class="h-full w-auto object-contain" loading="lazy" /></div>'
            '<span class="mt-4 rounded-full bg-gold/10 px-3 py-1 text-xs font-extrabold uppercase tracking-[0.14em] text-gold">From €10 / 2h</span>'
            '<h3 class="mt-2 font-display text-2xl font-bold text-ink">Softboard</h3>'
            '<p class="mt-1 text-sm text-ink/65">Stable, forgiving foam boards for beginners &amp; fun sessions. 2h €10 · 3h €15 · Full day €25.</p>'
            '</article>'
            '<article class="flex flex-col items-center rounded-2xl bg-white p-6 text-center shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:ring-gold/40">'
            '<div class="flex h-56 w-full items-center justify-center rounded-xl bg-white p-3"><img src="assets/surf/rental-hardboard.jpg" alt="Orange fish hardboard surfboard for rental in Essaouira" class="h-full w-auto object-contain" loading="lazy" /></div>'
            '<span class="mt-4 rounded-full bg-gold/10 px-3 py-1 text-xs font-extrabold uppercase tracking-[0.14em] text-gold">From €20 / 2h</span>'
            '<h3 class="mt-2 font-display text-2xl font-bold text-ink">Hardboard</h3>'
            '<p class="mt-1 text-sm text-ink/65">Responsive fish, funboards &amp; shortboards for intermediate to advanced surfers. 2h €20 · 3h €25 · Full day €35.</p>'
            '</article>'
            '<article class="flex flex-col items-center rounded-2xl bg-white p-6 text-center shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:ring-gold/40">'
            '<div class="flex h-56 w-full items-center justify-center rounded-xl bg-white p-3"><img src="assets/surf/rental-wetsuit.jpg" alt="Soöruz orange and black wetsuit included with surf rental" class="h-full w-auto object-contain" loading="lazy" /></div>'
            '<span class="mt-4 rounded-full bg-ocean-light px-3 py-1 text-xs font-extrabold uppercase tracking-[0.14em] text-ocean">Included · €0 extra</span>'
            '<h3 class="mt-2 font-display text-2xl font-bold text-ink">Wetsuit, Leash &amp; Shower</h3>'
            '<p class="mt-1 text-sm text-ink/65">Full wetsuit, leash, secure board storage, changing room &amp; hot shower included with every rental.</p>'
            '</article>'
            '</div>'
        ),
    ), sid="surf-rental", bg="bg-ocean-light/60")
    body += packs(dict(eyebrow="Surf & riad packages", title="Surf holidays in Essaouira", cols="lg:grid-cols-5",
                       lead="Accommodation in a riad with breakfast + surf lessons, equipment included. Prices per person.", bg="bg-white", sid="surf-packs", items=[
        dict(title="2 nights", meta="+ 4 hours of surf", icon="home", price="€120", service="Surf & Riad Package — 2 nights + 4h", features=["Riad + breakfast", "Board & wetsuit"]),
        dict(title="3 nights", meta="+ 6 hours of surf", icon="home", price="€180", service="Surf & Riad Package — 3 nights + 6h", features=["Riad + breakfast", "Board & wetsuit"]),
        dict(title="4 nights", meta="+ 8 hours of surf", icon="home", price="€240", service="Surf & Riad Package — 4 nights + 8h", features=["Riad + breakfast", "Board & wetsuit"]),
        dict(title="5 nights", meta="+ 10 hours of surf", icon="star", popular=True, price="€299", service="Surf & Riad Package — 5 nights + 10h", features=["Riad + breakfast", "Board & wetsuit"]),
        dict(title="6 nights", meta="+ 12 hours of surf", icon="home", price="€359", service="Surf & Riad Package — 6 nights + 12h", features=["Riad + breakfast", "Board & wetsuit"]),
    ]))
    body += included(dict(inc_title="Everything you need to surf", included=[
        ("board", "Surfboard", "soft-top for beginners, performance boards for experienced surfers."),
        ("thermo", "Wetsuit", "adapted to the season and water temperature."),
        ("award", "ISA certified coach", "ocean safety, technique and wave selection."),
        ("video", "Video analysis", "included in the intermediate course, on request in private lessons."),
        ("shield", "Insurance", "school insurance included in every lesson."),
    ], con_title="Surf lesson conditions", conditions=[
        ("Session duration", "2 hours per lesson, scheduled around the tide and the cleanest conditions."),
        ("Requirements", "Comfortable in the water. Kids from 6 years old in dedicated sessions."),
        ("Conditions", "If the waves are not safe or suitable, we change spot or reschedule."),
        ("What to bring", "Swimwear, towel, sunscreen and water."),
        ("Languages", "Coaching in English, French and Arabic."),
    ]))
    body += levels(dict(eyebrow="Surf courses", title="A course for every level", cols="lg:grid-cols-4", steps=[
        ("Beginner", "3 × 2 h", "Ocean safety, paddling, the pop-up and catching whitewater waves.", ["Safety", "Pop-up", "Whitewater"]),
        ("Intermediate", "5 × 2 h + video", "Line-up positioning, turning and reading sets, with video analysis.", ["Line-up", "Turning", "Video"]),
        ("Advanced", "Private coaching", "Personal coaching on more powerful waves such as Sidi Kaouki.", ["Manoeuvres", "Big swell", "Spot choice"]),
        ("Kids 6–12", "Max 2 h", "Fun, safe sessions in shallow water to build confidence.", ["Games", "Balance", "Safety"]),
    ]))
    body += certs(dict(eyebrow="Diplomas", title="ISA certified surf coaching", cols="lg:grid-cols-3", items=[
        ("assets/logos/isa-white.svg", "ISA", "ISA — International Surfing Association", "Our surf coaches are ISA certified: international standards for surf instruction, water safety and rescue."),
        ("icon:shield", "SAFETY", "Ocean safety first", "Every course starts with currents, waves and surf etiquette so you surf safely on any beach."),
        ("icon:video", "VIDEO", "Video coaching", "See your surfing on screen and fix your technique faster in the intermediate course."),
    ]))
    body += gallery(dict(eyebrow="Surf gallery", title="Surfing the Atlantic", lg_cols="lg:columns-3",
                         photos=[
                             ("assets/surf/surf-gal-kid-smile.jpg", "Young surfer in an orange rashguard smiling on a yellow surfboard"),
                             ("assets/surf/surf-hero-group-hd.jpg", "Happy surf group in orange rashguards with surfboards on Essaouira beach"),
                             ("assets/surf/surf-semiprivate.jpg", "Surf coach in orange rashguard guiding a student on a wave"),
                             ("assets/surf/surf-kids.jpg", "Kids surf lesson in shallow whitewater waves in Essaouira"),
                             ("assets/surf/surf-intro-rider-hd.jpg", "Smiling surfer in an orange rashguard riding a gentle Atlantic wave"),
                             ("assets/surf/surf-gal-popup.jpg", "Surfer popping up on an orange board in Essaouira bay"),
                             ("assets/surf/surf-gal-rider2.jpg", "Surfer balancing on a soft-top board in an orange rashguard"),
                         ]))
    body += reviews(dict(eyebrow="Surfer experiences", title="What our surf students say",
                         lead="Beginners, families and improvers rate their Essaouira surf lessons 5.0/5.", items=[
        ("I stood up on my second lesson! The coach explained everything clearly and the soft-top boards made it easy.", "Emma W.", "Manchester, UK · Beginner Course", None, "from-ocean to-ink", "Tripadvisor"),
        ("Our two kids loved their sessions — patient coaches, shallow water and lots of fun. We booked the week pack.", "Pierre & Julie D.", "Bordeaux, France · Kids Surf", None, "from-gold to-gold-dark", "GetYourGuide"),
        ("The video analysis in the intermediate course changed my turns completely. Great vibe at the school.", "Lukas H.", "Munich, Germany · Intermediate", None, "from-ocean to-gold", "BookSurfCamps"),
    ]))
    body += faq(dict(title="Surf lessons in Essaouira: your questions answered"), SURF_FAQ)
    body += booking(p)
    body += related(p["file"])
    return page(p, body)


# =====================================================================  KITESURF

KITE_FAQ = [
    ("How much does a kitesurf lesson cost in Essaouira?", "A 2-hour kitesurf lesson costs €55 per person in a group, €80 per person in semi-private and €100 in private. Packs go up to €310 (group), €435 (semi-private) and €553 (private) for 12 hours."),
    ("How long does it take to learn kitesurfing?", "IKO Level 1 takes about 6 hours. Most beginners need 10 to 15 hours to ride independently in both directions."),
    ("Is Essaouira good for kitesurfing?", "Yes. Essaouira is known as the 'Wind City of Africa', with more than 300 windy days a year and north-north-east trade winds of 15 to 35 knots."),
    ("When is the best season for kitesurfing?", "The wind blows all year, but it is strongest and most consistent from April to October. Winter offers lighter days that suit beginners."),
    ("Are your kitesurf instructors certified?", "Yes. Our kitesurf instructors are IKO (International Kiteboarding Organization) certified and teach in English, French and Arabic."),
    ("What does the Discovery level cover?", "The Discovery level covers the wind window, kite control on the beach and in the water, and body dragging."),
    ("What will I learn in Level 2 and Level 3?", "Level 2 focuses on the water start and riding in both directions. Level 3 covers riding upwind, transitions and becoming an independent rider."),
    ("Do you teach jumping?", "Yes. Level 4 introduces jumping and advanced safety for riders who are already independent."),
    ("What equipment is included in kitesurf lessons?", "Kite, bar, board, harness, wetsuit, helmet and impact vest are included, with walkie-talkie radio helmets for live coaching."),
    ("Can I rent kitesurf equipment?", "Yes. Independent kitesurfers can rent a full pack (kite, bar, board, harness and wetsuit) with a briefing for €40 for 2 hours."),
    ("What level do I need to rent kite gear?", "You must be an independent rider: able to launch and land safely, ride upwind and perform self-rescue."),
    ("What are kite and riad packages?", "Packages combine riad accommodation with kitesurf lessons: from €199 for 2 nights + 4 hours to €599 for 6 nights + 12 hours."),
    ("Do you have family accommodation?", "Yes, a family apartment is available from about €45 to €65 per night. Ask us on WhatsApp."),
    ("What is the minimum age for kitesurf lessons?", "Kitesurfing requires enough strength and weight to control the kite. We generally start from 12 years old, depending on the child's weight and the wind."),
    ("Is there a rescue boat?", "We don't use a boat. Lessons take place in safe zones adapted to your level, with instructors close to you, a beach quad and walkie-talkie radio helmets."),
    ("What wind direction do you get in Essaouira?", "The dominant trade wind blows from the north-north-east, side-shore in the main bay, which is ideal and safe for kitesurfing."),
    ("Is kitesurfing harder than wing foiling?", "Kitesurfing requires more safety training at the start because the kite is powerful, but once you can water start progress is very quick. Wing foiling is easier to start but takes time to master the foil."),
    ("What should I bring?", "Swimwear, a towel, sunscreen, sunglasses with a strap and water. All kitesurf equipment is provided."),
    ("Can I combine kitesurf and wing foil lessons?", "Yes. Many riders try both, and we can build a combined plan for your stay."),
    ("What happens if there is not enough wind?", "If conditions are not suitable, we reschedule your lesson free of charge or credit your hours."),
    ("Is the water cold?", "The Atlantic is about 19 to 22 °C in summer and cooler in winter; we provide wetsuits adapted to the season."),
    ("What is the difference between group and private kite lessons?", "Group lessons share the instructor and equipment rotation, which keeps the price low. Private lessons give you a dedicated instructor and kite for the fastest progression."),
    ("Will I get an IKO certification card?", "Yes, after your course you can receive your IKO level card, recognised by kite schools worldwide."),
    ("Where do the kitesurf lessons take place?", "On Essaouira Main Beach, a huge sandy bay with side-shore wind and plenty of space."),
    ("How do I book a kitesurf lesson?", "Use the booking form on this page or send us a WhatsApp message at +212 601-182921 with your dates, level and number of people."),
]

KITE = dict(
    file="kitesurf-essaouira.html", crumb="Kitesurf Lessons", activity="Kitesurf Lessons",
    title="Kitesurf Lessons Essaouira | IKO School from €55",
    description="Kitesurf lessons in Essaouira with IKO instructors: 2h group €55, semi-private €80, private €100, kite rental & kite + riad packages from €199. Gear included.",
    service_name="Kitesurf Lessons Essaouira", service_type="Kitesurf lessons",
    offers=[("Group Kitesurf Lesson (2h)", 55), ("Semi-Private Kitesurf Lesson (2h)", 80), ("Private Kitesurf Lesson (2h)", 100),
            ("Kitesurf Rental (2h)", 40), ("Kite & Riad 2 nights + 4h", 199), ("Kite & Riad 6 nights + 12h", 599)],
    hero_img="assets/kite/kite-group-card.jpg", hero_alt="Two smiling kitesurfers in orange rashguards with a kite bar and twintip board on Essaouira beach",
    hero_eyebrow="IKO certified kite school", h1='Kitesurf Lessons in <span class="text-gold">Essaouira</span>',
    hero_lead="Learn to kitesurf in the Wind City of Africa: 300+ windy days, side-shore trade winds and a huge sandy bay. IKO levels 1 to 4, rental and kite holidays.",
    hero_cta="Book a kitesurf lesson",
    hero_chips=[("clock", "Session", "2 hours"), ("users", "Group from", "€55 / person"), ("wind", "Wind", "15 – 35 knots"), ("sun", "Windy days", "300+ / year")],
    hero_logos=[("assets/logos/iko.svg", "IKO"), ("assets/logos/duotone-white.svg", "Duotone"), ("assets/logos/eleveight-white.svg", "Eleveight")],
    book_img="assets/kite/kite-11.jpg", book_title="Book your kitesurf lesson",
)

KITE_GALLERY = [
    ("assets/kite/kite-gal-camp.jpg", "Kitesurf camp group in orange rashguards with twintip boards on the beach"),
    ("assets/kite/kite-semiprivate-card.jpg", "Kitesurf instructor guiding a smiling student in orange rashguards"),
    ("assets/kite/kite-group-card.jpg", "Two kitesurfers in orange rashguards holding bar and board on the sand"),
    ("assets/kite/kite-private-card.jpg", "Private kitesurf coach and celebrating student in orange rashguard"),
    ("assets/kite/kite-hero-board-off.jpg", "Kitesurfer mid-air board-off jump with an orange Nobile twintip"),
    ("assets/kite/kite-hero-jump.jpg", "Freestyle kitesurf jump with an orange board over turquoise water"),
    ("assets/kite/kite-gal-beach-kites.jpg", "Orange inflatable kites lined up on the sandy beach ready for launch"),
    ("assets/kite/kite-intro-coaching.jpg", "Kitesurf lesson in turquoise water with orange helmets and vests"),
    ("assets/kite/kite-gal-ride1.jpg", "Kitesurfer in orange rashguard and helmet carving across turquoise water"),
    ("assets/kite/kite-gal-ride2.jpg", "Kitesurfer cruising upwind in an orange rashguard in sunny conditions"),
    ("assets/kite/kite-gal-ride3.jpg", "Smiling kitesurfer in an orange rashguard riding a red twintip board"),
    ("assets/kite/kite-gal-pro-jump.jpg", "Kitesurfer flying horizontally mid-air in an orange and black wetsuit"),
]


def build_kite():
    p = KITE
    p["faq"] = KITE_FAQ
    body = hero(p)
    body += facts([
        ("award", "IKO certified", "International Kiteboarding Organization instructors."),
        ("wind", "300+ windy days", "North-north-east trade winds of 15–35 knots."),
        ("pin", "Huge sandy bay", "Side-shore wind and space on Essaouira Main Beach."),
        ("radio", "Radio helmets", "Live walkie-talkie coaching while you ride."),
        ("quad", "Beach quad", "Support along the bay during every session."),
        ("kite", "Full equipment", "Kite, bar, board, harness, wetsuit, helmet and vest."),
    ])
    body += intro(dict(
        eyebrow="Kite school in Morocco", title="Learn kitesurfing in the Wind City of Africa",
        paras=["Essaouira's reliable trade winds make it one of Morocco's best kitesurf destinations. The wind blows from the north-north-east, side-shore over a huge sandy bay — safe for beginners and fun for experienced riders. The strongest season runs from April to October.",
               "Our IKO certified instructors guide you from your first kite flight to riding upwind and jumping, with full equipment, walkie-talkie radio helmets and beach quad support."],
        bullets=["IKO Level 1 in about 6 hours", "Group, semi-private and private lessons", "Rental for independent riders from €40", "Kite + riad packages from €199"],
        img="assets/kite/kite-intro-coaching.jpg", alt="Kitesurf instructor teaching two students in orange helmets and vests in turquoise water",
        stats=[("€55", "group 2 h"), ("6 h", "IKO level 1"), ("300+", "windy days")]))
    body += offers(dict(eyebrow="Kitesurf lessons Essaouira", title="Choose your kitesurf format",
                        lead="2-hour sessions with full equipment and an IKO certified instructor.", cols="lg:grid-cols-4", cards=[
        dict(img="assets/kite/kite-group-card.jpg", alt="Two smiling kitesurfers in orange rashguards with a kite bar and twintip board on the beach", tag="Group", icon="users", title="Group Kite Lesson",
             meta="2 hours · small group", desc="Discover kitesurfing with other beginners: wind window, kite control and body drag.",
             bullets=["Kite control on the beach", "Safety systems", "Full equipment"], price_label="2 h / person", price="€55", service="Group Kitesurf Lesson (2h)", cta="Book"),
        dict(img="assets/kite/kite-semiprivate-card.jpg", alt="Kitesurf instructor guiding a smiling student in orange rashguards on the beach", tag="Semi-Private", icon="pair", featured=True, popular="Most Popular",
             title="Semi-Private Lesson", meta="2 hours · 2 riders", desc="Two riders with one instructor — more kite time and personal feedback.",
             bullets=["Water start & riding", "Radio helmet coaching", "Full equipment"], price_label="2 h / person", price="€80", service="Semi-Private Kitesurf Lesson (2h)", cta="Book"),
        dict(img="assets/kite/kite-private-card.jpg", alt="Private kitesurf instructor and celebrating student in orange rashguard on the beach", tag="Private", icon="user", title="Private Kite Lesson",
             meta="2 hours · 1-on-1", desc="Dedicated instructor and kite for the fastest progression, from first rides to jumps.",
             bullets=["Fully personalised", "Upwind, transitions, jumps", "Full equipment"], price_label="2 h session", price="€100", service="Private Kitesurf Lesson (2h)", cta="Book"),
        dict(img="assets/kite/kite-hero-jump.jpg", alt="Independent kitesurfer jumping with an orange Nobile twintip board in Essaouira", tag="Rental", icon="kite", title="Kitesurf Rental",
             meta="Independent riders", desc="Full pack with a briefing for riders who can already ride upwind and self-rescue.",
             bullets=["Kite, bar & board", "Harness & wetsuit", "Spot briefing"], price_label="2 hours", price="€40", service="Kitesurf Rental (2h)", cta="Reserve"),
    ]))
    body += prices(dict(eyebrow="Kitesurf lesson prices", title="Kitesurf lesson packs", lead="All prices in EUR per person, full equipment included.", tables=[
        dict(caption="Kitesurf lesson packs (EUR / person)", headers=["Hours", "Group", "Semi-Private", "Private"],
             rows=[["2 hours", "€55", "€80", "€100"], ["4 hours", "€110", "€155", "€196"], ["6 hours", "€160", "€232", "€291"],
                   ["8 hours", "€210", "€300", "€384"], ["10 hours", "€260", "€370", "€479"], ["12 hours", "€310", "€435", "€553"]],
             highlight=(2, 2), note="IKO Level 1 takes about 6 hours. Packs can be split across your stay."),
        dict(caption="Kitesurf rental", headers=["Option", "Includes", "Price"], minw="min-w-[460px]",
             rows=[["Full pack · 2 hours", "Kite, bar, board, harness, wetsuit + briefing", "€40"]],
             note="Independent level required: launch, land, ride upwind and self-rescue."),
    ], after=(
        '<div class="reveal mt-10 grid gap-6 sm:grid-cols-3">'
        '<article class="flex flex-col items-center rounded-2xl bg-white p-6 text-center shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:ring-gold/40">'
        '<div class="flex h-56 w-full items-center justify-center rounded-xl bg-white p-3"><img src="assets/kite/rental-kite.jpg" alt="2027 Duotone orange inflatable kite for lessons and rental in Essaouira" class="h-full w-auto object-contain" loading="lazy" /></div>'
        '<span class="mt-4 rounded-full bg-gold/10 px-3 py-1 text-xs font-extrabold uppercase tracking-[0.14em] text-gold">5 – 12 m²</span>'
        '<h3 class="mt-2 font-display text-2xl font-bold text-ink">2027 Kites &amp; Bars</h3>'
        '<p class="mt-1 text-sm text-ink/65">Latest Duotone &amp; Eleveight kites matched to Essaouira&apos;s 15–35 knot trade winds.</p>'
        '</article>'
        '<article class="flex flex-col items-center rounded-2xl bg-white p-6 text-center shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:ring-gold/40">'
        '<div class="flex h-56 w-full items-center justify-center rounded-xl bg-white p-3"><img src="assets/kite/rental-twintip.jpg" alt="Orange North Prime twintip kiteboard for lessons and rental in Essaouira" class="h-full w-auto object-contain" loading="lazy" /></div>'
        '<span class="mt-4 rounded-full bg-gold/10 px-3 py-1 text-xs font-extrabold uppercase tracking-[0.14em] text-gold">All sizes</span>'
        '<h3 class="mt-2 font-display text-2xl font-bold text-ink">Twintip Boards</h3>'
        '<p class="mt-1 text-sm text-ink/65">Stable beginner boards to responsive freeride twintips for upwind riding and jumps.</p>'
        '</article>'
        '<article class="flex flex-col items-center rounded-2xl bg-white p-6 text-center shadow-[0_14px_36px_rgba(3,26,43,0.08)] ring-1 ring-ink/5 transition hover:-translate-y-1 hover:ring-gold/40">'
        '<div class="flex h-56 w-full items-center justify-center rounded-xl bg-white p-3"><img src="assets/surf/rental-wetsuit.jpg" alt="Soöruz orange and black wetsuit included with kitesurf lessons and rental" class="h-full w-auto object-contain" loading="lazy" /></div>'
        '<span class="mt-4 rounded-full bg-ocean-light px-3 py-1 text-xs font-extrabold uppercase tracking-[0.14em] text-ocean">Included · €0 extra</span>'
        '<h3 class="mt-2 font-display text-2xl font-bold text-ink">Wetsuit, Harness &amp; Safety</h3>'
        '<p class="mt-1 text-sm text-ink/65">4/3 or 3/2 wetsuit, waist or seat harness, helmet, impact vest &amp; shower all included.</p>'
        '</article>'
        '</div>'
    )))
    body += packs(dict(eyebrow="Kite & riad packages", title="Kitesurf holidays in Essaouira", cols="lg:grid-cols-5", bg="bg-white", sid="kite-packs",
                       lead="Riad accommodation + kitesurf lessons with full equipment. Prices per person.", items=[
        dict(title="2 nights", meta="+ 4 hours of kite", icon="home", price="€199", service="Kite & Riad Package — 2 nights + 4h", features=["Riad stay", "Full equipment"]),
        dict(title="3 nights", meta="+ 6 hours of kite", icon="home", price="€299", service="Kite & Riad Package — 3 nights + 6h", features=["Riad stay", "IKO Level 1"]),
        dict(title="4 nights", meta="+ 8 hours of kite", icon="home", price="€399", service="Kite & Riad Package — 4 nights + 8h", features=["Riad stay", "Full equipment"]),
        dict(title="5 nights", meta="+ 10 hours of kite", icon="star", popular=True, price="€499", service="Kite & Riad Package — 5 nights + 10h", features=["Riad stay", "Towards independence"]),
        dict(title="6 nights", meta="+ 12 hours of kite", icon="home", price="€599", service="Kite & Riad Package — 6 nights + 12h", features=["Riad stay", "Full equipment"]),
    ], note="Family apartment available from about €45–65 per night — ask us on WhatsApp."))
    body += included(dict(inc_title="Everything provided for your kite lessons", included=[
        ("kite", "Kite equipment", "kite, bar, board and harness adapted to your weight and the wind."),
        ("shield", "Safety kit", "wetsuit, helmet and impact vest."),
        ("radio", "Walkie-talkie radio helmets", "live coaching while you ride."),
        ("quad", "Beach quad", "support along the bay during your session."),
        ("award", "IKO certified instructor", "international teaching standards and IKO level card."),
    ], con_title="Kitesurf lesson conditions", conditions=STD_CONDITIONS + [
        ("Requirements", "Able to swim; generally from 12 years old depending on weight and wind."),
    ]))
    body += levels(dict(eyebrow="IKO progression", title="Your kitesurf levels", cols="lg:grid-cols-4", steps=[
        ("Discovery", "≈ 2–4 h", "Wind window, kite control on the beach and body dragging in the water.", ["Wind window", "Kite control", "Body drag"]),
        ("Level 2", "≈ 4–6 h", "Water start and your first rides in both directions.", ["Water start", "Both directions", "Board control"]),
        ("Level 3", "≈ 6–12 h", "Riding upwind, transitions and becoming an independent rider.", ["Upwind", "Transitions", "Independent"]),
        ("Level 4", "12 h +", "Introduction to jumping and advanced safety.", ["Jumps", "Advanced safety", "Style"]),
    ], note="IKO Level 1 is usually reached in about 6 hours."))
    body += certs(dict(eyebrow="Diplomas & equipment", title="IKO certified kite school", cols="lg:grid-cols-3", items=[
        ("assets/logos/iko.svg", "IKO", "IKO — International Kiteboarding Organization", "Our kitesurf instructors are IKO certified, the world's leading kite teaching standard. Get your IKO card after your course."),
        ("assets/logos/duotone-white.svg", "Duotone", "Duotone equipment", "Modern kites, bars and boards with reliable safety systems."),
        ("assets/logos/eleveight-white.svg", "Eleveight", "Eleveight equipment", "A second premium brand to match every rider and wind condition."),
    ]))
    body += gallery(dict(eyebrow="Kitesurf gallery", title="Kitesurfing in Essaouira & Morocco", photos=KITE_GALLERY))
    body += reviews(dict(eyebrow="Rider experiences", title="What our kite students say",
                         lead="From first kite flights to independent riding, students rate their Essaouira kite lessons 5.0/5.", items=[
        ("Got my IKO Level 1 in three sessions. The radio helmet made it so much easier to understand what to do with the kite.", "Marco R.", "Milan, Italy · Group Lessons", "assets/reviews/marco.jpg", "object-center", "GetYourGuide"),
        ("Private lessons were worth every euro — I was riding upwind by the end of the week. Super safe and professional team.", "Anna S.", "Amsterdam, Netherlands · Private", "assets/reviews/anna.jpg", "object-top", "Tripadvisor"),
        ("We booked the 5 nights kite and riad package. Great riad, great wind, great coaches. Already planning next year.", "Youssef & Sara", "Casablanca, Morocco · Kite Package", "assets/kite/kite-gal-pro-jump.jpg", "object-center", "Viator"),
    ]))
    body += faq(dict(title="Kitesurfing in Essaouira: your questions answered"), KITE_FAQ)
    body += booking(p)
    body += related(p["file"])
    return page(p, body)


if __name__ == "__main__":
    for name, fn in [("wing-foil-lessons.html", build_lessons), ("wing-foil-rental.html", build_rental),
                     ("wing-foil-packages.html", build_packages), ("surf-essaouira.html", build_surf),
                     ("kitesurf-essaouira.html", build_kite)]:
        out = fn()
        (ROOT / name).write_text(out, encoding="utf-8")
        print(f"{name}: {len(out) // 1024} KB")
