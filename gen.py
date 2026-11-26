#!/usr/bin/env python3
"""HEROALT news front page for make.fun news-image-20261125 (25 Nov 2026).
Lead hero = Shenzhou-24 (vertical space band, left). Chips second, tariffs third.
Renders entry.png (1024x640) with PIL at build time. main.py only copies it.
All text English. Canon 25 Nov verified: tariffs Trump 14 partners China 20%;
AI chips selloff Kospi -6.16% to 4,697.51, Samsung -9.87%, Hynix -11.05%;
Shenzhou-24 first foreign astronaut on Tiangong, Pakistan Muhammad Zeeshan Ali;
Bogor gold mine 9 dead, 17 trapped, 25 Nov. Never 186/161 (22 Nov facts)."""
import os, random
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 1000
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
NAVY = (10, 18, 48); INK = (16, 22, 34); PAPER = (246, 244, 238)
CARD = (255, 255, 255); GOLD = (201, 162, 39); RED = (178, 34, 34)
SPACE = (8, 12, 38); TEAL = (14, 116, 144); SKY = (186, 220, 244)
GREY = (98, 104, 116); LINE = (210, 208, 198)

# (num, headline, deck, region, certainty)  C=confirmed R=reported CL=claimed
STORIES = [
 (1, "SHENZHOU-24 CARRIES FIRST FOREIGN ASTRONAUT TO TIANGONG", "Pakistan's Muhammad Zeeshan Ali joins China's space station crew in a first for the programme.", "EAST ASIA", "C"),
 (2, "AI CHIP SELLOFF SLAMS SEOUL AS KOSPI CRASHES 6.16%", "Kospi falls to 4,697.51. Samsung sinks 9.87%, SK Hynix 11.05% in a brutal chip rout.", "EAST ASIA", "C"),
 (3, "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS; CHINA AT 20%", "Fresh tariff letters redraw trade lines as markets brace for retaliation and higher costs.", "NORTH AMERICA", "C"),
 (4, "BOGOR MINE COLLAPSE: 9 DEAD, 17 TRAPPED", "Rescue teams dig through rubble at the illegal mine in West Java after the 25 Nov collapse.", "SOUTHEAST ASIA", "C"),
 (5, "TOKYO CHIP STOCKS FOLLOW SEOUL LOWER", "Japanese semiconductor names slide as the AI selloff spreads across the region.", "EAST ASIA", "R"),
 (6, "TAIWAN TSMC STEADIES AFTER SELLOFF", "Foundry heavyweight pares losses as buyers step in below record highs.", "EAST ASIA", "R"),
 (7, "US MARKETS BRACE FOR TARIFF LETTERS", "Importers warn of price rises while Wall Street weighs the growth hit.", "NORTH AMERICA", "R"),
 (8, "EU WEIGHS UNITED TARIFF RESPONSE", "Brussels drafts countermeasures as capitals split over how hard to hit back.", "EUROPE", "R"),
 (9, "CHINA VOWS RETALIATION ON 20%", "Beijing signals retaliation while exporters reroute orders through third markets.", "EAST ASIA", "R"),
 (10, "INDIA MARKETS WATCH TARIFF FALLOUT", "Textile and pharma shares wobble as traders price in US demand risks.", "SOUTH ASIA", "R"),
 (11, "AUSTRALIAN DOLLAR SLIPS ON TRADE FEARS", "Commodity currency weakens with iron ore as tariff nerves hit Asia-Pacific.", "OCEANIA", "R"),
 (12, "FTSE UP AS MINERS GAIN ON GOLD BID", "London miners climb while gold's rally offsets tariff gloom elsewhere.", "EUROPE", "R"),
 (13, "GERMAN AUTO SHARES SLIDE ON TRADE FEARS", "Carmakers fall as tariffs threaten export margins to the United States.", "EUROPE", "R"),
 (14, "FRANCE CALLS FOR CALM TRADE TALKS", "Paris urges negotiation over escalation as EU unity talks continue.", "EUROPE", "R"),
 (15, "CANADA READIES RETALIATION LIST", "Ottawa lines up counter-tariffs on steel, autos and farm products.", "NORTH AMERICA", "R"),
 (16, "MEXICO EXPORTERS WARN OF BORDER COSTS", "Factories near the US border say new duties will squeeze thin margins.", "LATIN AMERICA", "R"),
 (17, "BRAZIL SOY GROWERS EYE CHINA DEMAND", "Farmers hope trade friction steers more Chinese buying to South America.", "LATIN AMERICA", "R"),
 (18, "ARGENTINA PESO STEADIES AFTER RATE MOVE", "Buenos Aires calms currency markets with a fresh rate signal.", "LATIN AMERICA", "R"),
 (19, "SOUTH AFRICA RAND WEAKENS IN RISK RETREAT", "Emerging-market currencies slide as investors seek safety.", "AFRICA", "R"),
 (20, "NIGERIA OIL OUTPUT STEADY AS PRICE DIPS", "Africa's top producer holds production as crude eases on demand worries.", "AFRICA", "R"),
 (21, "KENYA SHILLING FIRMS ON EXPORT INFLOWS", "Nairobi's currency gains as export earnings pick up into year end.", "AFRICA", "R"),
 (22, "EGYPT INFLATION EASES AS FOOD COOLS", "Cairo reports slower price growth, raising hopes of rate relief.", "AFRICA", "R"),
 (23, "ISRAEL MARKETS MIXED AS TECH DRIFTS", "Tel Aviv tech names track the global chip selloff while banks hold firm.", "MIDDLE EAST", "R"),
 (24, "SAUDI ARAMCO HOLDS OUTPUT PLAN", "Kingdom signals steady supply while crude traders watch demand signals.", "MIDDLE EAST", "R"),
 (25, "UAE TECH HUB EXPANDS AI LABS", "Abu Dhabi bets on AI infrastructure even as chip stocks tumble.", "MIDDLE EAST", "R"),
]
STORIES += [
 (26, "PAKISTAN HAILS ASTRONAUT MILESTONE", "Muhammad Zeeshan Ali's Tiangong flight is celebrated across Pakistan as a first.", "SOUTH ASIA", "C"),
 (27, "INDONESIA RESCUE DIGS ON AT BOGOR MINE", "Heavy rain hampers the search for 17 trapped miners after the deadly collapse.", "SOUTHEAST ASIA", "C"),
 (28, "THAILAND TOURISM REBOUNDS", "Bangkok hotels fill as year-end arrivals beat forecasts.", "SOUTHEAST ASIA", "R"),
 (29, "VIETNAM FACTORIES AWAIT TARIFF CLARITY", "Exporters hold shipments while US buyers reassess new duty rates.", "SOUTHEAST ASIA", "R"),
 (30, "PHILIPPINES STORM RELIEF CONTINUES", "Aid convoys reach flood-hit towns as another weather system approaches.", "SOUTHEAST ASIA", "R"),
 (31, "NEW ZEALAND DAIRY PRICES FIRM", "Whole milk powder auctions rise as Asian buyers restock.", "OCEANIA", "R"),
 (32, "SPACEX STARSHIP TEST FLIGHT SET", "Next launch window opens as engineers complete final checks.", "NORTH AMERICA", "R"),
 (33, "NASA ARTEMIS TIMELINE HOLDS FIRM", "Moon programme stays on track as Congress debates funding.", "NORTH AMERICA", "R"),
 (34, "AI DATA-CENTRE SPENDING COOLS", "Hyperscalers review orders as memory prices swing wildly.", "GLOBAL", "R"),
 (35, "NVIDIA SUPPLIERS FEEL CHIP CHILL", "Component makers slide with Seoul as AI hardware demand is questioned.", "GLOBAL", "R"),
 (36, "OPENAI UNVEILS NEW MODEL TIER", "Cheaper reasoning tier aims to widen access to frontier AI.", "GLOBAL", "R"),
 (37, "GOOGLE AI CHIP ORDERS UNDER REVIEW", "Cloud buyers reassess accelerator spending amid market swings.", "GLOBAL", "R"),
 (38, "MICROSOFT CLOUD GROWTH STEADY", "Azure bookings stay firm even as chip stocks tumble.", "GLOBAL", "R"),
 (39, "APPLE SUPPLY CHAIN SHIFTS", "Suppliers move assembly lines as duties reshape electronics trade.", "GLOBAL", "R"),
 (40, "BITCOIN STEADIES AS RISK APPETITE FADES", "Crypto holds ground while equities sell off on trade fears.", "GLOBAL", "CL"),
 (41, "GOLD HITS FRESH HIGH ON HAVEN BID", "Bullion climbs as investors flee tariff and chip turmoil.", "GLOBAL", "C"),
 (42, "OIL DIPS AS DEMAND WORRIES GROW", "Crude eases on weak consumption signals from Asia and Europe.", "GLOBAL", "R"),
 (43, "UN URGES MINE SAFETY PROBE AFTER BOGOR", "Labour agency calls for tighter rules at informal gold sites.", "GLOBAL", "R"),
 (44, "WHO WARNS OF WINTER FLU SURGE", "Health agency urges vaccination as cases climb across Europe.", "GLOBAL", "R"),
 (45, "CLIMATE SUMMIT DRAFT STILL DIVIDED", "Negotiators haggle over funding as the talks enter final days.", "GLOBAL", "R"),
 (46, "CHAMPIONS LEAGUE LATE WINNERS THRILL", "Two stoppage-time goals shake up the group standings.", "EUROPE", "R"),
 (47, "WORLD CUP TICKET RUSH CRASHES PORTAL", "Fans queue for hours as demand smashes early sales records.", "NORTH AMERICA", "R"),
 (48, "HOLLYWOOD BOX OFFICE TOPS CHARTS", "Weekend takings beat forecasts as cinemas fill again.", "NORTH AMERICA", "R"),
 (49, "NOBEL WEEK PEACE LECTURE CONTINUES", "Laureates gather in Oslo for the annual ceremony season.", "EUROPE", "R"),
 (50, "ARCTIC BLAST HITS US MIDWEST", "Millions brace for freezing temperatures and travel chaos.", "NORTH AMERICA", "CL"),
]
REGIONS = ["EAST ASIA", "SOUTHEAST ASIA", "SOUTH ASIA", "NORTH AMERICA", "LATIN AMERICA", "EUROPE", "MIDDLE EAST", "AFRICA", "OCEANIA", "GLOBAL"]
RCOL = {"EAST ASIA": (178, 34, 34), "SOUTHEAST ASIA": (14, 116, 144), "SOUTH ASIA": (180, 83, 9), "NORTH AMERICA": (30, 64, 175), "LATIN AMERICA": (21, 128, 61), "EUROPE": (109, 40, 217), "MIDDLE EAST": (190, 24, 93), "AFRICA": (161, 98, 7), "OCEANIA": (8, 145, 178), "GLOBAL": (71, 85, 105)}
CERTCOL = {"C": (21, 128, 61), "R": (180, 83, 9), "CL": (109, 40, 217)}

def font(sz, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""),
              "/usr/share/fonts/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else "")]:
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()

def wrap(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def badge(d, x, y, num, cert, scale=1):
    r = int(15 * scale)
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=GOLD, outline=(255, 255, 255), width=2)
    t = str(num)
    f = font(int(15 * scale), True)
    tw = d.textlength(t, font=f)
    d.text((x + r - tw / 2, y + r - int(8 * scale)), t, font=f, fill=(20, 20, 20))
    cf = font(int(11 * scale), True)
    cw = d.textlength(cert, font=cf)
    d.rounded_rectangle([x + 2 * r + 6, y + 3, x + 2 * r + 12 + cw, y + 2 * r - 3], radius=4, fill=CERTCOL[cert])
    d.text((x + 2 * r + 9, y + int(7 * scale)), cert, font=cf, fill=(255, 255, 255))

def main():
    rnd = random.Random(25)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # ---- header ----
    d.rectangle([0, 0, W, 64], fill=NAVY)
    d.rectangle([0, 64, W, 68], fill=GOLD)
    d.text((24, 12), "THE DAILY FRONTIER", font=font(30, True), fill=(255, 255, 255))
    d.text((24, 44), "50 STORIES  •  10 REGIONS  •  TUESDAY, 25 NOVEMBER 2026", font=font(13, True), fill=SKY)
    d.text((W - 24 - d.textlength("NEWS-IMAGE  •  HEROALT EDITION", font=font(14, True)), 22), "NEWS-IMAGE  •  HEROALT EDITION", font=font(14, True), fill=GOLD)
    # ---- hero band left: Shenzhou-24 (space) ----
    hx0, hy0, hx1, hy1 = 0, 68, 500, 1000
    d.rectangle([hx0, hy0, hx1, hy1], fill=SPACE)
    for _ in range(240):
        sx, sy = rnd.randint(hx0 + 4, hx1 - 4), rnd.randint(hy0 + 4, hy1 - 4)
        r = rnd.choice([1, 1, 1, 2])
        d.ellipse([sx, sy, sx + r, sy + r], fill=(255, 255, 255) if rnd.random() < 0.8 else GOLD)
    d.ellipse([330, 120, 470, 260], fill=(201, 162, 39))  # planet
    d.ellipse([352, 142, 448, 238], fill=(232, 196, 90))
    d.ellipse([368, 158, 396, 186], fill=(178, 140, 40))
    # rocket
    d.polygon([(250, 300), (285, 240), (320, 300)], fill=RED)
    d.rectangle([250, 300, 320, 470], fill=(235, 238, 245))
    d.ellipse([272, 350, 298, 386], fill=TEAL)
    d.polygon([(250, 470), (232, 520), (258, 478)], fill=(255, 140, 40))
    d.polygon([(320, 470), (338, 520), (312, 478)], fill=(255, 140, 40))
    d.polygon([(268, 470), (285, 540), (302, 470)], fill=(255, 190, 60))
    d.text((24, 570), "SPACE  •  EAST ASIA", font=font(14, True), fill=GOLD)
    badge(d, 24, 596, 1, "C", scale=1.2)
    for i, ln in enumerate(wrap(d, "SHENZHOU-24 CARRIES FIRST FOREIGN ASTRONAUT TO TIANGONG", font(34, True), 452)):
        d.text((24, 648 + i * 40), ln, font=font(34, True), fill=(255, 255, 255))
    for i, ln in enumerate(wrap(d, "Pakistan's Muhammad Zeeshan Ali joins China's space station crew in a first for the programme — and for Pakistan.", font(17), 452)):
        d.text((24, 806 + i * 24), ln, font=font(17), fill=(210, 222, 244))
    d.rectangle([24, 872, 476, 968], fill=(16, 26, 64), outline=GOLD, width=2)
    d.text((38, 884), "WHY IT MATTERS", font=font(14, True), fill=GOLD)
    for i, ln in enumerate(wrap(d, "A new space power-sharing era: Tiangong opens to partners as the ISS ages.", font(15, True), 424)):
        d.text((38, 908 + i * 22), ln, font=font(15, True), fill=(255, 255, 255))
    d.text((24, 978), "HERO 01  •  CONFIRMED", font=font(11, True), fill=(150, 165, 200))

    # ---- hero 2: chips (top middle) ----
    def hero_card(x0, y0, x1, y1, st, kicker, why, accent):
        n, head, deck, reg, cert = st
        d.rectangle([x0, y0, x1, y1], fill=CARD, outline=LINE, width=1)
        d.rectangle([x0, y0, x1, y0 + 8], fill=accent)
        d.text((x0 + 16, y0 + 18), kicker, font=font(13, True), fill=accent)
        badge(d, x0 + 16, y0 + 42, n, cert, scale=1.1)
        hl = wrap(d, head, font(24, True), x1 - x0 - 32)
        for i, ln in enumerate(hl[:2]):
            d.text((x0 + 16, y0 + 82 + i * 29), ln, font=font(24, True), fill=INK)
        dl = wrap(d, deck, font(14), x1 - x0 - 32)
        for i, ln in enumerate(dl[:2]):
            d.text((x0 + 16, y0 + 146 + i * 19), ln, font=font(14), fill=GREY)
        d.rectangle([x0 + 16, y1 - 56, x1 - 16, y1 - 12], fill=(238, 240, 244))
        wl = wrap(d, "WHY IT MATTERS: " + why, font(12, True), x1 - x0 - 52)
        for i, ln in enumerate(wl[:2]):
            d.text((x0 + 26, y1 - 50 + i * 16), ln, font=font(12, True), fill=INK)
    hero_card(512, 80, 1044, 330, STORIES[1], "MARKETS  •  EAST ASIA  •  KOSPI -6.16% TO 4,697.51", "AI chip rout hits every portfolio holding tech.", RED)
    hero_card(1056, 80, 1588, 330, STORIES[2], "TRADE  •  NORTH AMERICA  •  14 PARTNERS, CHINA 20%", "Tariffs redraw global trade lines overnight.", NAVY)
    # ---- ALSO strip + grid of remaining 47 stories ----
    d.text((512, 344), "ALSO IN THE NEWS  •  47 MORE STORIES", font=font(15, True), fill=INK)
    d.text((1056, 344), "C = CONFIRMED   R = REPORTED   CL = CLAIMED", font=font(12, True), fill=GREY)
    d.line([512, 368, 1588, 368], fill=GOLD, width=2)
    gx0, gy0, gx1, gy1 = 512, 378, 1588, 992
    cols, rows, gap = 6, 8, 8
    cw = (gx1 - gx0 - (cols - 1) * gap) // cols
    ch = (gy1 - gy0 - (rows - 1) * gap) // rows
    cut = 0
    rest = STORIES[3:]
    assert len(rest) == 47, len(rest)
    for idx, st in enumerate(rest):
        n, head, deck, reg, cert = st
        r, c = divmod(idx, cols)
        x0 = gx0 + c * (cw + gap); y0 = gy0 + r * (ch + gap)
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=CARD, outline=LINE, width=1)
        d.rectangle([x0, y0, x0 + cw, y0 + 5], fill=RCOL[reg])
        badge(d, x0 + 6, y0 + 10, n, cert, scale=0.62)
        hl = wrap(d, head, font(10, True), cw - 12)
        if len(hl) > 2:
            cut += 1
        for i, ln in enumerate(hl[:2]):
            d.text((x0 + 6, y0 + 31 + i * 12), ln, font=font(10, True), fill=INK)
        d.text((x0 + 6, y0 + 58), reg, font=font(8, True), fill=RCOL[reg])
    img = img.resize((1024, 640), Image.LANCZOS)
    img.save(OUT, "PNG")
    print("stories=%d regions=%d decks_cut=%d out=%s" % (len(STORIES), len(set(s[3] for s in STORIES)), cut, OUT))
    print("size=%dx%d" % img.size)

if __name__ == "__main__":
    main()
