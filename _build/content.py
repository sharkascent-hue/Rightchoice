# -*- coding: utf-8 -*-
"""All copy for the Right Choice Roofing & Chimneys site. Edit here, then run build.py."""

BIZ = {
    "name": "Right Choice Roofing & Chimneys",
    "short": "Right Choice Roofing",
    "domain": "https://rightchoiceroofingandchimneys.ie",
    "phone": "085 862 5446",
    "phone_intl": "+353858625446",
    "wa": "087 065 1238",
    "wa_intl": "353870651238",
    "email": "rightchoiceroofing.ie@gmail.com",
    "reviews": 96,
    "rating": "5.0",
    "google": "https://share.google/m3kYdlzrAce4MKZKf",
    # Town/county the business is based in, shown in the footer and schema. Leave "" to hide.
    "base_town": "",
    "base_county": "",
}

# Tracking. Paste the IDs in and rebuild; leave "" to switch that tag off.
GA4_ID = "G-Z8VTYZRC29"            # e.g. "G-XXXXXXXXXX"
ADS_ID = "AW-17962272280"            # e.g. "AW-123456789"
ADS_LEAD_LABEL = "AFLnCPPeiMUdEJiMivVC"    # optional Google Ads conversion label for form leads, e.g. "AbCdEfGh123"
ADS_CALL_LABEL = "itnnCLqqg8UdEJiMivVC"    # optional Google Ads conversion label for phone taps

# image key -> (file, alt, w, h)
IMG = {
    "progress": ("work/rc-reroof-progress.webp", "Full re-roof in progress by Right Choice Roofing", 1200, 900),
    "repairs": ("work/rc-roof-repairs.webp", "Roof repairs on site with the Right Choice Roofing van", 1200, 900),
    "felt": ("work/rc-reroof-felt.webp", "Re-roof with new breathable felt and battens", 1179, 626),
    "fascia": ("work/rc-fascia-eaves.webp", "New fascia, soffit and eaves renewal", 1200, 1600),
    "onsite": ("work/rc-on-site.webp", "Right Choice Roofing & Chimneys van on site at a slate roof job", 1179, 826),
    "slate": ("work/slate-roof.webp", "New natural slate roof with scaffolding", 886, 1181),
    "natslate": ("work/natural-slate.webp", "Natural slate re-roof finished with lead-clad chimney", 886, 1030),
    "newbuild": ("work/new-build.webp", "New build roof under construction", 886, 664),
    "reroof": ("work/reroof.webp", "Full re-roof and new felt on a bungalow", 886, 498),
    "chimney": ("work/chimney-render.webp", "Chimney repair and render on a slate roof", 886, 1167),
    "flat": ("work/flat-roof.webp", "Fibreglass GRP flat roof installation", 886, 590),
    "lead": ("work/lead-valley.webp", "New lead valley being installed on a tiled roof re-roof", 1179, 1547),
    "grp": ("work/grp-flat.webp", "GRP fibreglass flat roof with new rooflight", 886, 499),
}

GALLERY = [
    ("progress", "Roofing", "Full re-roof in progress", "wide"),
    ("slate", "Roofing", "New natural slate roof", "tall"),
    ("chimney", "Chimney", "Chimney repair & render", "tall"),
    ("repairs", "Roofing", "Roof repairs on site", ""),
    ("grp", "Flat Roofs", "GRP flat roof & rooflight", ""),
    ("felt", "Roofing", "Re-roof & new felt", "wide"),
    ("fascia", "Fascia & Soffits", "Fascia & eaves renewal", "tall"),
    ("natslate", "Roofing", "Natural slate re-roof", "tall"),
    ("lead", "Leadwork", "New lead valley", "tall"),
    ("flat", "Flat Roofs", "Fibreglass flat roof", ""),
    ("onsite", "On Site", "Fully insured & on the job", ""),
    ("newbuild", "New Roofs", "New build roof", "wide"),
    ("reroof", "Roofing", "Full re-roof & felt", "wide"),
]

QUOTE_OPTIONS = ["Roof repair", "New roof / re-roof", "Flat roof", "Chimney repair", "Chimney rebuild",
                 "Chimney repointing", "Guttering / fascia / soffit", "Leadwork & flashing",
                 "Roof cleaning / moss removal", "Storm / emergency repair", "Not sure — need advice"]

# ---------------------------------------------------------------- SERVICES
SERVICES = [
  {
    "slug": "roof-repairs", "name": "Roof Repairs", "kw": "roof repairs", "img": "repairs", "img2": "onsite",
    "short": "Leaks, slipped slates, broken tiles and worn ridges fixed properly — not patched and forgotten.",
    "bullets": ["Roof leaks traced & fixed", "Slipped & missing slates", "Broken or cracked tiles", "Ridge & hip re-bedding", "Valley repairs", "Dry verge & bargeboards"],
    "title": "Roof Repairs | Leaks, Slates & Tiles Fixed | Free Quotes",
    "h1": "Roof Repairs in Dublin, Meath, Louth & Wicklow",
    "sub": "Leaking roof, slipped slates or a ridge that's come loose? We find the real cause, fix it properly and give you a straight price up front.",
    "body": [
      ("h2", "Fast, honest roof repairs"),
      ("p", "Most roof problems start small — one cracked tile, a slipped slate, a bit of ridge mortar washed out by an Irish winter. Left alone, that small gap lets water into felt, battens and ceilings, and a cheap repair turns into an expensive one. Our job is to catch it early, find exactly where the water is getting in and fix it so it stays fixed."),
      ("p", "We don't push full replacements when a repair will do. If your roof has years left in it, we'll tell you — and if it genuinely needs more, we'll show you why with photos from the roof."),
      ("h2", "Roof repairs we carry out"),
      ("check", ["Leak detection and repair", "Slipped, cracked and missing slates", "Broken and loose concrete tiles", "Ridge and hip tiles re-bedded or mechanically fixed", "Valley gutters relined (lead or GRP)", "Flashing and abutment leaks", "Dry verge and mortar verge repairs", "Felt and batten repairs", "Moss removal and roof cleaning", "Storm damage repairs"]),
      ("h2", "Signs your roof needs attention"),
      ("p", "Damp patches on ceilings or chimney breasts, daylight in the attic, slates or tile fragments in the garden, sagging gutters, or a ridge line that looks wavy from the road. If you notice any of these, call us before the next spell of bad weather — a quick repair now is always cheaper than ceiling and insulation damage later."),
      ("callout", "<b>Storm damage?</b> We prioritise leaks and storm repairs and can make a roof watertight quickly with temporary weatherproofing while the permanent repair is scheduled."),
    ],
    "faqs": [
      ("How much does a roof repair cost?", "It depends on access, the roof type and what's wrong — a few replacement slates is very different to re-bedding a full ridge. We look at the job and give you a free, fixed written price before any work starts, with no call-out charge for the quote."),
      ("Can you repair a roof instead of replacing it?", "In most cases, yes. Unless the felt and battens have failed across the whole roof, a targeted repair is usually the right call. We'll be honest about which one your roof needs."),
      ("Do you repair both slate and tile roofs?", "Yes — natural slate, fibre-cement slate and concrete tile roofs, plus flat roofs, chimneys, leadwork and guttering."),
      ("Can you come out quickly for a leak?", "Yes. Leaks and storm damage are prioritised. Call or WhatsApp us with a photo if you can and we'll get to you as fast as possible."),
    ],
  },
  {
    "slug": "new-roofs", "name": "New Roofs & Re-Roofing", "kw": "new roofs", "img": "slate", "img2": "progress",
    "short": "Complete re-roofs in natural slate, fibre-cement slate or concrete tile, with new felt, battens and leadwork.",
    "bullets": ["Full strip & re-roof", "Natural & fibre-cement slate", "Concrete tile roofs", "Breathable membrane & battens", "New builds & extensions", "Dry ridge & dry verge systems"],
    "title": "New Roofs & Re-Roofing | Slate & Tile Roofers | Free Quotes",
    "h1": "New Roofs & Full Re-Roofs",
    "sub": "When repairs no longer make sense, we strip and re-roof with quality materials — natural slate, fibre-cement slate or concrete tile — built to last decades.",
    "body": [
      ("h2", "A new roof, built properly"),
      ("p", "A re-roof is one of the biggest jobs a home will ever need, so it has to be done right. We strip the old covering back to the rafters, check and repair the timbers, and lay new breathable membrane, treated battens and your chosen slate or tile. Leadwork, valleys, ridges and verges are all renewed at the same time so the whole roof is sound."),
      ("p", "We keep the house protected throughout, work in sections so your roof is never left open to the weather, and leave the site clean when we're done."),
      ("h2", "What's included in a re-roof"),
      ("check", ["Full strip of old slates or tiles", "Rafter and timber inspection", "New breathable roofing membrane", "New treated battens and counter-battens", "Natural slate, fibre-cement slate or concrete tile", "New lead flashings and valleys", "Dry ridge and dry verge systems", "New fascia, soffit and gutters (if needed)", "Roof ventilation", "Full site clean-up and waste removal"]),
      ("h2", "Slate or tile?"),
      ("p", "Natural slate is the classic Irish roof — beautiful, long-lasting and ideal for period homes. Fibre-cement slate gives a neat slate look at a lower cost. Concrete tiles are hard-wearing and suit most modern houses and estates. We'll talk you through the options, the look and the price of each so you can choose what's right for your home."),
      ("callout", "<b>New builds and extensions:</b> we also roof new builds, extensions, garages and outbuildings — from felt and batten through to the finished ridge."),
    ],
    "faqs": [
      ("How long does a re-roof take?", "Most family homes take between a few days and two weeks depending on size, roof shape and the weather. We'll give you a realistic timeframe with your quote."),
      ("Do I need to move out during a re-roof?", "No. We work in sections and keep the roof weathertight at the end of each day, so you can stay at home throughout."),
      ("How do I know if I need a new roof or just repairs?", "If slates are failing all over, the felt is perished, or you're getting leaks in multiple places, a re-roof is usually better value long term. If problems are localised, repairs will do. We'll tell you honestly which it is."),
      ("Do you remove the old roof and waste?", "Yes — stripping, skip hire and full clean-up are included in our re-roof quotes."),
    ],
  },
  {
    "slug": "chimney-repairs", "name": "Chimney Repairs & Rebuilds", "kw": "chimney repairs", "img": "chimney", "img2": "natslate",
    "short": "Repointing, rebuilds, flaunching, caps, cowls and lead flashing to stop damp and keep your chimney safe.",
    "bullets": ["Chimney repointing", "Full & partial rebuilds", "Re-rendering", "Flaunching & pots", "Caps & cowls", "Chimney leadwork"],
    "title": "Chimney Repairs, Rebuilds & Repointing | Free Quotes",
    "h1": "Chimney Repairs in Dublin, Meath, Louth & Wicklow",
    "sub": "Chimneys take more weather than any other part of the house. We repair, repoint, render and rebuild chimneys so they're safe, sound and dry.",
    "body": [
      ("h2", "Chimney specialists — it's in our name"),
      ("p", "A chimney stack sits at the most exposed point of the roof, battered by wind, rain and frost. Over time the mortar erodes, render cracks, the flaunching around the pots breaks up and the lead flashing lifts. The result is damp on the chimney breast, stains on ceilings and, at worst, loose bricks that are a real safety risk."),
      ("p", "We repair chimneys properly — from a simple repoint or new cowl to taking a stack down and rebuilding it from the roofline up — and we finish them with new leadwork so they stay watertight."),
      ("h2", "Chimney services"),
      ("check", ["Chimney repointing", "Partial and full chimney rebuilds", "Chimney rendering and re-rendering", "New flaunching (the mortar cap)", "Chimney pots replaced or reset", "Caps, cowls and bird guards", "Lead flashing, soakers and back gutters", "Damp and leak investigation", "Removal of disused chimneys", "Brick replacement"]),
      ("h2", "Signs your chimney needs repair"),
      ("p", "Damp patches or staining on the chimney breast, crumbling mortar between bricks, cracked render, a leaning stack, loose or broken pots, or debris falling into the fireplace. Birds nesting in the flue and smoke blowing back into the room are also worth checking. If you see any of these, get it looked at before it gets worse."),
      ("callout", "<b>Chimney not in use?</b> We can cap it to keep rain and birds out while still allowing ventilation — or remove the stack below roof level and slate over it."),
    ],
    "faqs": [
      ("Can you repair my chimney without doing the roof?", "Absolutely — chimney repairs, repointing, rebuilds, caps and flashing are a big part of what we do, with or without other roof work."),
      ("Why is my chimney breast damp?", "The most common causes are failed lead flashing where the chimney meets the roof, porous or cracked render, eroded mortar joints, or rain entering an uncapped flue. We'll find the cause before recommending a fix."),
      ("Do I need scaffolding for chimney work?", "Often, yes — safe access is essential. We'll include the right access in your quote so there are no surprises."),
      ("Should I rebuild or repoint my chimney?", "If the bricks are sound and the stack is straight, repointing is usually enough. If it's leaning, cracked through or bricks are loose, a rebuild is the safe option."),
    ],
  },
  {
    "slug": "flat-roofs", "name": "Flat Roofs (GRP & Felt)", "kw": "flat roofs", "img": "grp", "img2": "flat",
    "short": "Seamless fibreglass (GRP) and torch-on felt flat roofs for extensions, garages and dormers — plus rooflights.",
    "bullets": ["Fibreglass (GRP) flat roofs", "Torch-on felt systems", "Flat roof repairs", "Rooflights & skylights", "Extensions & garages", "Dormer roofs"],
    "title": "Flat Roofs | Fibreglass GRP & Torch-On Felt | Free Quotes",
    "h1": "Flat Roofs — Fibreglass (GRP) & Felt",
    "sub": "Seamless, long-life flat roofs for extensions, garages, porches and dormers. New installs, overlays and flat roof repairs.",
    "body": [
      ("h2", "Flat roofs that don't pond, crack or leak"),
      ("p", "Old felt flat roofs are one of the most common sources of leaks we see. Ponding water, blistering and failed upstands all let water in eventually. We install fibreglass (GRP) flat roofs — a seamless, one-piece waterproof covering with no joints to fail — as well as high-performance torch-on felt systems."),
      ("p", "Every flat roof we build gets a properly prepared deck, correct falls so water runs off, neat trims and upstands, and clean finishes to gutters and walls."),
      ("h2", "Flat roof services"),
      ("check", ["Fibreglass (GRP) flat roofs", "Torch-on / 3-layer felt roofs", "Flat roof repairs and overlays", "New OSB decking", "Warm-roof insulation upgrades", "Rooflights and skylights fitted", "Extension and garage roofs", "Dormer and porch roofs", "Edge trims and upstands", "Gutter and outlet details"]),
      ("h2", "Why fibreglass (GRP)?"),
      ("p", "GRP is laid as a liquid resin and glass mat that cures into a single seamless sheet. It's tough enough to walk on, it won't crack in frost or soften in sun, and it looks clean and modern. It's our go-to choice for most extensions and garages, and it's ideal around rooflights where leaks usually start."),
      ("callout", "<b>Got a leaking flat roof?</b> Send us a photo on WhatsApp — we can often tell you straight away whether it needs a repair or a new covering."),
    ],
    "faqs": [
      ("How long does a GRP flat roof last?", "A properly installed fibreglass roof is very long-lasting with minimal maintenance. We'll talk you through the system we use when we quote."),
      ("Can you put a new flat roof over the old one?", "Sometimes. If the deck underneath is dry and sound we can overlay; if it's rotten or wet it needs to be replaced. We check before we quote."),
      ("Can you fit a rooflight in my flat roof?", "Yes — we supply and fit rooflights and skylights and detail them properly into GRP or felt so they stay watertight."),
      ("Do you repair felt flat roofs?", "Yes. Splits, blisters and failed upstands can often be repaired. If the roof has reached the end of its life we'll recommend a replacement."),
    ],
  },
  {
    "slug": "fascia-soffit-guttering", "name": "Fascia, Soffits & Guttering", "kw": "fascia, soffits & guttering", "img": "fascia", "img2": "reroof",
    "short": "uPVC fascia and soffit replacement, new gutters and downpipes, repairs and gutter cleaning.",
    "bullets": ["uPVC fascia & soffit", "Seamless & uPVC gutters", "Gutter repairs & realigning", "Gutter cleaning", "Downpipes", "Bargeboards"],
    "title": "Fascia, Soffit & Guttering | Replacement & Repairs | Free Quotes",
    "h1": "Fascia, Soffits & Guttering",
    "sub": "Rotten timber fascia, leaking gutters or overflowing downpipes? We replace and repair the whole roofline with low-maintenance uPVC.",
    "body": [
      ("h2", "Keep water off your walls and out of your house"),
      ("p", "Your fascia, soffit and gutters do a quiet but vital job: carrying hundreds of litres of rainwater away from the roof edge, walls and foundations. When timber fascia rots, joints leak or gutters clog with moss, water runs down walls and causes damp, stained render and rotten roof timbers."),
      ("p", "We replace old timber with modern uPVC fascia and soffit that never needs painting, fit new gutters and downpipes with the correct falls, and repair or clean existing systems that still have life left in them."),
      ("h2", "Roofline services"),
      ("check", ["uPVC fascia replacement", "Vented soffit boards", "Bargeboards and dry verge", "New gutters and downpipes", "Leaking joints repaired", "Sagging gutters realigned", "Gutter clearing and cleaning", "Moss removal from roofs and gutters", "Eaves protection and felt support trays", "Colours to match your home"]),
      ("h2", "Combine with roof work and save"),
      ("p", "If you're having a re-roof or repairs at the eaves, it's the ideal time to replace the fascia, soffit and gutters — the access is already there, and the whole roof edge is renewed in one go."),
    ],
    "faqs": [
      ("How often should gutters be cleaned?", "At least once a year, ideally after the leaves fall in autumn — more often if you have trees nearby. Blocked gutters overflow and soak walls."),
      ("Can you just replace the gutters?", "Yes. If your fascia is sound we can replace gutters and downpipes on their own."),
      ("What colours are available?", "White, black, brown, grey and anthracite are the most common. We'll match or upgrade your existing colour."),
    ],
  },
  {
    "slug": "leadwork-flashing", "name": "Leadwork & Flashing", "kw": "leadwork & flashing", "img": "lead", "img2": "chimney",
    "short": "Lead valleys, chimney flashing, abutments and roof-to-wall details — the joints where most leaks begin.",
    "bullets": ["Lead valleys", "Chimney flashing & soakers", "Step & cover flashing", "Roof-to-wall abutments", "Back gutters", "Dormer & bay leadwork"],
    "title": "Leadwork & Lead Flashing | Valleys, Chimneys & Abutments",
    "h1": "Leadwork & Lead Flashing",
    "sub": "Most roof leaks start at a joint — where the roof meets a chimney, wall or valley. Our leadwork seals those joints properly and permanently.",
    "body": [
      ("h2", "Where roofs leak, lead fixes it"),
      ("p", "Slates and tiles shed water well on their own — it's the junctions that cause trouble. Chimneys, valleys, walls, dormers and bay windows all need properly dressed lead to stay watertight. Old lead splits, lifts in the wind or was never fitted right in the first place, and water finds its way straight in."),
      ("p", "We cut, dress and fix lead to the correct codes and details, chased and pointed into brickwork, so it moves with the building and lasts for decades."),
      ("h2", "Leadwork we carry out"),
      ("check", ["Lead valleys renewed", "Chimney step and cover flashing", "Chimney back gutters and aprons", "Soakers and abutments", "Roof-to-wall flashing", "Dormer cheeks and tops", "Bay window roofs", "Porch and canopy leadwork", "Lead re-chasing and repointing", "Leak investigation"]),
      ("callout", "<b>Damp on a chimney breast or ceiling below a valley?</b> That's almost always a flashing or valley problem — and usually a very fixable one."),
    ],
    "faqs": [
      ("Why is my chimney flashing leaking?", "Lead can split from thermal movement, the mortar holding it into the brickwork can wash out, or it may have been fitted badly originally. We'll re-dress or replace it as needed."),
      ("Do you use lead or alternatives?", "We use traditional lead for flashings and valleys in most cases, and GRP valleys where they suit the roof better."),
      ("Can you fix a leaking valley without re-roofing?", "Yes. We lift the slates or tiles either side, renew the valley lining and re-lay them — no need for a full re-roof."),
    ],
  },
  {
    "slug": "storm-emergency-repairs", "name": "Storm & Emergency Repairs", "kw": "emergency roof repairs", "img": "onsite", "img2": "repairs",
    "short": "Fast response for storm damage, leaks and slipped slates — temporary weatherproofing and permanent repairs.",
    "bullets": ["Storm-damage repairs", "Emergency leak call-outs", "Slipped & missing slates", "Temporary weatherproofing", "Fallen chimney pots", "Insurance photos & reports"],
    "title": "Emergency Roof Repairs & Storm Damage | Fast Response",
    "h1": "Storm Damage & Emergency Roof Repairs",
    "sub": "Roof leaking after a storm? Slates down or a chimney pot loose? Call us — we prioritise emergencies and make your home safe and dry fast.",
    "body": [
      ("h2", "When the weather wins, we respond fast"),
      ("p", "Irish storms regularly lift slates, strip ridge tiles, bring down chimney pots and tear flashing. When water is coming through the ceiling, you need someone who will actually answer the phone and turn up. We prioritise emergency work and get roofs weathertight as quickly as safely possible."),
      ("h2", "What we do in an emergency"),
      ("check", ["Make the roof safe", "Temporary tarps & weatherproofing", "Replace slipped & missing slates", "Re-fix lifted ridge tiles", "Secure or remove loose chimney pots", "Re-dress storm-damaged lead", "Clear blocked valleys & gutters", "Photos for your insurer", "Written repair quote", "Permanent repair scheduled"]),
      ("h2", "Dealing with your insurer"),
      ("p", "If you're making a claim we can photograph the damage, explain what's happened and provide a written quote for the repair to send to your insurance company."),
      ("callout", "<b>Safety first:</b> if slates or a chimney are loose after a storm, keep people and cars away from that side of the house and call us. Don't go up on the roof yourself."),
    ],
    "faqs": [
      ("Do you do emergency roof repairs?", "Yes. For storm damage, leaks or slipped slates we respond as fast as we can to make your roof safe and watertight."),
      ("What should I do if my roof is leaking?", "Put a basin under the drip, move valuables, and if a ceiling is bulging with water, keep clear of it. Then call or WhatsApp us — a photo helps us bring the right materials."),
      ("Can you help with an insurance claim?", "We can provide photos of the damage and a written quote for the repairs for you to submit to your insurer."),
    ],
  },
]
SVC = {s["slug"]: s for s in SERVICES}

# Services that get a dedicated page per county
COMBO_SERVICES = ["roof-repairs", "chimney-repairs", "flat-roofs", "new-roofs"]

# ---------------------------------------------------------------- COUNTIES
COUNTIES = [
  {
    "slug": "dublin", "name": "Dublin", "img": "progress",
    "blurb": "Dublin city & county — from redbrick terraces to modern estates.",
    "intro": [
      "Dublin has some of the most varied roofs in the country. Victorian and Edwardian redbrick terraces in places like Rathmines, Phibsborough, Drumcondra and Ranelagh have natural slate roofs, valley gutters and tall multi-pot chimneys that need specialist care. Post-war and 1960s–70s semis across Crumlin, Artane, Coolock and Walkinstown typically carry concrete tiles that are now reaching the end of their life, while newer estates in Swords, Lucan and Clongriffin bring dry-verge, flat-roof extension and box-gutter issues of their own.",
      "Coastal suburbs — Howth, Clontarf, Sutton, Malahide, Dún Laoghaire and Dalkey — take the full force of easterly winds and salt air, which is hard on lead flashing, ridge mortar and chimney render. Whatever kind of Dublin home you have, we'll assess it honestly and quote a fair price.",
    ],
    "towns": ["swords", "malahide", "blanchardstown", "lucan", "tallaght", "clondalkin", "dun-laoghaire", "howth", "rathfarnham", "balbriggan"],
    "notes": {
      "roof-repairs": "In Dublin we're most often called to slipped natural slates on period terraces, perished ridge mortar on 1960s–70s semis, and leaking valley gutters hidden behind parapet walls on redbrick houses. Access on tight city streets takes planning — we organise it so neighbours and traffic aren't disrupted.",
      "chimney-repairs": "Dublin's older houses have tall, shared multi-pot chimney stacks — often straddling two homes. Decades of coal smoke, frost and wind erode the mortar and render. We repoint, re-render, rebuild and re-lead these stacks, and we're used to coordinating work on shared chimneys between neighbours.",
      "flat-roofs": "Rear kitchen extensions, return roofs and garage conversions across Dublin's suburbs are frequently topped with tired felt that ponds and leaks. We replace them with seamless fibreglass (GRP), fit rooflights to brighten the room below, and detail them neatly against existing walls.",
      "new-roofs": "Many Dublin semis built from the 1950s to the 1980s are now on their original concrete tiles and felt. A re-roof with new breathable membrane, battens and modern dry-ridge and dry-verge systems sets them up for decades. On period homes we re-roof in natural slate to keep their character.",
    },
    "faqs": [
      ("Do you cover all of Dublin?", "Yes — Dublin city and all of County Dublin, north and south, from Balbriggan and Skerries down to Dalkey, Rathfarnham and Tallaght, and out to Lucan and Blanchardstown."),
      ("Can you work on period and terraced houses?", "Yes. We regularly work on Victorian and Edwardian homes with natural slate, valley gutters and shared chimney stacks, and we're careful to keep their character."),
    ],
  },
  {
    "slug": "meath", "name": "Meath", "img": "onsite",
    "blurb": "Navan, Ashbourne, Ratoath, Dunboyne, Trim & all of the Royal County.",
    "intro": [
      "Meath combines fast-growing commuter towns with miles of open countryside, and its roofs reflect that. Estates in Ashbourne, Ratoath, Dunboyne, Navan and Enfield were largely built from the late 1990s on, with concrete tiles, uPVC rooflines and dry-verge systems that are now 20+ years old and starting to need attention.",
      "Out in the country — around Trim, Kells, Athboy, Slane and Oldcastle — we work on bungalows, farmhouses and older cottages where natural slate, exposed chimneys and long runs of guttering take the brunt of the weather sweeping across open land. We're on the road in Meath every week.",
    ],
    "towns": ["navan", "ashbourne", "ratoath", "dunboyne", "trim", "kells", "laytown-bettystown"],
    "notes": {
      "roof-repairs": "Across Meath's newer estates we regularly see dry-verge caps blown off, ridge tiles lifting and gutters sagging on houses built in the 2000s. On rural bungalows, wind-driven rain finds its way past slipped slates and worn flashings. We repair both quickly and neatly.",
      "chimney-repairs": "Rural Meath homes often have exposed chimneys that stand well above the roofline and take the full force of the wind. We repoint, re-render and re-flash these stacks, fit cowls to stop down-draught and birds, and rebuild where frost has loosened the brickwork.",
      "flat-roofs": "Single-storey extensions, garages and sunroom roofs are common across Meath's towns and country homes. We replace failed felt with fibreglass (GRP), add rooflights and make sure falls and outlets are right so water clears fast.",
      "new-roofs": "Older farmhouses and bungalows around Trim, Kells and Athboy are often on original slate or early concrete tiles. We strip and re-roof with new membrane, battens and your choice of slate or tile — and we roof new builds and extensions across the county too.",
    },
    "faqs": [
      ("Do you cover rural Meath as well as the towns?", "Yes — from Ashbourne and Dunboyne in the south to Kells, Oldcastle and Nobber in the north, including farms and one-off rural houses."),
      ("Can you fix dry verge on my estate house?", "Yes. Broken and missing dry-verge caps are one of the most common jobs we do in Meath estates — we replace them with a full modern system."),
    ],
  },
  {
    "slug": "louth", "name": "Louth", "img": "natslate",
    "blurb": "Dundalk, Drogheda, Ardee, Carlingford & the Cooley coast.",
    "intro": [
      "Louth is small but its weather is anything but gentle. Homes around Dundalk Bay, Blackrock, Clogherhead, Termonfeckin and the Cooley Peninsula sit right in the path of wind and salt spray off the Irish Sea, which takes a toll on lead flashings, ridge mortar, chimney render and metal fixings.",
      "Inland, the historic towns of Drogheda, Ardee and Dundalk have plenty of older terraced and townhouses with natural slate roofs and tall chimneys, alongside large modern estates on the edges of town. We cover the whole county — coast, town and country.",
    ],
    "towns": ["dundalk", "drogheda", "ardee", "carlingford", "dunleer"],
    "notes": {
      "roof-repairs": "Along the Louth coast, salt-laden wind lifts slates, erodes ridge mortar and corrodes old nail fixings — we often find slates held on by little more than habit. We re-fix with the right fixings and materials for exposed sites so the repair lasts.",
      "chimney-repairs": "Chimneys in Drogheda's and Dundalk's older streets, and on exposed coastal houses around Blackrock and Clogherhead, suffer from cracked render and failing flashing. We repair, re-render and re-lead them and fit caps where flues are no longer used.",
      "flat-roofs": "Coastal sun, wind and rain are tough on felt flat roofs, which blister and split. Fibreglass (GRP) handles the conditions far better. We fit new GRP roofs on extensions, garages and dormers right across Louth.",
      "new-roofs": "When an older Louth roof has had too many patch repairs, a full re-roof with modern membrane, battens and correctly fixed slate or tile is the right investment — especially in exposed locations where wind loading matters.",
    },
    "faqs": [
      ("Do you cover Carlingford and the Cooley Peninsula?", "Yes. We cover all of Louth including Carlingford, Omeath, Greenore and the Cooley Peninsula, as well as Dundalk, Drogheda, Ardee and Dunleer."),
      ("Are coastal roofs different to repair?", "They need more attention to fixings, lead and mortar because of wind and salt. We use the right materials and fixings for exposed sites."),
    ],
  },
  {
    "slug": "wicklow", "name": "Wicklow", "img": "slate",
    "blurb": "Bray, Greystones, Wicklow Town, Arklow, Blessington & the hills.",
    "intro": [
      "Wicklow's roofs face two kinds of weather. On the coast — Bray, Greystones, Kilcoole, Wicklow Town and Arklow — houses take salty easterly winds straight off the sea. Up in the hills around Roundwood, Blessington, Enniskerry and Aughrim, homes get some of the heaviest rainfall on the east coast, plus frost and snow at altitude.",
      "Add in Victorian seaside terraces in Bray and Greystones, granite cottages and farmhouses in the uplands, and modern estates in every town, and Wicklow needs roofers who can handle everything from natural slate and leadwork to fibreglass flat roofs. That's us.",
    ],
    "towns": ["bray", "greystones", "wicklow-town", "arklow", "blessington"],
    "notes": {
      "roof-repairs": "In upland Wicklow, heavy rain and frost find every weak spot — slipped slates, cracked ridges and blocked valleys. On the coast, wind lifts slates and strips mortar. We repair Wicklow roofs with the right fixings and materials for exposed conditions.",
      "chimney-repairs": "Wicklow's older homes — from Bray's seaside terraces to stone cottages in the hills — often have chimneys suffering from cracked render, eroded pointing and failed lead. We repair, repoint, re-render and rebuild them, and fit cowls to cure down-draught on exposed sites.",
      "flat-roofs": "Heavy Wicklow rainfall quickly exposes a tired felt flat roof. We install seamless fibreglass (GRP) roofs on extensions, garages and dormers across the county, with correct falls and outlets so water clears fast.",
      "new-roofs": "For Wicklow homes on aging slate or tile, a full re-roof with breathable membrane, new battens and well-fixed slate or tile gives decades of protection against wind and rain. We also roof new builds and extensions.",
    },
    "faqs": [
      ("Do you cover west Wicklow and the hills?", "Yes — Blessington, Baltinglass, Dunlavin, Roundwood, Enniskerry and the upland areas, as well as all the coastal towns."),
      ("Can you work on old stone or period houses?", "Yes. We work on period terraces, stone cottages and farmhouses with natural slate, traditional chimneys and leadwork."),
    ],
  },
]
CTY = {c["slug"]: c for c in COUNTIES}

ALL_AREAS = ["Dublin", "Meath", "Louth", "Wicklow"]

# ---------------------------------------------------------------- TOWNS
TOWNS = [
  # Dublin
  {"slug":"swords","name":"Swords","county":"dublin","img":"repairs",
   "about":"Swords has grown from a historic village into one of north Dublin's biggest towns, so roofs here range from older homes near the Main Street and castle to the large estates of River Valley, Applewood, Boroimhe and Holywell. We repair concrete tile and slate roofs, renew dry verges and fascia, and replace felt flat roofs on extensions across Swords.",
   "near":["Malahide","Kinsealy","Rivervalley","Brackenstown","Donabate","Rush"]},
  {"slug":"malahide","name":"Malahide","county":"dublin","img":"natslate",
   "about":"Malahide's period houses, seafront homes and leafy estates are exposed to wind and salt air off the estuary and the sea. We look after natural slate roofs, chimney stacks and leadwork on Malahide's older homes, and tile roofs, flat roofs and rooflines on the newer developments around Yellow Walls, Robswall and Broomfield.",
   "near":["Portmarnock","Kinsealy","Swords","Feltrim","Baldoyle"]},
  {"slug":"blanchardstown","name":"Blanchardstown","county":"dublin","img":"progress",
   "about":"Blanchardstown and Dublin 15 are made up largely of estate housing from the 1970s to the 2000s — Castleknock, Clonsilla, Mulhuddart, Ongar and Tyrrelstown. Many of these roofs are now ready for ridge re-bedding, dry-verge replacement, new fascia and gutters, or a full re-roof, and we do all of it.",
   "near":["Castleknock","Clonsilla","Mulhuddart","Ongar","Tyrrelstown","Porterstown"]},
  {"slug":"lucan","name":"Lucan","county":"dublin","img":"felt",
   "about":"From the old village by the Liffey to large estates in Adamstown, Griffeen and Esker, Lucan homes need everything from slate and chimney repairs to tile re-roofs and new GRP flat roofs on kitchen extensions. We're regularly working in Lucan and the neighbouring Dublin 22 areas.",
   "near":["Adamstown","Palmerstown","Ballyfermot","Clondalkin","Esker","Griffeen"]},
  {"slug":"tallaght","name":"Tallaght","county":"dublin","img":"repairs",
   "about":"Tallaght's estates — Firhouse, Kilnamanagh, Old Bawn, Jobstown, Knocklyon and more — were mostly built in the 1970s and 80s, and many still have their original concrete tiles and felt. We carry out roof repairs, ridge and verge work, chimney repairs and full re-roofs throughout Tallaght and Dublin 24.",
   "near":["Firhouse","Knocklyon","Templeogue","Kilnamanagh","Citywest","Saggart"]},
  {"slug":"clondalkin","name":"Clondalkin","county":"dublin","img":"onsite",
   "about":"Clondalkin combines its old village core with large estates around Neilstown, Rowlagh, Bawnogue and Moorfield. We fix leaking roofs, slipped tiles and storm damage, repoint and repair chimneys, and replace failing flat roofs on extensions all over Dublin 22.",
   "near":["Lucan","Ballyfermot","Bluebell","Newcastle","Rathcoole","Saggart"]},
  {"slug":"dun-laoghaire","name":"Dún Laoghaire","county":"dublin","img":"natslate",
   "about":"Dún Laoghaire's Victorian terraces, Georgian squares and seafront homes sit right on the coast, so natural slate, ornate chimney stacks and lead valleys take a beating from salt and wind. We repair and restore period roofs here with care, alongside modern homes in Monkstown, Glenageary and Sallynoggin.",
   "near":["Monkstown","Dalkey","Glenageary","Sandycove","Blackrock","Killiney"]},
  {"slug":"howth","name":"Howth","county":"dublin","img":"chimney",
   "about":"Few places in Dublin are as exposed as Howth Head. Homes in Howth, Sutton and Baldoyle face strong winds and sea spray that lift slates, crack render and split lead flashing. We carry out storm repairs, chimney work and re-roofs built to stand up to the conditions on the peninsula.",
   "near":["Sutton","Baldoyle","Bayside","Raheny","Portmarnock","Clontarf"]},
  {"slug":"rathfarnham","name":"Rathfarnham","county":"dublin","img":"slate",
   "about":"Rathfarnham, Terenure, Templeogue and Ballyboden mix 1930s–60s family homes with later estates — many with tired roofs, original chimneys and older flat-roofed extensions. We repair, re-roof and restore roofs and chimneys across Dublin 14 and 16.",
   "near":["Terenure","Templeogue","Ballyboden","Churchtown","Knocklyon","Dundrum"]},
  {"slug":"balbriggan","name":"Balbriggan","county":"dublin","img":"reroof",
   "about":"At the northern tip of County Dublin, Balbriggan and nearby Skerries and Lusk have coastal homes and large modern estates. We fix storm damage, renew ridges and verges, replace fascia, soffit and gutters, and install new roofs and flat roofs across north Fingal.",
   "near":["Skerries","Lusk","Rush","Gormanston","Naul","Stamullen"]},
  # Meath
  {"slug":"navan","name":"Navan","county":"meath","img":"onsite",
   "about":"As Meath's county town, Navan has everything from older town-centre houses with slate roofs and chimneys to the big estates of Johnstown, Blackcastle and Kilcarn. We're in Navan regularly for roof repairs, chimney work, re-roofs and fascia and gutter replacement.",
   "near":["Johnstown","Kentstown","Bohermeen","Wilkinstown","Robinstown","Beauparc"]},
  {"slug":"ashbourne","name":"Ashbourne","county":"meath","img":"felt",
   "about":"Ashbourne's estates — Killegland, Bourne View, Milltown and Archerstown among them — were mostly built from the late 1990s. Their roofs are now at the age for dry-verge replacement, ridge repairs, new gutters and flat-roof extension upgrades, and we take care of all of it.",
   "near":["Ratoath","Kilbride","Rathfeigh","Donaghmore","The Ward","Garristown"]},
  {"slug":"ratoath","name":"Ratoath","county":"meath","img":"repairs",
   "about":"Ratoath has grown quickly into a busy commuter town with modern estates and plenty of one-off rural homes around it. We repair storm damage and leaks, replace dry verges and ridge tiles, and build fibreglass flat roofs on extensions throughout Ratoath and surrounding townlands.",
   "near":["Ashbourne","Curragha","Kilbride","Dunshaughlin","Fairyhouse","Rathbeggan"]},
  {"slug":"dunboyne","name":"Dunboyne","county":"meath","img":"progress",
   "about":"Right on the Dublin border, Dunboyne and Clonee mix older homes with large modern estates. We repair and re-roof houses, fix chimneys, renew fascia and soffit, and install GRP flat roofs across Dunboyne, Clonee and Pace.",
   "near":["Clonee","Pace","Kilbride","Batterstown","Dunshaughlin","Mulhuddart"]},
  {"slug":"trim","name":"Trim","county":"meath","img":"natslate",
   "about":"Trim's heritage town centre has older slate-roofed houses and chimneys that need traditional skills, while the surrounding countryside is full of bungalows and farmhouses exposed to the weather. We repair, rebuild and re-roof right across the Trim area.",
   "near":["Summerhill","Longwood","Rathmolyon","Kildalkey","Dangan","Laracor"]},
  {"slug":"kells","name":"Kells","county":"meath","img":"chimney",
   "about":"In north Meath, Kells and the surrounding countryside have many rural homes with exposed chimneys and slate or tile roofs that take a lot of wind and rain. We repair chimneys, fix leaks, renew gutters and carry out full re-roofs throughout the Kells area.",
   "near":["Carlanstown","Moynalty","Crossakiel","Ballinlough","Oldcastle","Athboy"]},
  {"slug":"laytown-bettystown","name":"Laytown & Bettystown","county":"meath","img":"reroof",
   "about":"Meath's coastline — Laytown, Bettystown, Mornington and Julianstown — is fully exposed to wind and salt off the Irish Sea. We fix storm damage, re-fix slates and ridges with the right fixings, renew lead and replace tired rooflines on coastal homes here.",
   "near":["Mornington","Julianstown","Donacarney","Gormanston","Stamullen","Duleek"]},
  # Louth
  {"slug":"dundalk","name":"Dundalk","county":"louth","img":"onsite",
   "about":"Dundalk has a big mix of housing — period townhouses and terraces near the centre, long-established estates, and newer developments on every side of town — plus coastal homes out at Blackrock. We carry out roof repairs, chimney repairs, re-roofs and flat roofs throughout Dundalk.",
   "near":["Blackrock","Haggardstown","Knockbridge","Inniskeen","Kilcurry","Ravensdale"]},
  {"slug":"drogheda","name":"Drogheda","county":"louth","img":"natslate",
   "about":"Drogheda's historic streets are full of older houses with natural slate and tall chimneys, while the town has spread into large estates north and south of the Boyne. We repair and restore period roofs, repoint and rebuild chimneys, and re-roof estate homes all over Drogheda.",
   "near":["Termonfeckin","Baltray","Tullyallen","Mell","Julianstown","Clogherhead"]},
  {"slug":"ardee","name":"Ardee","county":"louth","img":"repairs",
   "about":"In mid-Louth, Ardee and the surrounding farmland have a mix of town houses, bungalows and farmhouses. We repair leaks and storm damage, renew chimneys and leadwork, replace gutters and fascia and carry out full re-roofs in the Ardee area.",
   "near":["Collon","Tallanstown","Castlebellingham","Dromiskin","Dunleer","Louth Village"]},
  {"slug":"carlingford","name":"Carlingford","county":"louth","img":"chimney",
   "about":"Carlingford and the Cooley Peninsula sit between mountain and sea — beautiful, but tough on roofs. Medieval-town stone buildings, holiday homes and farmhouses all face strong wind and rain. We repair slate roofs, chimneys and leadwork and re-roof exposed homes right around Cooley.",
   "near":["Omeath","Greenore","Grange","Riverstown","Ravensdale","Jenkinstown"]},
  {"slug":"dunleer","name":"Dunleer","county":"louth","img":"reroof",
   "about":"Between Drogheda and Dundalk, Dunleer and the nearby coastal villages of Clogherhead and Annagassan have homes exposed to wind off the sea. We fix storm damage, renew ridge tiles and lead, and install new roofs and flat roofs around the area.",
   "near":["Clogherhead","Annagassan","Togher","Collon","Castlebellingham","Termonfeckin"]},
  # Wicklow
  {"slug":"bray","name":"Bray","county":"wicklow","img":"natslate",
   "about":"Bray's Victorian seafront terraces and townhouses have natural slate roofs, ornate chimneys and lead valleys that take constant wind and salt off the sea, while its estates have their own tile and flat-roof needs. We repair and restore roofs and chimneys throughout Bray, Shankill and Enniskerry.",
   "near":["Shankill","Enniskerry","Kilmacanogue","Old Connaught","Fassaroe","Greystones"]},
  {"slug":"greystones","name":"Greystones","county":"wicklow","img":"slate",
   "about":"Greystones and Delgany range from period homes near the harbour to newer developments at Charlesland. Coastal weather is hard on slates, ridges and lead, and we carry out repairs, chimney work, re-roofs and flat roofs across Greystones, Delgany and Kilcoole.",
   "near":["Delgany","Kilcoole","Charlesland","Newtownmountkennedy","Kilmacanogue","Bray"]},
  {"slug":"wicklow-town","name":"Wicklow Town","county":"wicklow","img":"chimney",
   "about":"Wicklow Town sits right on the coast with older harbour-side houses and estates spreading out to Rathnew and Ashford. We repair storm-damaged roofs, restore chimneys, renew leadwork and install new roofs and flat roofs throughout the area.",
   "near":["Rathnew","Ashford","Glenealy","Brittas Bay","Rathdrum","Newcastle"]},
  {"slug":"arklow","name":"Arklow","county":"wicklow","img":"reroof",
   "about":"In south Wicklow, Arklow and the surrounding villages face strong winds off the coast. We repair slates and ridges, fix leaks, restore chimneys and replace fascia, soffit and gutters, plus full re-roofs, across Arklow, Aughrim and Avoca.",
   "near":["Aughrim","Avoca","Woodenbridge","Brittas Bay","Ballymoney","Gorey"]},
  {"slug":"blessington","name":"Blessington","county":"wicklow","img":"progress",
   "about":"West Wicklow around Blessington and the lakes is upland country with heavy rain and harder frosts. Roofs, chimneys and gutters here work hard. We repair leaks and storm damage, renew chimneys and re-roof homes in Blessington, Lacken, Valleymount and Baltinglass.",
   "near":["Lacken","Valleymount","Manor Kilbride","Kilbride","Dunlavin","Baltinglass"]},
]
TWN = {t["slug"]: t for t in TOWNS}

HOME_FAQS = [
  ("Do you give free quotes?", "Yes — all quotes are free and there's no call-out charge for a quote. We'll assess the work and give you a clear, honest price."),
  ("Are you insured?", "Yes, we carry public-liability insurance on every job. We're happy to confirm our cover before we start."),
  ("What areas do you cover?", "We cover Dublin, Meath, Louth and Wicklow. Not sure if we reach you? Just ask."),
  ("Do you do emergency repairs?", "Yes. For storm damage, leaks or slipped slates we respond as fast as we can to make your roof safe and watertight."),
  ("Can you repair just my chimney?", "Absolutely — chimney repairs, repointing, rebuilds, caps and flashing are a big part of what we do, with or without roof work."),
  ("How soon can you start?", "It depends on the weather and the size of the job, but we'll always give you a realistic timeframe when we quote. Emergencies are prioritised."),
]
