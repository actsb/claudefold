#!/usr/bin/env python3
"""Publish the Verdict Picks posts and the five static pages to Blogger through the Blogger API v3.

Auth, in order of preference:
  1. Unattended (for the daily Routine): BLOGGER_CLIENT_ID, BLOGGER_CLIENT_SECRET and BLOGGER_REFRESH_TOKEN in the
     environment (stored as environment secrets, never in the repo). The script mints a fresh access token itself.
     One-time setup by the blog owner: Google Cloud Console → new project → APIs & Services → Library → enable
     "Blogger API v3" → OAuth consent screen / Google Auth Platform (External; publishing status "In production",
     otherwise refresh tokens die after 7 days) → Credentials → OAuth client ID, type "Web application", with
     https://developers.google.com/oauthplayground as an authorized redirect URI (a Desktop client is refused by the
     Playground with redirect_uri_mismatch) → copy client ID + secret → https://developers.google.com/oauthplayground
     → gear icon → "Use your own OAuth credentials" → paste them → scope https://www.googleapis.com/auth/blogger →
     Authorize APIs (blog-owner account) → Exchange authorization code for tokens → copy the Refresh token.
     Store the three values as environment secrets of the cloud environment, never in the repo.
  2. Attended: an access token in BLOGGER_TOKEN (or --token-env NAME), minted at https://developers.google.com/oauthplayground
     → scope https://www.googleapis.com/auth/blogger → Authorize APIs → Exchange → Access token (valid ~1 hour).

Usage:
  BLOGGER_TOKEN=ya29... python3 scripts/publish_blogger.py --all           # publish all posts + pages (rarely right: it bumps every date)
  BLOGGER_TOKEN=ya29... python3 scripts/publish_blogger.py --posts-only    # skip the pages
  BLOGGER_TOKEN=ya29... python3 scripts/publish_blogger.py --only earbuds  # one post (key from POSTS)
  BLOGGER_TOKEN=ya29... python3 scripts/publish_blogger.py --draft         # create everything as drafts
  BLOGGER_TOKEN=ya29... python3 scripts/publish_blogger.py --check         # only verify token + blog access
Idempotent: a page or post that already exists on the blog is updated, not duplicated. A post is found by its "url"
(added to its POSTS entry once it is live), then by its title, "slug title" or an earlier title in "aliases".
New posts are created under the short slug title first (Blogger derives the URL from the title at first
publish), then immediately renamed to the full title so the URL stays short.
"""
import os, sys, json, re, base64, subprocess, pathlib, urllib.request, urllib.parse, urllib.error

BLOG_ID = "9072207571822466986"
API = "https://www.googleapis.com/blogger/v3"
POSTS = {
    "robot-vacuums": {
        "dir": "posts/2026-09-best-robot-vacuums",
        "url": "https://acts39.blogspot.com/2026/09/best-robot-vacuums-2026_0205504732.html",
        "title": "Best Robot Vacuums 2026: Buy Now or Wait? Door-Sill Climb, Sofa Height, 3-Year Cost",
        "aliases": ["Best Robot Vacuums of 2026: Every Brand Compared, One Clear Verdict"],
        "slug_title": "Best Robot Vacuums of 2026: Every Brand Compared, One Clear Verdict",   # already live under this title
        "labels": ["Robot Vacuums", "Buying Guide", "Home Cleaning", "For Pet Owners", "Carpet", "Hardwood Floors", "Under $1000", "Roborock", "Dreame", "Roomba", "Smart Home", "Amazon Finds"],
    },
    "earbuds": {
        "dir": "posts/2026-09-best-wireless-earbuds",
        "url": "https://acts39.blogspot.com/2026/09/best-wireless-earbuds-2026.html",
        "title": "Best Wireless Earbuds 2026: Buy Now or Wait? Measured Battery, Fit, Lost-Bud Cost",
        "aliases": ["Best Wireless Earbuds of 2026: AirPods 5 & Pro 3 vs Sony, Bose, Galaxy Buds and Pixel Buds"],   # title before the December 30, 2026 rewrite
        "slug_title": "Best Wireless Earbuds 2026",
        "labels": ["Wireless Earbuds", "Buying Guide", "AirPods", "Sony", "Bose", "Noise Cancelling", "Under $300", "Under $100", "Tech Gifts", "Amazon Finds"],
    },
    "glasses": {
        "dir": "posts/2026-09-best-smart-glasses",
        "url": "https://acts39.blogspot.com/2026/09/best-smart-glasses-2026.html",
        "title": "Best Smart Glasses 2026: Buy Now or Wait for CES? Real Battery, Lens and Case Cost",
        "aliases": ["Best Smart Glasses of 2026: Ray-Ban Meta vs Meta Display, Rokid, Xreal, Even Realities", "Best Smart Glasses of 2026: Meta Ray-Ban Display vs Ray-Ban Meta Gen 2, Rokid, Xreal, Even Realities — and the AI-Glasses Exam Scandal"],   # title it was first published under
        "slug_title": "Best Smart Glasses 2026",
        "labels": ["Smart Glasses", "AI Glasses", "Buying Guide", "Ray-Ban Meta", "XR Glasses", "Wearable Tech", "Premium", "Under $500", "Privacy", "Amazon Finds"],
    },
    "airtag": {
        "dir": "posts/2026-09-apple-airtag-2",
        "url": "https://acts39.blogspot.com/2026/09/apple-airtag-2-review-2026.html",
        "title": "Apple AirTag 2 Review: Is the 4-Pack Worth It for Your iPhone?",
        "aliases": ["Apple AirTag 2: Why Amazon Can't Keep the 4-Pack in Stock (and Whether You Need It)"],   # title it was live under before the Amazon-policy sweep
        "slug_title": "Apple AirTag 2 Review 2026",
        "labels": ["Best Sellers", "Review", "Under $100", "Amazon Finds", "Trackers", "Travel", "Apple", "Tech Gifts", "Find My", "Smart Home"],
    },
    "owala": {
        "dir": "posts/2026-09-owala-freesip",
        "url": "https://acts39.blogspot.com/2026/09/owala-freesip-review-2026.html",
        "title": "Owala FreeSip Review: Why One Lid Made It the Water Bottle to Beat",
        "aliases": ["Owala FreeSip: How a $30 Water Bottle Beat Stanley to #1 on Amazon", "Owala FreeSip Review: How a Water Bottle Beat Stanley to #1 on Amazon"],   # earlier live titles
        "slug_title": "Owala FreeSip Review 2026",
        "labels": ["Best Sellers", "Review", "Under $100", "Amazon Finds", "Water Bottles", "Hydration", "Owala", "Stanley", "Fitness", "Gifts"],
    },
    "bissell": {
        "dir": "posts/2026-09-bissell-little-green",
        "url": "https://acts39.blogspot.com/2026/09/bissell-little-green-review-2026.html",
        "title": "Bissell Little Green 1400B Review: What Fails First, Cost per Tank, Mini vs Classic",
        "aliases": ["Bissell Little Green: The $95 Machine Behind a Million Before-and-After Videos", "Bissell Little Green Review: Behind a Million Before-and-After Videos"],   # title it was first published under
        "slug_title": "Bissell Little Green Review 2026",
        "labels": ["Best Sellers", "Review", "Under $100", "Amazon Finds", "Carpet Cleaners", "For Pet Owners", "Home Cleaning", "Carpet", "Bissell", "Stain Removal"],
    },
    "power-stations": {
        "dir": "posts/2026-09-best-portable-power-stations",
        "url": "https://acts39.blogspot.com/2026/09/best-portable-power-stations-2026.html",
        "title": "Best Portable Power Stations of 2026: Anker SOLIX vs EcoFlow vs Jackery vs Bluetti",
        "aliases": ["Best Portable Power Stations of 2026: Anker SOLIX vs EcoFlow vs Jackery vs Bluetti — Sized for Outages, Camping, CPAP and Home Backup"],   # title it was first published under
        "slug_title": "Best Portable Power Stations 2026",
        "labels": ["Power Stations", "Buying Guide", "Home Backup", "Camping", "Emergency Prep", "Anker SOLIX", "EcoFlow", "Jackery", "Under $500", "Solar", "Amazon Finds"],
    },
    "prime-days": {
        "dir": "posts/2026-09-prime-big-deal-days-2026",
        "url": "https://acts39.blogspot.com/2026/09/prime-big-deal-days-2026.html",
        "title": "Prime Big Deal Days 2026: The 12 Deals Worth Waiting For (and the Price That Makes Each One Real)",
        "slug_title": "Prime Big Deal Days 2026",
        "labels": ["Deals", "Prime Day", "Buying Guide", "Best Sellers", "Robot Vacuums", "Wireless Earbuds", "Power Stations", "Smart Glasses", "Price Tracking", "Amazon Finds"],
    },
    "pets": {
        "dir": "posts/2026-09-best-pet-products-on-amazon",
        "url": "https://acts39.blogspot.com/2026/09/best-pet-products-on-amazon-2026.html",
        "title": "Best Pet Products on Amazon 2026: ChomChom, Neakasa P2 Pro, Litter-Robot 4",
        "slug_title": "Best Pet Products on Amazon 2026",
        "aliases": ["Best Pet Products on Amazon 2026: Pet Hair Roller, Grooming Vacuum, Robot Litter Box (Good, Better, Best)", "The 3 Best Pet Products on Amazon in 2026: a $25 Roller, an $85 Grooming Vacuum and the $699 Robot Litter Box (Good · Better · Best)"],
        "labels": ["Pets", "Pet Products", "Buying Guide", "Best Sellers", "For Pet Owners", "Cat Litter", "Robot Litter Box", "Pet Grooming", "Pet Hair Removal", "Cats", "Dogs", "Under $100", "Amazon Finds"],
    },
    "dogs": {
        "dir": "posts/2026-09-dog-essentials-on-amazon",
        "url": "https://acts39.blogspot.com/2026/09/best-value-dog-essentials-on-amazon-2026.html",
        "title": "Best-Value Dog Essentials 2026: Rabbitgoo Harness, KONG Classic, Earth Rated Bags",
        "aliases": ["Best-Value Dog Essentials on Amazon 2026: No-Pull Harness, KONG Classic, Poop Bags"],   # title it was live under until Dec 13, 2026
        "slug_title": "Best Value Dog Essentials on Amazon 2026",
        "labels": ["Dogs", "Dog Supplies", "Pets", "Pet Products", "Buying Guide", "Best Sellers", "For Pet Owners", "Dog Harness", "Dog Toys", "Poop Bags", "Under $30", "Amazon vs Chewy", "Amazon Finds"],
    },
    "aivideo": {
        "dir": "posts/2026-09-claude-higgsfield-mcp-ai-video",
        "url": "https://acts39.blogspot.com/2026/09/claude-higgsfield-mcp-workflow-2026.html",
        "title": "Claude + Higgsfield MCP: From One Photo to an AI Product Video (2026 Setup, Credits, 13 Uses, US Rules)",
        "slug_title": "Claude Higgsfield MCP Workflow 2026",
        "labels": ["AI Tools", "AI Video", "Higgsfield", "Claude", "Workflow Guide", "Creator Tools", "YouTube", "Small Business", "Buying Guide", "For Creators", "ElevenLabs", "Amazon Finds"],
    },
    "levoit300": {
        "dir": "posts/2026-09-levoit-core-300p-air-purifier",
        "url": "https://acts39.blogspot.com/2026/09/levoit-core-300p-review-2026.html",
        "title": "Levoit Core 300-P Review 2026: Still Worth About $90? The Filter Is the Real Price",
        "aliases": ["Levoit Core 300-P Review 2026: The Under-$100 Air Purifier That Makes the $500 Dyson Pointless"],   # title it was live under before the Amazon-policy sweep
        "slug_title": "Levoit Core 300P Review 2026",
        "labels": ["Air Purifiers", "Home Comfort", "Best Sellers", "Review", "Under $100", "Allergies", "Amazon Finds", "Product of the Day"],
    },
    "bedsure-throw": {
        "dir": "posts/2026-10-bedsure-heated-blanket-throw",
        "url": "https://acts39.blogspot.com/2026/10/bedsure-heated-throw-review-2026.html",
        "title": "Bedsure Heated Throw Review 2026: The Recall Check, Running Cost and Who It Suits",
        "aliases": ["Bedsure Heated Throw Review 2026: Amazon's Best-Selling Electric Blanket, Recall Check Included"],   # title it was live under before the Amazon-policy sweep
        "slug_title": "Bedsure Heated Throw Review 2026",
        "labels": ["Home Comfort", "Best Sellers", "Review", "Under $50", "Gifts", "Amazon Finds", "Product of the Day"],
    },
    "ocedar-mop": {
        "dir": "posts/2026-10-o-cedar-easywring-spin-mop",
        "url": "https://acts39.blogspot.com/2026/10/o-cedar-easywring-spin-mop-review-2026.html",
        "title": "O-Cedar EasyWring Spin Mop Review 2026: Still Worth About $35 With That Handle?",
        "aliases": ["O-Cedar EasyWring Spin Mop Review 2026: 170,000 Reviews and No Refill Pads"],   # title it was live under before the Amazon-policy sweep
        "slug_title": "O-Cedar EasyWring Spin Mop Review 2026",
        "labels": ["Home Cleaning", "Best Sellers", "Review", "Under $50", "Amazon Finds", "Product of the Day"],
    },
    "noco-gb40": {
        "dir": "posts/2026-09-noco-boost-plus-gb40-jump-starter",
        "url": "https://acts39.blogspot.com/2026/10/noco-gb40-jump-starter-review-2026.html",
        "title": "NOCO GB40 Review (2026): What Fails First, the Charge Habit, GB40 vs GBX45 vs GB50",
        "aliases": ["NOCO GB40 Review 2026: The Glovebox Jump Starter With 110,000+ Amazon Ratings", "NOCO GB40 Review 2026: Is the Glovebox Jump Starter Still Worth About $90?"],   # retitled on the 2026-12-21 improve day   # title it was live under before the Amazon-policy sweep
        "slug_title": "NOCO GB40 Jump Starter Review 2026",
        "labels": ["Car", "Tools", "Best Sellers", "Review", "Under $150", "Amazon Finds", "Product of the Day"],
    },
    "beckham-pillows": {
        "dir": "posts/2026-10-beckham-hotel-collection-pillows",
        "url": "https://acts39.blogspot.com/2026/10/beckham-hotel-pillows-review-2026.html",
        "title": "Beckham Hotel Pillows Review (2026): Do They Go Flat? 3-Year Cost vs Coop, Target",
        "aliases": ["Beckham Hotel Collection Pillows Review 2026: Amazon's #1 Pillow, Honestly", "Beckham Hotel Collection Pillows Review 2026: Plush, Cheap, Not Forever"],   # title it was live under before the Amazon-policy sweep
        "slug_title": "Beckham Hotel Pillows Review 2026",
        "labels": ["Sleep", "Bedding", "Best Sellers", "Review", "Under $50", "Amazon Finds", "Product of the Day"],
    },
    "bidets2026": {
        "dir": "posts/2026-10-best-bidet-2026",
        "url": "https://acts39.blogspot.com/2026/10/best-bidet-2026.html",
        "title": "Best Bidet 2026: LUXE NEO 185 vs TUSHY vs KOHLER, 3-Year Cost and What Leaks First",
        "aliases": ["Best Bidet of 2026: The $50 Attachment Owners Recommend (vs KOHLER PureWash, TUSHY, TOTO)"],   # live title until December 23, 2026
        "slug_title": "Best Bidet 2026",
        "labels": ["Bathroom", "Bidets", "Buying Guide", "Best Sellers", "Under $50", "Amazon Finds"],
    },
    "instant-pot-duo": {
        "dir": "posts/2026-10-instant-pot-duo-6-quart",
        "url": "https://acts39.blogspot.com/2026/10/instant-pot-duo-6-quart-review-2026.html",
        "title": "Instant Pot Duo 6-Quart Review 2026: Real Cook Times, What Fails First, Duo vs Rio",
        "aliases": ["Instant Pot Duo 6-Quart Review 2026: Is the Classic Pressure Cooker Still Worth It?"],   # live title until December 24, 2026
        "slug_title": "Instant Pot Duo 6 Quart Review 2026",
        "labels": ["Kitchen", "Best Sellers", "Review", "Under $100", "Amazon Finds", "Product of the Day"],
    },
    "thanksgiving-hosting": {
        "dir": "posts/2026-10-thanksgiving-hosting",
        "url": "https://acts39.blogspot.com/2026/10/thanksgiving-hosting-essentials.html",
        "title": "Thanksgiving Hosting Essentials 2026: The Kitchen Tools Worth Buying (and What to Skip)",
        "slug_title": "Thanksgiving Hosting Essentials",
        "labels": ["Kitchen", "Thanksgiving", "Hosting", "Buying Guide", "Amazon Finds"],
    },
    "redtiger-f7np": {
        "dir": "posts/2026-10-redtiger-f7np-dash-cam",
        "url": "https://acts39.blogspot.com/2026/10/redtiger-f7np-dash-cam-review-2026.html",
        "title": "REDTIGER F7NP Review (2026): How Fast It Erases a Crash, 3-Year Cost, vs Viofo",
        "aliases": ["REDTIGER F7NP Dash Cam Review 2026: Is a 4K Front-and-Rear Cam Worth It?"],
        "slug_title": "REDTIGER F7NP Dash Cam Review 2026",
        "labels": ["Car", "Tech", "Best Sellers", "Review", "Under $150", "Amazon Finds", "Product of the Day"],
    },
    "black-friday-home-kitchen": {
        "dir": "posts/2026-10-black-friday-home-kitchen",
        "url": "https://acts39.blogspot.com/2026/10/black-friday-home-and-kitchen-deals.html",
        "title": "Black Friday Home and Kitchen Deals 2026: What's Worth Buying and the Price to Wait For",
        "slug_title": "Black Friday Home and Kitchen Deals",
        "labels": ["Deals", "Black Friday", "Kitchen", "Home Cleaning", "Buying Guide", "Amazon Finds"],
    },
    "gifts-car-lovers": {
        "dir": "posts/2026-10-gifts-car-lovers",
        "url": "https://acts39.blogspot.com/2026/10/gifts-for-car-lovers.html",
        "title": "Gifts for Car Lovers 2026: Useful Picks From Under $25 to $150",
        "slug_title": "Gifts for Car Lovers",
        "labels": ["Car", "Gifts", "Gift Guide", "Buying Guide", "Amazon Finds"],
    },
    "rubbermaid-brilliance": {
        "dir": "posts/2026-10-rubbermaid-brilliance-food-storage",
        "url": "https://acts39.blogspot.com/2026/10/rubbermaid-brilliance-review-2026.html",
        "title": "Rubbermaid Brilliance Review (2026): Two 10-Piece Sets, When They Crack, 3-Year Cost",
        "aliases": ["Rubbermaid Brilliance Review 2026: Are the Leak-Proof Containers Really Leak-Proof?"],
        "slug_title": "Rubbermaid Brilliance Review 2026",
        "labels": ["Kitchen", "Storage", "Best Sellers", "Review", "Under $50", "Amazon Finds", "Product of the Day"],
    },
    "black-friday-tech-car": {
        "dir": "posts/2026-10-black-friday-tech-car",
        "url": "https://acts39.blogspot.com/2026/10/black-friday-tech-and-car-deals.html",
        "title": "Black Friday Tech and Car Deals 2026: The Ones Worth Waiting For",
        "slug_title": "Black Friday Tech and Car Deals",
        "labels": ["Deals", "Black Friday", "Car", "Wireless Earbuds", "Power Stations", "Buying Guide", "Amazon Finds"],
    },
    "dreo-heater": {
        "dir": "posts/2026-10-dreo-space-heater",
        "url": "https://acts39.blogspot.com/2026/10/dreo-space-heater-review-2026.html",
        "title": "Dreo Atom One Review 2026 (DR-HSH004): Great Up Close, Weak on Rooms, Recall Check",
        "aliases": ["Dreo Space Heater Review 2026: How It Compares With Dyson and Vornado"],
        "slug_title": "Dreo Space Heater Review 2026",
        "labels": ["Home Comfort", "Best Sellers", "Review", "Under $100", "Amazon Finds", "Product of the Day"],
    },
    "gifts-under-50": {
        "dir": "posts/2026-10-gifts-under-50",
        "url": "https://acts39.blogspot.com/2026/10/gifts-under-50.html",
        "title": "Gifts Under $50 for 2026: Useful Picks People Actually Keep",
        "slug_title": "Gifts Under 50",
        "labels": ["Gifts", "Gift Guide", "Under $50", "Buying Guide", "Amazon Finds"],
    },
    "furhaven-bed": {
        "dir": "posts/2026-10-furhaven-orthopedic-dog-bed",
        "url": "https://acts39.blogspot.com/2026/10/furhaven-orthopedic-dog-bed-review-2026.html",
        "title": "Furhaven Orthopedic Dog Bed Review 2026: How Close Does It Come to a Big Barker?",
        "slug_title": "Furhaven Orthopedic Dog Bed Review 2026",
        "labels": ["Pets", "Dog Supplies", "Best Sellers", "Review", "Under $60", "For Pet Owners", "Amazon Finds", "Product of the Day"],
    },
    "instant-pot-models": {
        "dir": "posts/2026-10-instant-pot-duo-vs-duo-plus-vs-rio",
        "url": "https://acts39.blogspot.com/2026/10/instant-pot-duo-vs-duo-plus-vs-rio-2026.html",
        "title": "Instant Pot Duo vs Duo Plus vs Rio 2026: Which 6-Quart Model Should You Buy?",
        "slug_title": "Instant Pot Duo vs Duo Plus vs Rio 2026",
        "labels": ["Kitchen", "Instant Pot", "Comparison", "Buying Guide", "Under $150", "Amazon Finds"],
    },
    "meat-thermometer": {
        "dir": "posts/2026-10-meat-thermometer",
        "url": "https://acts39.blogspot.com/2026/10/thermopop-2-vs-thermapen-one-vs.html",
        "title": "ThermoPop 2 vs Thermapen ONE vs ThermoPro 2026: Which Instant-Read Thermometer Is Worth It?",
        "slug_title": "ThermoPop 2 vs Thermapen ONE vs ThermoPro 2026",
        "labels": ["Kitchen", "Thanksgiving", "Buying Guide", "Under $100", "Amazon Finds"],
    },
    "tire-inflator": {
        "dir": "posts/2026-10-tire-inflator",
        "url": "https://acts39.blogspot.com/2026/10/best-portable-tire-inflator-2026.html",
        "title": "Best Portable Tire Inflator 2026: Which Cordless Pump Is Worth It?",
        "slug_title": "Best Portable Tire Inflator 2026",
        "labels": ["Car", "Tools", "Buying Guide", "Under $100", "Amazon Finds"],
    },
    "winter-car-kit": {
        "dir": "posts/2026-10-winter-car-kit",
        "url": "https://acts39.blogspot.com/2026/10/winter-car-emergency-kit.html",
        "title": "Winter Car Emergency Kit 2026: What to Keep in the Trunk (and What's Overkill)",
        "slug_title": "Winter Car Emergency Kit",
        "labels": ["Car", "Winter", "Emergency Prep", "Buying Guide", "Amazon Finds"],
    },
    "jump-starter-sizes": {
        "dir": "posts/2026-10-noco-gb40-vs-gb50-vs-gooloo",
        "url": "https://acts39.blogspot.com/2026/10/noco-gb40-vs-gb50-2026.html",
        "title": "NOCO GB40 vs GB50 vs GB70 vs GOOLOO (2026): Which Jump Starter Size for Your Engine",
        "aliases": ["NOCO GB40 vs GB50 vs GOOLOO 2026: Which Jump Starter Size Does Your Engine Need?"],   # title before the model-number retitle (2026-12-05)
        "slug_title": "NOCO GB40 vs GB50 2026",
        "labels": ["Car", "Jump Starters", "Comparison", "Buying Guide", "Under $150", "Amazon Finds"],
    },
    "smart-tv-privacy": {
        "dir": "posts/2026-11-tvs-with-the-fewest-ai-features",
        "url": "https://acts39.blogspot.com/2026/11/tvs-with-fewest-ai-features-2026.html",
        "title": "TVs With the Fewest AI Features 2026: Samsung vs LG vs TCL vs Roku vs Sony, and Where Each Tracking Switch Is",
        "slug_title": "TVs With the Fewest AI Features 2026",
        "labels": ["TVs", "Privacy", "Smart Home", "Comparison", "Black Friday", "Amazon Finds"],
    },
    "heated-blanket-recalls": {
        "dir": "posts/2026-11-heated-blanket-recalls-2026",
        "url": "https://acts39.blogspot.com/2026/11/heated-blanket-recalls-2026.html",
        "title": "Heated Blanket Recalls 2026: Check Your Model, Then What to Buy Instead",
        "slug_title": "Heated Blanket Recalls 2026",
        "labels": ["Home Comfort", "Heated Blankets", "Recalls", "Safety", "Buying Guide", "Amazon Finds"],
    },
    "smart-speakers-alexa-plus": {
        "dir": "posts/2026-11-smart-speakers-alexa-plus-cost-and-alternatives",
        "url": "https://acts39.blogspot.com/2026/11/echo-vs-homepod-vs-nest-vs-sonos-2026.html",
        "title": "Alexa+ Costs $719.64 Over 3 Years Without Prime: Echo vs HomePod mini 2 vs Sonos Era 100 SL",
        "aliases": ["Echo vs HomePod vs Nest vs Sonos 2026: What Alexa+ Costs, What Each Speaker Records, and Which to Buy"],   # title before the model-number retitle (2026-12-05)
        "slug_title": "Echo vs HomePod vs Nest vs Sonos 2026",
        "labels": ["Smart Speakers", "Alexa", "Privacy", "Smart Home", "Comparison", "Amazon Finds"],
    },
    "heating-cost-per-night": {
        "dir": "posts/2026-11-heated-pad-vs-electric-blanket-vs-space-heater-cost",
        "url": "https://acts39.blogspot.com/2026/11/heated-mattress-pad-vs-electric-blanket.html",
        "title": "Heated Mattress Pad vs Electric Blanket vs Space Heater 2026: Cost per Night at Your Electricity Price",
        "slug_title": "Heated Mattress Pad vs Electric Blanket vs Space Heater 2026",
        "labels": ["Home Comfort", "Space Heaters", "Heated Blankets", "Running Cost", "Comparison", "Amazon Finds"],
    },
    "doorbell-no-subscription": {
        "dir": "posts/2026-11-video-doorbells-without-a-subscription",
        "url": "https://acts39.blogspot.com/2026/11/video-doorbells-without-subscription.html",
        "title": "eufy E340 vs Ring 3-Year Cost: Video Doorbells Without a Subscription (2026)",
        "aliases": ["Video Doorbells Without a Subscription 2026: Ring vs eufy vs Aqara vs Reolink, and the 3-Year Cost"],   # title before the model-number retitle (2026-12-05)
        "slug_title": "Video Doorbells Without a Subscription 2026",
        "labels": ["Video Doorbells", "Smart Home", "Privacy", "Running Cost", "Comparison", "Amazon Finds"],
    },
    "kindle-models": {
        "dir": "posts/2026-11-kindle-vs-paperwhite-vs-colorsoft-vs-kobo",
        "url": "https://acts39.blogspot.com/2026/11/kindle-vs-paperwhite-vs-colorsoft-vs.html",
        "title": "Kindle vs Paperwhite vs Colorsoft vs Kobo 2026: Which E-Reader, and What the AI Features Do",
        "slug_title": "Kindle vs Paperwhite vs Colorsoft vs Kobo 2026",
        "labels": ["E-Readers", "Kindle", "Gift Ideas", "Comparison", "Black Friday", "Amazon Finds"],
    },
    "black-friday-vs-cyber-monday": {
        "dir": "posts/2026-11-black-friday-vs-cyber-monday-2026-which-day",
        "url": "https://acts39.blogspot.com/2026/11/black-friday-vs-cyber-monday-2026.html",
        "title": "Black Friday vs Cyber Monday 2026: Which Day to Buy Vacuums, Kitchen Appliances and Pet Supplies",
        "slug_title": "Black Friday vs Cyber Monday 2026",
        "labels": ["Black Friday", "Cyber Monday", "Deals", "Price Check", "Buying Guide", "Amazon Finds"],
    },
    "phone-ai-bundle-deals": {
        "dir": "posts/2026-11-pixel-galaxy-black-friday-ai-subscription-bundles",
        "url": "https://acts39.blogspot.com/2026/11/pixel-vs-galaxy-black-friday-ai-bundles.html",
        "title": "Pixel vs Galaxy Black Friday 2026: What the Included Google AI Pro Is Really Worth (and When to Skip It)",
        "slug_title": "Pixel vs Galaxy Black Friday AI Bundles 2026",
        "labels": ["Phones", "Black Friday", "AI", "Price Check", "Comparison", "Amazon Finds"],
    },
    "fake-deal-check": {
        "dir": "posts/2026-11-how-to-tell-if-a-black-friday-deal-is-real",
        "url": "https://acts39.blogspot.com/2026/11/is-that-black-friday-deal-real-2026.html",
        "title": "Is That Black Friday Deal Real? How to Check a Sale Price in 2026 (With Our Price Lines)",
        "slug_title": "Is That Black Friday Deal Real 2026",
        "labels": ["Black Friday", "Deals", "Price Check", "Save Money", "How To", "Amazon Finds"],
    },
    "robot-vacuums-no-camera": {
        "dir": "posts/2026-11-robot-vacuums-without-a-camera",
        "url": "https://acts39.blogspot.com/2026/11/robot-vacuums-without-camera-2026.html",
        "title": "Robot Vacuums Without a Camera (2026): Roborock Q10 S5+ vs Q7 M5+ vs Tapo RV30 Max Plus",
        "aliases": ["Robot Vacuums Without a Camera 2026: LiDAR Models That Don't Film Your Home (and What You Give Up)"],   # title before the model-number retitle (2026-12-05)
        "slug_title": "Robot Vacuums Without a Camera 2026",
        "labels": ["Robot Vacuums", "Privacy", "Smart Home", "Comparison", "Buying Guide", "Amazon Finds"],
    },
    "hand-warmer-recalls": {
        "dir": "posts/2026-11-rechargeable-hand-warmer-recalls-2026",
        "url": "https://acts39.blogspot.com/2026/11/rechargeable-hand-warmer-recalls-2026.html",
        "title": "Rechargeable Hand Warmers: 1.58 Million Recalled in 2026. 8 Model Numbers to Check Before You Charge One",
        "slug_title": "Rechargeable Hand Warmer Recalls 2026",
        "labels": ["Winter", "Hand Warmers", "Recalls", "Safety", "Buying Guide", "Amazon Finds"],
    },
    "kitchenaid-mixers": {
        "dir": "posts/2026-11-kitchenaid-classic-vs-artisan-vs-artisan-mini",
        "url": "https://acts39.blogspot.com/2026/11/kitchenaid-classic-vs-artisan-vs-mini.html",
        "title": "KitchenAid Classic K45SS vs Artisan KSM150 vs Mini (2026): Real Bowl Size",
        "aliases": ["KitchenAid Classic vs Artisan vs Artisan Mini 2026: Which Stand Mixer, and the Price to Wait For"],   # title before the model-number retitle (2026-12-05)
        "slug_title": "KitchenAid Classic vs Artisan vs Mini 2026",
        "labels": ["Kitchen", "Stand Mixers", "Comparison", "Price Check", "Buying Guide", "Amazon Finds"],
    },
    "black-friday-2026-best-sellers": {
        "dir": "posts/2026-11-black-friday-2026-best-sellers",
        "title": "Black Friday 2026 Best Sellers: The Deals People Are Actually Buying",
        "slug_title": "Black Friday 2026 Best Sellers",
        "labels": ["Black Friday", "Deals", "Best Sellers", "Gifts", "Buying Guide", "Amazon Finds"],
    },
    "ninja-creami-models": {
        "dir": "posts/2026-11-ninja-creami-vs-deluxe-vs-swirl",
        "url": "https://acts39.blogspot.com/2026/11/ninja-creami-vs-deluxe-vs-swirl-2026.html",
        "title": "Ninja CREAMi NC301 vs NC601 XL vs NC701 Swirl (2026): The Pints Don't Fit",
        "aliases": ["Ninja CREAMi vs CREAMi Deluxe vs Swirl 2026: Which One, and the Price Worth Paying"],   # title before the model-number retitle (2026-12-05)
        "slug_title": "Ninja CREAMi vs Deluxe vs Swirl 2026",
        "labels": ["Kitchen", "Ninja", "Comparison", "Price Check", "Gift Ideas", "Amazon Finds"],
    },
    "humidifier-distilled-water-cost": {
        "dir": "posts/2026-12-humidifier-distilled-water-monthly-cost",
        "url": "https://acts39.blogspot.com/2026/12/humidifier-distilled-water-cost-2026.html",
        "title": "Humidifier Distilled Water Cost (2026): $26 to $130 a Month for a 6-Liter Ultrasonic",
        "aliases": ["\"Use Distilled Water,\" Says the EPA: That's $26 to $130 a Month for One Popular 6-Liter Humidifier"],   # title before the model-number retitle (2026-12-05)
        "slug_title": "Humidifier Distilled Water Cost 2026",
        "labels": ["Winter", "Humidifiers", "Running Cost", "Home Comfort", "Buying Guide", "Amazon Finds"],
    },
    "sad-lamps-10000-lux": {
        "dir": "posts/2026-12-sad-lamp-10000-lux-distance",
        "url": "https://acts39.blogspot.com/2026/12/10000-lux-sad-lamps-2026.html",
        "title": "10,000 Lux SAD Lamps: Only 7 of 24 Reached It at the Maker's Distance (2019 Lab Test)",
        "aliases": ["\"10,000 Lux\" SAD Lamps: In a 24-Device Test, Only 7 Light Boxes Hit It at the Maker's Own Distance"],   # title before the model-number retitle (2026-12-05)
        "slug_title": "10,000 Lux SAD Lamps 2026",
        "labels": ["Winter", "Light Therapy", "Health", "Comparison", "Buying Guide", "Amazon Finds"],
    },
    "spot-cleaner-vs": {
        "dir": "posts/2026-12-bissell-little-green-vs-hoover-cleanslate-vs-spotclean-pro",
        "url": "https://acts39.blogspot.com/2026/12/little-green-vs-cleanslate-vs-spotclean.html",
        "title": "Bissell Little Green vs Hoover CleanSlate vs SpotClean Pro 2026: Which Spot Cleaner for Pet Accidents?",
        "slug_title": "Little Green vs CleanSlate vs SpotClean Pro 2026",
        "labels": ["Cleaning", "Carpet Cleaners", "Pets", "Comparison", "Buying Guide", "Amazon Finds"],
    },
    "power-bank-recalls-flying": {
        "dir": "posts/2026-12-power-bank-recalls-airline-rules-2026",
        "url": "https://acts39.blogspot.com/2026/12/power-bank-recalls-and-airline-rules.html",
        "title": "Is Your Power Bank Recalled or Banned on Your Flight? 2026 CPSC Recalls, Airline Limits and the Safer Picks",
        "slug_title": "Power Bank Recalls and Airline Rules 2026",
        "labels": ["Tech", "Power Banks", "Recalls", "Travel", "Safety", "Amazon Finds"],
    },
    "dog-food-price-per-pound": {
        "dir": "posts/2026-12-dog-food-price-per-pound-chewy-walmart-target-costco",
        "url": "https://acts39.blogspot.com/2026/12/dog-food-price-per-pound-2026.html",
        "title": "Dog Food Price per Pound 2026: Pro Plan vs Blue Buffalo vs Kirkland, $202 to $540 a Year",
        "slug_title": "Dog Food Price per Pound 2026",
        "labels": ["Pets", "Dog Food", "Price Check", "Comparison", "Save Money", "Amazon Finds"],
    },
    "winter-wiper-blades": {
        "dir": "posts/2026-12-winter-wiper-blades-how-long-they-last",
        "url": "https://acts39.blogspot.com/2026/12/winter-wiper-blades-2026.html",
        "title": "Winter Wiper Blades 2026: Bosch ICON vs Rain-X vs PIAA, Cost per Year",
        "slug_title": "Winter Wiper Blades 2026",
        "labels": ["Car", "Wiper Blades", "Winter", "Running Cost", "Comparison", "Amazon Finds"],
    },
    "car-battery-costco-walmart": {
        "dir": "posts/2026-12-car-battery-costco-vs-walmart-vs-sams-club",
        "url": "https://acts39.blogspot.com/2026/12/costco-vs-walmart-car-battery-2026.html",
        "title": "Costco vs Walmart vs Sam's Club Car Batteries 2026: Price per Month of Free Replacement",
        "slug_title": "Costco vs Walmart Car Battery 2026",
        "labels": ["Car", "Car Batteries", "Comparison", "Save Money", "Winter", "Amazon Finds"],
    },
    "air-fryer-recalls-2026": {
        "dir": "posts/2026-12-air-fryer-recalls-2026",
        "url": "https://acts39.blogspot.com/2026/12/air-fryer-recalls-2026.html",
        "title": "Is My Air Fryer Recalled? 2026 Model List: Cosori, Gourmia, Insignia, PowerXL, Ninja",
        "slug_title": "Air Fryer Recalls 2026",
        "labels": ["Kitchen", "Air Fryers", "Recalls", "Safety", "Buying Guide", "Amazon Finds"],
    },
    "litter-box-3-year-cost": {
        "dir": "posts/2027-01-litter-robot-4-vs-petkit-3-year-cost",
        "url": "https://acts39.blogspot.com/2027/01/litter-robot-4-vs-petkit-3-year-cost.html",
        "title": "Litter-Robot 4 vs PETKIT PuraMax 2 vs Purobot Max 3 (2027): The Real 3-Year Cost",
        "slug_title": "Litter-Robot 4 vs PETKIT 3-Year Cost 2027",
        "labels": ["Pets", "Cats", "Litter Boxes", "Comparison", "Running Cost", "Amazon Finds"],
    },
    "new-year-sales-2027": {
        "dir": "posts/2027-01-new-year-sales-2027-best-sellers",
        "title": "New Year Sales 2027: 6 Best Sellers vs Their Black Friday Prices (Buy 2, Wait on 4)",
        "slug_title": "New Year Sales 2027 Best Sellers",
        "labels": ["Deals", "Best Sellers", "Buying Guide", "Home", "Amazon Finds"],
    },
}
PAGES = [
    ("About Verdict Picks", "brand/pages/about.html"),
    ("How We Rank Products", "brand/pages/how-we-rank.html"),
    ("Affiliate Disclosure", "brand/pages/affiliate-disclosure.html"),
    ("Privacy & Cookie Policy", "brand/pages/privacy-policy.html"),
    ("Contact Us", "brand/pages/contact.html"),
    ("Follow Verdict Picks", "brand/pages/follow.html"),
    ("Recall Check", "brand/pages/recall-check.html"),   # generated weekly by scripts/recall_check.py; publish with --page "Recall Check"
    ("Verdict Picks Toon", "brand/pages/toon.html"),   # generated by scripts/toon_page.py; publish with --page "Verdict Picks Toon"
    # category hub pages — short titles so they read as nav tabs in the Pages gadget
    ("Robot Vacuums", "brand/pages/hub-robot-vacuums.html"),
    ("Wireless Earbuds", "brand/pages/hub-wireless-earbuds.html"),
    ("Smart Glasses", "brand/pages/hub-smart-glasses.html"),
    ("Power Stations", "brand/pages/hub-power-stations.html"),
    ("Best Sellers", "brand/pages/hub-best-sellers.html"),
    ("Price Check", "brand/pages/price-check.html"),   # generated by scripts/price_check.py
]

args = sys.argv[1:]
FLAGS, VALUED = {"--all", "--check", "--draft", "--hubs-only", "--pages-only", "--posts-only"}, {"--only", "--page", "--token-env"}
if "-h" in args or "--help" in args:
    print(__doc__); sys.exit(0)
_bad = [a for i, a in enumerate(args) if a not in FLAGS | VALUED and not (i and args[i - 1] in VALUED)]
if _bad or not args:
    # a typo or a bare run must never fall through to a full publish: re-sending every post bumps every post's date
    sys.exit(f"unknown option(s) {_bad}" if _bad else "say what to publish: --only <key>, --page <title>, --hubs-only, --posts-only, --pages-only, --check or --all")
token_env = args[args.index("--token-env") + 1] if "--token-env" in args else "BLOGGER_TOKEN"

def mint_token():
    """Access token from the environment, or minted from a stored refresh token (the unattended path)."""
    t = os.environ.get(token_env, "").strip()
    if t:
        return t
    cid, sec, rt = (os.environ.get(k, "").strip() for k in ("BLOGGER_CLIENT_ID", "BLOGGER_CLIENT_SECRET", "BLOGGER_REFRESH_TOKEN"))
    if not (cid and sec and rt):
        return ""
    data = urllib.parse.urlencode({"client_id": cid, "client_secret": sec, "refresh_token": rt, "grant_type": "refresh_token"}).encode()
    req = urllib.request.Request("https://oauth2.googleapis.com/token", data=data, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            tok = json.loads(r.read()).get("access_token", "")
            if tok: print("access token minted from the stored refresh token")
            return tok
    except urllib.error.HTTPError as e:
        sys.exit(f"refresh-token exchange failed: HTTP {e.code} {e.read()[:200]!r} — re-issue BLOGGER_REFRESH_TOKEN (consent screen must be 'In production')")

TOKEN = mint_token()
DRAFT = "--draft" in args
CHECK_ONLY = "--check" in args
POSTS_ONLY = "--posts-only" in args
PAGES_ONLY = "--pages-only" in args
HUBS_ONLY = "--hubs-only" in args   # only the hub pages and Price Check (the last six in PAGES)
ONLY = args[args.index("--only") + 1] if "--only" in args else None
ONLY_PAGES = [a for i, a in enumerate(args) if i and args[i - 1] == "--page"]   # --page "Title" (repeatable): publish just these pages
if ONLY and ONLY not in POSTS:
    sys.exit(f"--only must be one of: {', '.join(POSTS)}")
if not TOKEN:
    sys.exit(f"no credentials: set BLOGGER_CLIENT_ID/BLOGGER_CLIENT_SECRET/BLOGGER_REFRESH_TOKEN (unattended) or ${token_env} (attended) — see the docstring")

def call(method, path, body=None, params=None):
    url = f"{API}{path}" + (("?" + urllib.parse.urlencode(params)) if params else "")
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method, headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.loads(r.read() or b"{}")
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")

def strip_comments(html):
    """Drop HTML comments except Blogger's jump break <!--more-->."""
    html = html.replace("<!--more-->", "\x00MORE\x00")
    html = re.sub(r"<!--.*?-->", "", html, flags=re.S)
    return html.replace("\x00MORE\x00", "<!--more-->").strip()


PAGES_BASE = "https://actsb.github.io/claudefold/"
EMBED_WIDTH = {"pin.png": 440}   # px of the embedded JPEG (shown at 220 px wide, so 2x). The cover is NOT embedded: it must stay a real URL (cover.jpg) so Google can crawl it, index it and use it as og:image.
EMBED_LIMIT = 700_000                               # chars of post HTML; above this keep the GitHub Pages URLs instead

CHANNEL_SUB = "https://www.youtube.com/channel/UC_U8SBTCVsVrJc-yyBuv4-Q?sub_confirmation=1"   # Prof H Lab
def scheduled(entry):
    """True while a video uploaded private with a publish time (scripts/youtube_schedule.py) is not public yet:
    an embed would show "Video unavailable", so posts and the Toon page wait until the time has passed."""
    import datetime
    t = entry.get("publish_at")
    return bool(t) and datetime.datetime.fromisoformat(t.replace("Z", "+00:00")) > datetime.datetime.now(datetime.timezone.utc)

FAVORITES = ('<p id="vp-favorites" style="margin:1.4em 0 0;text-align:center;">'
             '<a href="https://www.google.com/preferences/favorites?q=acts39.blogspot.com" rel="noopener" target="_blank" '
             'style="display:inline-block;text-decoration:none;font-weight:700;font-size:15px;padding:10px 16px;border-radius:9px;background:#fff;color:#1B2A41;border:2px solid #1B2A41;">'
             'Add Verdict Picks to your Google favorites</a></p>')
def ad_slots(html):
    """Manual in-article AdSense units (brand/ads.json), inserted at publish time at three fixed places; does nothing
    until the owner fills in the slot numbers and sets "enabled". Auto ads keep running from the theme either way."""
    cfg_f = pathlib.Path(__file__).resolve().parent.parent / "brand" / "ads.json"
    if not cfg_f.exists() or 'class="vp-ad"' in html: return html
    cfg = json.loads(cfg_f.read_text(encoding="utf-8"))
    if not cfg.get("enabled"): return html
    def unit(slot):
        return ('<div class="vp-ad" style="margin:28px 0;text-align:center;clear:both;">'
                '<p style="margin:0 0 4px;font-size:11px;letter-spacing:1px;text-transform:uppercase;color:#888;">Advertisement</p>'
                f'<ins class="adsbygoogle" style="display:block;text-align:center;" data-ad-layout="in-article" data-ad-format="fluid" '
                f'data-ad-client="{cfg["client"]}" data-ad-slot="{slot}"></ins>'
                '<script>(adsbygoogle = window.adsbygoogle || []).push({});</script></div>')
    sl = cfg.get("slots", {})
    k = html.find('class="vp-key"')                                   # 1. after Key takeaways (+ its Korean summary)
    if sl.get("after_takeaways") and k >= 0:
        e = html.find("</details>", k)
        e = e + len("</details>") if e >= 0 else html.find("</div>", html.find("</ul>", k)) + len("</div>")
        html = html[:e] + unit(sl["after_takeaways"]) + html[e:]
    if sl.get("after_table"):                                          # 2. after the first comparison table
        t = html.find("</table></div>", html.find('class="vp-ad"') if 'class="vp-ad"' in html else 0)
        if t >= 0: t += len("</table></div>"); html = html[:t] + unit(sl["after_table"]) + html[t:]
    m = html.find('<div class="vp-related" id="more-guides"')            # 3. before More guides
    if sl.get("before_more") and m >= 0:
        html = html[:m] + unit(sl["before_more"]) + html[m:]
    return html

def favorites_line(html):
    """Google Favorites (2026-12-01; research/search-ai-visibility-2026-12.md, action 6): one plain deeplink at the end of
    every post, added at publish time so no post needs a rebuild. Wording must say "favorites"; no Google logo."""
    if 'id="vp-favorites"' in html: return html
    i = html.rfind("</div>")
    return html[:i] + FAVORITES + html[i:] if i >= 0 else html + FAVORITES

def top_short(key, html):
    """Put the post's Verdict Picks Toon Short (YouTube, Prof H Lab) first in the post, with its VideoObject JSON-LD,
    a Watch-on-YouTube link and a subscribe link. Entries live in shorts/youtube-ids.json; one with "id": null (built,
    not uploaded yet) is skipped, so the post opens with its cover until the Short is live."""
    ids_f = pathlib.Path(__file__).resolve().parent.parent / "shorts" / "youtube-ids.json"
    if not ids_f.exists() or 'id="vp-toon-short"' in html:
        return html
    ids = json.loads(ids_f.read_text(encoding="utf-8"))
    # a post can have two Shorts (an improve day gives it a new episode): show the newest one that is public
    ep = max((k for k, v in ids.items() if isinstance(v, dict) and v.get("post") == key and v.get("id") and not scheduled(v)), key=lambda k: int(k[2:]), default=None)
    m = re.match(r'\s*<div class="vp-post"[^>]*>', html)
    if not ep or not m:
        return html
    e = ids[ep]; vid, n = e["id"], ep[2:]
    title = e.get("title", "")
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": f"{title} | Verdict Picks Toon Ep.{n}",
          "description": e.get("caption") or f"Verdict Picks Toon, Episode {n}: this guide in one minute.",
          "thumbnailUrl": f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg", "uploadDate": e.get("uploaded", ids.get("uploaded", "")),
          "embedUrl": f"https://www.youtube.com/embed/{vid}", "contentUrl": f"https://youtube.com/shorts/{vid}"}
    if e.get("seconds"): ld["duration"] = f"PT{int(round(e['seconds']))}S"
    block = (f'\n<div id="vp-toon-short" style="margin:0 0 1.2em;text-align:center;">'
             f'<iframe src="https://www.youtube.com/embed/{vid}?rel=0" title="Verdict Picks Toon Ep.{n}: {title.replace(chr(34), "&quot;")}" '
             f'style="display:block;width:100%;max-width:340px;aspect-ratio:9/16;height:auto;margin:0 auto;border:0;border-radius:12px;background:#000;" '
             f'loading="lazy" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" '
             f'referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>'
             f'<p style="font-size:15px;color:#555;margin:.5em 0 0;">{e.get("caption") or f"Verdict Picks Toon, Episode {n}: this guide in 60 seconds."} '
             f'<a href="https://youtube.com/shorts/{vid}">Watch on YouTube</a> (subtitles in 11 languages) · '
             f'<a href="{CHANNEL_SUB}">Subscribe to Prof H Lab</a> · <a href="/p/verdict-picks-toon.html">All episodes</a></p>'
             f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script></div>')
    return html[:m.end()] + block + html[m.end():]

def inline_images(html):
    """Blogger has no image-upload API, so decorative .png images that live on GitHub Pages (the pin thumbnail) are embedded as
    compressed JPEG data: URIs (ImageMagick `convert`). The post then renders even if Pages is down. Anything that
    fails (no convert, missing file, post too large) keeps its Pages URL. Pinterest's media= parameter is left alone:
    Pinterest needs a public URL, which is what Pages still serves."""
    def one(m):
        rel = m.group(2)
        f = pathlib.Path(__file__).resolve().parent.parent / rel
        if not f.exists():
            return m.group(0)
        w = EMBED_WIDTH.get(f.name, 1200)
        try:
            jpg = subprocess.run(["convert", str(f), "-resize", f"{w}x>", "-background", "white", "-flatten", "-strip", "-quality", "82", "jpg:-"],
                                 capture_output=True, check=True, timeout=60).stdout
        except Exception as e:
            print(f"  image kept as URL ({f.name}): {e}")
            return m.group(0)
        return f'{m.group(1)}data:image/jpeg;base64,{base64.b64encode(jpg).decode()}"'
    out = re.sub(r'(<img\b[^>]*?\bsrc=")' + re.escape(PAGES_BASE) + r'([^"]+?\.png)"', one, html)
    if len(out) > EMBED_LIMIT:
        print(f"  post too large with embedded images ({len(out)} chars): keeping Pages URLs")
        return html
    return out

# 1. token + blog access
st, info = call("GET", "/users/self/blogs")
if st != 200:
    sys.exit(f"token check failed: HTTP {st} {json.dumps(info)[:300]}")
blogs = {b["id"]: b for b in info.get("items", [])}
print("token OK — blogs on this account:", ", ".join(f"{b['name']} ({i}, {b['url']})" for i, b in blogs.items()) or "none")
if BLOG_ID not in blogs:
    sys.exit(f"blog {BLOG_ID} is not on this account; refusing to publish elsewhere")
blog_url = blogs[BLOG_ID]["url"]
if CHECK_ONLY:
    sys.exit(0)

# 2. pages (update if a page with the same title exists)
if POSTS_ONLY or ONLY:
    print("skipping pages")
st, existing = call("GET", f"/blogs/{BLOG_ID}/pages", params={"status": "live", "fetchBodies": "false", "maxResults": 50})
st2, drafts = call("GET", f"/blogs/{BLOG_ID}/pages", params={"status": "draft", "fetchBodies": "false", "maxResults": 50})
by_title = {p["title"]: p for p in (existing.get("items", []) + drafts.get("items", []))}
for title, f in ([] if (POSTS_ONLY or ONLY) else [(a, b) for a, b in PAGES if a in ONLY_PAGES] if ONLY_PAGES else (PAGES[-6:] if HUBS_ONLY else PAGES)):
    body = {"title": title, "content": strip_comments(pathlib.Path(f).read_text(encoding="utf-8"))}
    if re.search(r"\bWRITE\b", body["content"]):   # an unfinished line from daily_post.py must never go live
        print(f"page skipped: {title} ({f}) still has a WRITE marker; finish it and publish again"); continue
    if title in by_title:
        st, res = call("PUT", f"/blogs/{BLOG_ID}/pages/{by_title[title]['id']}", body)
        verb = "updated"
    else:
        st, res = call("POST", f"/blogs/{BLOG_ID}/pages", body, params={"isDraft": str(DRAFT).lower()})
        verb = "created"
    print(f"page {verb}: {title} → HTTP {st} {res.get('url', res.get('error', {}).get('message', ''))}")

# 3. the posts (update if the full title or the slug title already exists)
if PAGES_ONLY or HUBS_ONLY or ONLY_PAGES:
    print("skipping posts"); sys.exit(0)
st, live = call("GET", f"/blogs/{BLOG_ID}/posts", params={"status": "live", "fetchBodies": "false", "maxResults": 100})
st2, pdrafts = call("GET", f"/blogs/{BLOG_ID}/posts", params={"status": "draft", "fetchBodies": "false", "maxResults": 100})
posts_by_title = {p["title"]: p for p in (live.get("items", []) + pdrafts.get("items", []))}
posts_by_url = {p["url"]: p for p in live.get("items", []) if p.get("url")}
for key, P in POSTS.items():
    if ONLY and key != ONLY:
        continue
    content = ad_slots(favorites_line(top_short(key, inline_images(strip_comments((pathlib.Path(P["dir"]) / "post.html").read_text(encoding="utf-8"))))))
    if re.search(r"\bWRITE\b", content):
        print(f"post {key} skipped: {P['dir']}/post.html still has a WRITE marker"); continue
    # a live post is found by its URL first, so a changed title never creates a duplicate post
    existing = (posts_by_url.get(P.get("url")) or posts_by_title.get(P["title"]) or posts_by_title.get(P["slug_title"])
                or next((posts_by_title[a] for a in P.get("aliases", []) if a in posts_by_title), None))
    if existing:
        pid = existing["id"]
        # PATCH, not PUT: change only title, labels and content, and leave what the API cannot see untouched
        # (above all the search description, which can be entered only in the Blogger editor)
        body = {"title": P["title"], "labels": P["labels"], "content": content}
        st, res = call("PATCH", f"/blogs/{BLOG_ID}/posts/{pid}", body)
        verb = "updated"
        if not DRAFT and st == 200 and res.get("status") == "DRAFT":
            st, res = call("POST", f"/blogs/{BLOG_ID}/posts/{pid}/publish"); verb = "updated + published"
    else:
        # create under the short slug title so the URL is short, then rename to the full title
        body = {"kind": "blogger#post", "title": P["slug_title"], "labels": P["labels"], "content": content}
        st, res = call("POST", f"/blogs/{BLOG_ID}/posts", body, params={"isDraft": str(DRAFT).lower()})
        verb = "created"
        if st == 200 and P["slug_title"] != P["title"]:
            pid = res["id"]
            st, res = call("PUT", f"/blogs/{BLOG_ID}/posts/{pid}", {"kind": "blogger#post", "title": P["title"], "labels": P["labels"], "content": content})
            verb = "created (short URL) + renamed to full title"
    print(f"post {key} {verb}: HTTP {st} status={res.get('status')} url={res.get('url', res.get('error', {}).get('message', ''))}")
print("\nStill manual (the API cannot change these): each post's search description, entered in the Blogger editor"
      " (the texts are in daily/search-descriptions.md); Layout → Pages gadget → tick the hub pages.")
