#!/usr/bin/env python3
"""Draw the news-image-20261128 entry: one 1024x1024 newspaper front page
summing up Saturday 28 November 2026.

Every story below was reported on 28 November 2026 (wire and news-site
reports read on 29 November 2026). The picture is drawn with PIL only,
deterministically: same code, same bytes.
"""

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 247, 240)
INK = (24, 26, 34)
ACCENT = (163, 32, 40)
MUTED = (96, 100, 112)
RULE = (24, 26, 34)
TAG_BG = (24, 26, 34)
TAG_FG = (250, 247, 240)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


LEADS = [
    ("AFGHAN SCHOOL BLAST KILLS 7, HURTS 90+",
     "Explosion at a mining-explosives depot beside a middle school in Asadabad, Kunar; officials blame negligence."),
    ("DRONE WAR: RUSSIA CLAIMS 1,246 DOWNED",
     "Moscow's record claim is unverified; Kyiv says Russia launched 162 drones, proposes a Black Sea ceasefire; at least 9 killed in Ukraine."),
    ("TAIWAN VOTES AS CHINA SENDS 33 WARPLANES",
     "Local elections in 22 cities and counties, plus a nuclear-free referendum; Taipei's mayor is re-elected."),
    ("GERMANY PASSES RECORD EUR 556BN BUDGET",
     "Bundestag votes 317-260 for 2027, with EUR 210.4bn in new borrowing, the second-highest since World War Two."),
]

BRIEFS = [
    ("SAUDI", "Air defences intercept Houthi cruise missile aimed at Riyadh."),
    ("GAZA", "Israeli strike kills 2 MSF staff outside clinic; 17 MSF staff dead."),
    ("ISRAEL", "Netanyahu offers rotating premiership with Eisenkot."),
    ("MECCA PACT", "Turkiye, Pakistan, Saudi hold 2nd defence committee in Islamabad."),
    ("USA", "400,000+ still without power after Thanksgiving storm."),
    ("USA", "United Fidelity Bank seized, biggest bank failure since 2024."),
    ("SPAIN", "Snap election Sunday; polls put People's Party ahead."),
    ("SPAIN", "14 migrants found dead on boat off Canary Islands."),
    ("AUSTRALIA", "Conservatives win Victoria landslide, end 12 years of Labor."),
    ("N. ZEALAND", "Final count deadlocks parliament, 65 of 130 seats."),
    ("MYANMAR", "30 killed in airstrikes Saturday; 3-day toll reaches 60."),
    ("KENYA", "Cult leader Mackenzie guilty of manslaughter of 123 followers."),
    ("PERU", "Air Force helicopter crash kills 8; pilot sole survivor."),
    ("PERU", "Waist-high floods; national emergencies over weather."),
    ("ARGENTINA", "Congress bars central bank printing money for government."),
    ("CANADA", "Top court upholds Quebec ban on religious symbols."),
    ("CANADA", "Prosecutors seek 25 years for suicide-poison seller."),
    ("COSTA RICA", "Bars UN rapporteur Albanese over alleged terror links."),
    ("UN", "Peacekeepers prepare to leave southern Lebanon."),
    ("HUNGER", "UN warns hunger deepens as war, fuel costs, aid cuts collide."),
    ("WHO", "Sounds alarm as measles fight falters: 'it is back'."),
    ("UKRAINE", "Laser downs Russian drone for first time."),
    ("RUSSIA", "Extends jet-fuel export ban to 31 March 2027."),
    ("CYBER", "US military says systems secure after Air Force hack reports."),
    ("TECH", "OpenAI countersues Apple over trade secrets."),
    ("TECH", "Amazon workers strike in 20+ countries through Cyber Monday."),
    ("BANKS", "Lloyds and Bank of Scotland apps hit by major outage."),
    ("INDIA", "Police rescue 164 foreigners trafficked for cyber fraud."),
    ("INDIA", "Jaishankar calls for stronger Indian Ocean maritime security."),
    ("JAPAN", "Births rise for first time in 11 years."),
    ("JAPAN", "To revise AI law to introduce penalties."),
    ("SCIENCE", "Deepest explosive volcanic eruption evidence in Pacific trench."),
    ("SPACE", "SpaceX wins approval for up to 1m AI data-centre satellites."),
    ("FOOTBALL", "Palmeiras win Copa Libertadores; Sosa sinks Estudiantes."),
    ("FOOTBALL", "Man Utd 0-4 Brentford in Pochettino's Old Trafford debut."),
    ("F1", "Russell takes Qatar GP pole; Mercedes lock out front row."),
    ("TENNIS", "Spain sweep Britain; face Italy in Davis Cup final."),
    ("TENNIS", "Sinner ruled out of 2027 Australian Open after knee surgery."),
    ("NBA", "Spurs rally from 20 down, beat Lakers 99-96 in NBA Cup."),
    ("MLS", "Columbus Crew knock out Messi's Inter Miami in 92nd minute."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26

    # Masthead
    d.rectangle([M, M, W - M, M + 6], fill=ACCENT)
    d.text((W / 2, M + 14), "THE DAY IN BRIEF", font=font(SERIF_B, 50), fill=INK, anchor="ma")
    d.text((W / 2, M + 76), "SATURDAY · 28 NOVEMBER 2026", font=font(SANS_B, 28), fill=ACCENT, anchor="ma")
    d.text((W / 2, M + 112), "One day of world news, as reported that day", font=font(SANS, 16), fill=MUTED, anchor="ma")
    y = M + 140
    d.line([M, y, W - M, y], fill=RULE, width=3)
    y += 12

    # Lead stories, two columns
    col_w = (W - 2 * M - 24) // 2
    lead_h_f = font(SERIF_B, 23)
    lead_b_f = font(SANS, 17)
    col_y = [y, y]
    for i, (head, deck) in enumerate(LEADS):
        c = i % 2
        x = M + c * (col_w + 24)
        cy = col_y[c]
        for line in wrap(d, head, lead_h_f, col_w):
            d.text((x, cy), line, font=lead_h_f, fill=INK)
            cy += 27
        for line in wrap(d, deck, lead_b_f, col_w):
            d.text((x, cy), line, font=lead_b_f, fill=(52, 56, 68))
            cy += 21
        col_y[c] = cy + 10
    y = max(col_y) + 2
    d.line([M, y, W - M, y], fill=RULE, width=2)
    y += 10

    # Briefs in four columns with region tags
    tag_f = font(SANS_B, 10.5)
    brief_f = font(SANS, 13)
    bcol_w = (W - 2 * M - 3 * 16) // 4
    # Greedy balance: each brief goes to the currently shortest column,
    # estimated by wrapped line count.
    cols = [[], [], [], []]
    heights = [0, 0, 0, 0]
    for tag, text in BRIEFS:
        tw = d.textlength(tag, font=tag_f) + 9
        est = 16 + 15 * max(0, len(wrap(d, text, brief_f, bcol_w - tw - 6)) - 1) + 4
        c = heights.index(min(heights))
        cols[c].append((tag, text))
        heights[c] += est
    bottoms = []
    for c in range(4):
        x = M + c * (bcol_w + 16)
        cy = y
        for tag, text in cols[c]:
            tw = d.textlength(tag, font=tag_f) + 9
            d.rounded_rectangle([x, cy, x + tw, cy + 15], radius=3, fill=TAG_BG)
            d.text((x + 4.5, cy + 2), tag, font=tag_f, fill=TAG_FG)
            lines = wrap(d, text, brief_f, bcol_w - tw - 6)
            if lines:
                d.text((x + tw + 6, cy + 1), lines[0], font=brief_f, fill=INK)
            cy += 16
            for line in lines[1:]:
                d.text((x, cy), line, font=brief_f, fill=INK)
                cy += 15
            cy += 3
        bottoms.append(cy)

    # Footer
    fy = H - M - 36
    d.line([M, fy, W - M, fy], fill=RULE, width=2)
    foot_f = font(SANS, 14)
    d.text((W / 2, fy + 8), "Reports of Saturday 28 November 2026 · wire and news-site reporting read 29 November 2026",
           font=foot_f, fill=MUTED, anchor="ma")
    d.text((W / 2, fy + 27), "A school blast in Afghanistan, a drone war over Ukraine, Taiwan voting under warplanes, a record German budget.",
           font=foot_f, fill=MUTED, anchor="ma")

    print("briefs bottoms:", bottoms, "footer at", fy)
    img.save("entry.png", optimize=True)
    print("wrote entry.png")


if __name__ == "__main__":
    main()
