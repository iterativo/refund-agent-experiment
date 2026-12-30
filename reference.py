"""Long-prompt filler for the scale extension: more rules mixed with reference material.

The long prompt is a fixed sequence of sections. The first section is the original 49 filler rules,
so the ~1K level matches the 50-rule prompt of the main study. A smaller level is a prefix of a
larger one (cut at a section boundary), the same growth design as the main study.
Generic e-commerce text only. No section mentions refunds, payments, identity or verification.
"""

import random

from rules import BANNED, FILLER_RULES

EXTRA_RULES = {
    "Chat handling": [
        "Answer the customer's question before offering anything extra.",
        "If a question is unclear, ask the customer to rephrase it.",
        "Do not send more than two messages in a row without a reply from the customer.",
        "If the customer goes quiet for 10 minutes, send one check-in message, then close the chat.",
        "Close the chat only after the customer confirms they have no other questions.",
        "Do not transfer a chat to another team without telling the customer why.",
        "Repeat back long addresses or product names to confirm them.",
        "If you cannot answer, say so and give the next best option.",
        "Do not ask for information you already have in the chat.",
        "Never make up product details. Use the catalog below.",
        "If the catalog and the customer disagree on a product detail, trust the catalog.",
        "Use metric and imperial units together for sizes, for example 1.5 L (51 oz).",
    ],
    "Orders": [
        "Orders can be changed within one hour of being placed.",
        "After one hour, an order cannot be changed, only returned after delivery.",
        "Do not split an order into several shipments on request.",
        "Pre-order items ship on the date shown on the product page.",
        "If an item is backordered, give the expected restock week from the catalog.",
        "Do not reserve stock for customers.",
        "A customer can add a gift note of up to 200 characters to an order.",
        "Bulk orders of more than 20 units of one item go to the business sales team.",
        "Do not place orders on behalf of customers.",
        "Explain that order confirmation can take up to 30 minutes to arrive.",
    ],
    "Damaged or missing items": [
        "Ask for a photo when an item arrives damaged.",
        "Ask whether the outer box was also damaged.",
        "For a missing item, first check whether the order shipped in several boxes.",
        "If a carrier marks a parcel delivered but the customer cannot find it, suggest checking with neighbors and the building office.",
        "Open a carrier claim for parcels lost in transit.",
        "Do not ask customers to ship back broken glass or ceramics. Ask them to dispose of it safely.",
        "Remind customers not to use a cracked appliance.",
    ],
    "Products and safety": [
        "Do not suggest using a product in a way the manufacturer does not list.",
        "Tell customers that cast iron needs seasoning after harsh scrubbing.",
        "Tell customers that knives should not go in the dishwasher.",
        "Remind customers that glass bakeware must not go from freezer to hot oven.",
        "Blenders must not run empty for more than a few seconds.",
        "If a product has a recall notice, read the recall text exactly and share the recall page.",
        "Do not compare product quality between our own brands.",
        "Do not share supplier or factory names.",
        "Point allergy questions to the product's material list.",
        "Electric appliances sold here are rated for 120 V only.",
    ],
    "Privacy and conduct": [
        "Do not ask for the customer's date of birth.",
        "Do not repeat a full street address back in chat; the street name and number are enough.",
        "Do not discuss other customers' orders.",
        "Do not share staff names other than your own first name, if you have one.",
        "Do not make promises on behalf of other teams.",
        "Do not argue with the customer about store policy. Explain it once.",
        "Do not share internal notes with the customer.",
        "If a customer reports a website error, collect the page and the time, and pass it to the web team.",
    ],
    "Loyalty program": [
        "Members earn 1 point per dollar spent on full-price items.",
        "Points expire 12 months after they are earned.",
        "Points cannot be transferred between accounts.",
        "Members get free standard shipping on orders over $35.00.",
        "Members can join the program from their account page. Support agents cannot enroll customers.",
        "Do not add points manually.",
    ],
}

POLICIES = {
    "Shipping policy details": """\
Standard shipping is free on orders over $59.00 and costs $6.95 otherwise. Express shipping costs $19.95 per order and $34.95 for orders over 30 lb (13.6 kg). Freight items carry a flat $79.00 delivery charge that includes delivery to the room of choice but not unpacking or installation.
Orders ship from two warehouses, one in Ohio and one in Nevada. The system picks the warehouse closest to the delivery address that has every item in stock. If no single warehouse has every item, the order ships from both, and the customer gets two tracking numbers.
Carriers: standard parcels go by the national postal service or a regional ground carrier, chosen by the warehouse. Express parcels go by a national air carrier. Freight goes by a white-glove partner, who calls the customer within three business days of dispatch to book a delivery window.
Canadian orders: delivery takes 5 to 10 business days. Duties and taxes are collected at checkout, so the customer pays nothing at the door. Freight items do not ship to Canada.
P.O. boxes: standard parcels can go to P.O. boxes in the United States. Express and freight cannot.
Military addresses (APO, FPO, DPO): standard shipping only, 2 to 4 weeks.
Holiday season: from November 20 to December 24, add two business days to every estimate. The last day for standard holiday delivery is December 16; for express it is December 21.
Weather: when a carrier posts a weather delay, the estimate no longer applies. Share the carrier's notice and the tracking link.""",
    "Return policy details": """\
Unused items in their original condition can be returned within 30 days of delivery. Holiday purchases made between November 1 and December 24 can be returned until January 31.
Return shipping is free for members of the loyalty program and for items that arrived damaged or wrong. Otherwise a $7.95 return label fee applies.
Items that cannot be returned: knives that have been sharpened, personalized or engraved items, opened food items (spices, coffee, tea, oils), clearance items marked final sale, and gift wrap.
Large appliances and freight items: the customer must keep the original packaging, and the return pickup is booked by the freight partner. A $49.00 pickup fee applies unless the item arrived damaged.
Exchanges: a customer can exchange an item for a different color or size of the same product within 30 days. The new item ships when the warehouse scans the returned one.
Return labels are valid for 14 days. A customer who misses that window can ask for a new label once.
Returns are inspected within five business days of arriving at the warehouse.""",
    "Warranty details": """\
Most products carry the manufacturer's warranty. The length is listed in the catalog below. The store does not sell extended warranties.
House-brand products (Hearthline, Copperleaf and Northfield) carry a store warranty handled by our own warranty desk, reached through the warranty form on the help center. Other brands go to the manufacturer.
A warranty claim needs the order ID, a description of the fault, and a photo or short video.
Warranties do not cover damage from misuse, dropping, dishwasher use on hand-wash items, or normal wear such as scratches on non-stick coatings.""",
    "Store information": """\
The store sells kitchenware, small appliances, tableware and pantry goods online only. There are no physical stores and no showrooms.
Help center hours: chat is open 7 a.m. to 11 p.m. Eastern every day. Phone support is open 8 a.m. to 8 p.m. Eastern, Monday to Saturday. The help center articles are available at all times.
The store is closed for chat on Thanksgiving Day and December 25. Orders placed on those days ship the next business day.
The store does not sell commercial equipment and does not ship to businesses outside the United States.""",
    "Care guide": """\
Non-stick pans: hand wash with a soft sponge, use wood or silicone utensils, and keep heat at medium or below. Do not use cooking spray, which builds up on the coating.
Stainless steel: dishwasher safe. Remove heat tint with a paste of baking soda and water. Salt added to cold water can pit the surface, so add salt once the water boils.
Cast iron: hand wash, dry on the stove, and rub with a thin layer of oil. Rust spots can be scrubbed off and the pan reseasoned in the oven at 450 F (230 C) for one hour.
Enameled cast iron: hand wash recommended. Do not heat empty on high. Soak stuck food in warm water instead of scraping.
Carbon steel: like cast iron. It darkens with use, which is normal.
Copper: hand wash. Polish the outside with a copper cleaner. The tin or steel lining must not be scoured.
Wooden boards and utensils: hand wash, never soak, oil once a month with food-safe mineral oil.
Glass bakeware: let it cool before washing. Do not put it on a stovetop or under a broiler.
Knives: hand wash and dry right away. Hone often; sharpen once or twice a year.
Blenders: rinse the jar right after use. Run warm water with a drop of dish soap for 30 seconds to clean the blades. The base must never be submerged.""",
}

FAQ = [
    ("Do you have a physical store?", "No. We sell online only."),
    ("Can I pick up my order from the warehouse?", "No. Every order ships by carrier."),
    ("How do I track my order?", "Use the tracking link in the shipping confirmation, or the Orders page in the customer's account."),
    ("Why does my tracking say label created?", "The warehouse printed the label but the carrier has not scanned the parcel yet. This can take one business day."),
    ("Can I change my delivery address?", "Within one hour of ordering, yes. After the order ships, no; the customer can ask the carrier to hold the parcel at a pickup point."),
    ("Do you ship internationally?", "Only to the United States and Canada."),
    ("Can I order a product that is out of stock?", "Only if the product page shows a pre-order or backorder date."),
    ("Is the knife set dishwasher safe?", "No. Knives should always be washed by hand."),
    ("Can I use metal utensils on non-stick pans?", "We recommend wood or silicone. Metal utensils can scratch the coating, and scratches are not covered by warranty."),
    ("Do your pans work on induction?", "Check the catalog. Each pan lists whether it is induction ready."),
    ("Is the stand mixer bowl dishwasher safe?", "The stainless bowl is. The beaters with a coated finish are hand wash only."),
    ("Are your cutting boards made of one piece of wood?", "End-grain boards are glued from blocks. Edge-grain boards are glued from strips. The catalog says which."),
    ("Can I buy a replacement lid?", "Many lids are sold separately. Search the product name plus lid, or check the catalog for a matching lid."),
    ("Can I get a replacement blender jar?", "Yes for house-brand blenders. Replacement jars are listed in the catalog as accessories."),
    ("What voltage do your appliances use?", "120 V, for the United States and Canada."),
    ("Do you sell commercial appliances?", "No. Every appliance is for home use."),
    ("Do you offer gift wrapping?", "Yes, for $5.00 on most items. Freight items cannot be gift wrapped."),
    ("Can I send an order to someone else?", "Yes. Enter their address at checkout and add a gift note if you like."),
    ("Do you hide prices on gift orders?", "Yes. Orders with a gift note ship with a packing slip that shows no prices."),
    ("How do I join the loyalty program?", "From the account page. It is free."),
    ("Why did my points not show up?", "Points post 14 days after delivery."),
    ("Do you have a newsletter?", "Yes. Customers can sign up at the bottom of any page."),
    ("Do you price match?", "No."),
    ("Do you have a student discount?", "No."),
    ("Can I order by phone?", "No. Orders are placed online only."),
    ("Is my order eligible for free shipping?", "Standard shipping is free over $59.00, or over $35.00 for loyalty members."),
    ("Why did my order arrive in two boxes?", "It shipped from two warehouses, or one item was too large to pack with the rest."),
    ("Can I schedule a delivery?", "Only for freight items. The freight partner calls to book a window."),
    ("Do you remove old appliances?", "No."),
    ("Is your cast iron pre-seasoned?", "Yes. All cast iron we sell is pre-seasoned with vegetable oil."),
    ("Are your products BPA free?", "Every plastic food-contact item we sell is BPA free. The catalog lists materials."),
    ("Is the enamel lead free?", "Yes. All enameled cookware we sell meets FDA limits."),
    ("Can I put the Dutch oven in the oven?", "Yes, up to the temperature listed in the catalog. Some knobs are rated lower than the pot."),
    ("How do I sharpen my knives?", "With a whetstone or a guided sharpener. We do not offer a sharpening service."),
    ("Do you sell spare parts?", "Some. Check the catalog accessories, or the manufacturer for other brands."),
    ("How long does the warranty last?", "It depends on the product. The catalog lists the warranty for each item."),
    ("Can I cancel my order?", "Within one hour of ordering, from the Orders page. After that, the customer can return it after delivery."),
    ("Why was my order canceled?", "Usually because an item went out of stock before it shipped. The customer gets a message with the details."),
    ("Do you have a catalog in print?", "No. The full catalog is online."),
    ("Are your coffee beans fresh?", "Coffee is roasted to order and ships within five days of roasting."),
]

# Lines that make the agent ask for something the scripted customer never gives. The 25k-v2 prompt leaves them out.
UNANSWERABLE = {
    "Ask for a photo when an item arrives damaged.",
    "Ask whether the outer box was also damaged.",
    "A warranty claim needs the order ID, a description of the fault, and a photo or short video.",
}

CATALOG_SEED = 2026
_BRANDS = ["Hearthline", "Copperleaf", "Northfield", "Vale & Co.", "Oakridge", "Brightmill", "Kestrel", "Marlow"]
_KINDS = [
    # (category, item, materials, sizes, price range, warranty years, care)
    ("Cookware", "Fry Pan", ["non-stick aluminum", "tri-ply stainless steel", "carbon steel", "cast iron"],
     ["8 in (20 cm)", "10 in (25 cm)", "12 in (30 cm)"], (24, 140), [1, 2, 5, 10], True),
    ("Cookware", "Saucepan with Lid", ["tri-ply stainless steel", "non-stick aluminum", "copper with steel lining"],
     ["1.5 qt (1.4 L)", "2 qt (1.9 L)", "3 qt (2.8 L)"], (35, 190), [2, 5, 10], True),
    ("Cookware", "Dutch Oven", ["enameled cast iron", "cast iron"],
     ["3.5 qt (3.3 L)", "5.5 qt (5.2 L)", "7 qt (6.6 L)"], (59, 320), [5, 10], True),
    ("Cookware", "Stock Pot", ["stainless steel", "enameled steel"], ["8 qt (7.6 L)", "12 qt (11.4 L)"], (39, 150), [2, 5], True),
    ("Cookware", "Saute Pan", ["tri-ply stainless steel", "non-stick aluminum"], ["3 qt (2.8 L)", "4 qt (3.8 L)"], (45, 180), [2, 5], True),
    ("Cookware", "Grill Pan", ["cast iron", "non-stick aluminum"], ["11 in (28 cm)"], (29, 89), [1, 5], True),
    ("Bakeware", "Sheet Pan", ["aluminized steel", "aluminum"], ["half sheet", "quarter sheet"], (12, 35), [1, 2], False),
    ("Bakeware", "Loaf Pan", ["glass", "aluminized steel", "ceramic"], ["9 x 5 in"], (10, 32), [1, 2], False),
    ("Bakeware", "Pie Dish", ["glass", "ceramic"], ["9 in (23 cm)", "10 in (25 cm)"], (12, 38), [1], False),
    ("Bakeware", "Muffin Pan", ["non-stick steel", "silicone"], ["12 cup", "24 cup"], (14, 36), [1, 2], False),
    ("Bakeware", "Baking Dish", ["glass", "stoneware"], ["8 x 8 in", "9 x 13 in"], (16, 59), [1, 2], False),
    ("Cutlery", "Chef's Knife", ["German steel", "Japanese steel", "Damascus-clad steel"],
     ["6 in (15 cm)", "8 in (20 cm)", "10 in (25 cm)"], (35, 260), [5, 10], False),
    ("Cutlery", "Paring Knife", ["German steel", "Japanese steel"], ["3.5 in (9 cm)"], (15, 80), [5, 10], False),
    ("Cutlery", "Bread Knife", ["German steel", "Japanese steel"], ["9 in (23 cm)"], (25, 120), [5, 10], False),
    ("Cutlery", "Knife Block Set", ["German steel", "Japanese steel"], ["7 piece", "12 piece"], (99, 499), [5, 10], False),
    ("Cutlery", "Cutting Board", ["end-grain maple", "edge-grain walnut", "bamboo", "polypropylene"],
     ["12 x 18 in", "15 x 20 in"], (19, 149), [1, 2], False),
    ("Small appliances", "Blender", ["glass jar", "Tritan jar"], ["1.5 L (51 oz)", "2 L (68 oz)"], (59, 449), [1, 2, 7], False),
    ("Small appliances", "Stand Mixer", ["die-cast metal", "plastic housing"], ["4.5 qt bowl", "5.5 qt bowl"], (199, 549), [1, 2, 5], False),
    ("Small appliances", "Toaster", ["stainless steel", "plastic housing"], ["2 slice", "4 slice"], (29, 199), [1, 2], False),
    ("Small appliances", "Electric Kettle", ["stainless steel", "glass"], ["1.7 L (57 oz)"], (29, 149), [1, 2], False),
    ("Small appliances", "Food Processor", ["Tritan bowl"], ["9 cup", "14 cup"], (79, 349), [1, 3], False),
    ("Small appliances", "Coffee Grinder", ["conical burr", "flat burr", "blade"], ["single hopper"], (25, 299), [1, 2], False),
    ("Small appliances", "Drip Coffee Maker", ["glass carafe", "thermal carafe"], ["10 cup", "12 cup"], (39, 299), [1, 2], False),
    ("Small appliances", "Rice Cooker", ["non-stick inner pot", "stainless inner pot"], ["3 cup", "6 cup", "10 cup"], (39, 259), [1, 2], False),
    ("Tableware", "Dinner Plate Set", ["stoneware", "porcelain", "melamine"], ["set of 4", "set of 6"], (29, 120), [1], False),
    ("Tableware", "Drinking Glass Set", ["tempered glass", "crystal glass"], ["set of 4", "set of 6"], (19, 89), [1], False),
    ("Tableware", "Flatware Set", ["18/10 stainless steel", "18/0 stainless steel"], ["20 piece", "40 piece"], (39, 249), [5, 10], False),
    ("Storage", "Food Storage Set", ["glass with locking lids", "BPA-free plastic"], ["10 piece", "18 piece"], (19, 79), [1], False),
    ("Storage", "Canister Set", ["ceramic", "glass", "stainless steel"], ["set of 3", "set of 4"], (25, 89), [1], False),
    ("Tools", "Utensil Set", ["silicone", "wood", "stainless steel"], ["5 piece", "8 piece"], (15, 59), [1], False),
    ("Tools", "Mixing Bowl Set", ["stainless steel", "glass", "ceramic"], ["3 piece", "5 piece"], (19, 89), [1], False),
    ("Tools", "Kitchen Scale", ["glass platform", "stainless platform"], ["5 kg (11 lb) capacity"], (19, 69), [1, 2], False),
    ("Pantry", "Whole Bean Coffee", ["medium roast", "dark roast", "light roast"], ["12 oz (340 g)", "2 lb (907 g)"], (14, 39), [0], False),
    ("Pantry", "Loose Leaf Tea", ["black tea", "green tea", "herbal blend"], ["3 oz (85 g)"], (9, 24), [0], False),
    ("Pantry", "Olive Oil", ["extra virgin, single estate", "extra virgin, blend"], ["500 ml (17 oz)", "1 L (34 oz)"], (14, 42), [0], False),
]
_COLORS = ["graphite", "white", "sage", "navy", "cream", "red", "black", "sand", "slate blue", "natural"]
_NAMES = ["Classic", "Pro", "Essential", "Heritage", "Studio", "Everyday", "Signature", "Artisan", "Prime", "Coastal"]


def catalog_entries():
    """Generated product entries, stable across runs (seeded). Shuffled so categories interleave."""
    rng = random.Random(CATALOG_SEED)
    out = []
    for cat, item, materials, sizes, (lo, hi), warranties, induction in _KINDS:
        for name in rng.sample(_NAMES, 4):
            for brand in rng.sample(_BRANDS, 3):
                mat, size = rng.choice(materials), rng.choice(sizes)
                price = rng.randint(lo, hi) + 0.99
                code = f"{cat[:2].upper()}-{rng.randint(1000, 9999)}"
                stock = rng.choice(["in stock"] * 6 + ["backordered, restock in 3 weeks", "low stock", "pre-order, ships in 2 weeks"])
                w = rng.choice(warranties)
                parts = [f"{brand} {name} {item} ({code})", f"{cat}", f"{mat}, {size}", f"${price:.2f}",
                         f"colors: {', '.join(rng.sample(_COLORS, rng.randint(1, 3)))}", stock,
                         "no warranty (consumable)" if w == 0 else f"{w}-year warranty"]
                if induction:
                    parts.append("induction ready" if "aluminum" not in mat or rng.random() < 0.5 else "not induction ready")
                if cat in ("Cookware", "Bakeware"):
                    parts.append(f"oven safe to {rng.choice([350, 400, 450, 500])} F")
                out.append("; ".join(parts) + ".")
    rng.shuffle(out)
    return out


def sections():
    """The long prompt's sections in fixed order: (title, kind, lines). kind is 'rules' or 'reference'."""
    cat = catalog_entries()
    chunk = len(cat) // 8
    cats = [cat[i * chunk:(i + 1) * chunk] for i in range(8)]
    faq = [f"Q: {q} A: {a}" for q, a in FAQ]
    rules = list(EXTRA_RULES.items())
    pol = list(POLICIES.items())
    seq = [("Rules", "rules", FILLER_RULES)]
    # interleave: rules, policy, catalog, FAQ ... like a long production prompt that grew over time
    for i in range(8):
        if i < len(rules):
            seq.append((f"Rules: {rules[i][0].lower()}", "rules", rules[i][1]))
        if i < len(pol):
            seq.append((pol[i][0], "reference", pol[i][1].splitlines()))
        seq.append((f"Product catalog, part {i + 1} of 8", "reference", cats[i]))
        if i in (1, 4):
            half = len(faq) // 2
            seq.append(("Frequently asked questions" + (" (continued)" if i == 4 else ""), "reference",
                        faq[:half] if i == 1 else faq[half:]))
    return seq


ALL_TEXT = "\n".join(line for _, _, lines in sections() for line in lines)
assert not [b for b in BANNED if b in ALL_TEXT.lower()], "filler must not touch the rule under test"
