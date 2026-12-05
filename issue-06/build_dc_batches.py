#!/usr/bin/env python3
"""
The Citadel Chronicle — Issue No. 06 DesignCraft Layout Generator (v7)
- Zero outer page border (explicit stroke="[None]" on all unstroked rects/images)
- Expanded margins (ML=24, MR=24, MT=15, MB=14) for +25.7pt width & +13.5pt height
- Larger readable body & box typography, enlarged photos/woodcuts, zero dead voids
- Lossless 2x sharpened PNG plates for crisp print PDF output (compressImages=false)
"""
import json
import os
import re

OUT_DIR = "/home/don/.gemini/antigravity-cli/brain/d2ea041c-536a-4760-a7be-2d80334f2f23/scratch/dc_batches_v7"
ADS_DIR = "/home/don/.gemini/antigravity-cli/brain/d2ea041c-536a-4760-a7be-2d80334f2f23/scratch/ads_hires"
os.makedirs(OUT_DIR, exist_ok=True)

# A4 Page constants in points (expanded printable margins)
PW = 595.2755905511812
PH = 841.8897637795277
ML = 24.0    # ~8.5mm (was 36.85pt)
MR = 24.0    # ~8.5mm (was 36.85pt)
MT = 15.0    # ~5.3mm
MB = 14.0    # ~4.9mm
CW = PW - ML - MR  # 547.2756 pt usable content width


def parse_inline_markup(raw_text):
    pattern = re.compile(r'(\*\*.*?\*\*|!!.*?!!|__.*?__|\*.*?\*|`.*?`)')
    plain_parts = []
    spans = []
    byte_pos = 0
    last_idx = 0

    def record_thai_spans(txt, base_byte):
        i = 0
        b_off = 0
        while i < len(txt):
            ch = txt[i]
            ch_b = len(ch.encode('utf-8'))
            if '\u0E00' <= ch <= '\u0E7F':
                j = i + 1
                run_b = ch_b
                while j < len(txt) and '\u0E00' <= txt[j] <= '\u0E7F':
                    run_b += len(txt[j].encode('utf-8'))
                    j += 1
                spans.append((base_byte + b_off, base_byte + b_off + run_b, "ThaiSpan"))
                b_off += run_b
                i = j
            else:
                b_off += ch_b
                i += 1

    for m in pattern.finditer(raw_text):
        if m.start() > last_idx:
            seg = raw_text[last_idx:m.start()]
            record_thai_spans(seg, byte_pos)
            plain_parts.append(seg)
            byte_pos += len(seg.encode('utf-8'))
        token = m.group(0)
        if token.startswith('**') and token.endswith('**'):
            inner, cstyle = token[2:-2], "BoldSpan"
        elif token.startswith('!!') and token.endswith('!!'):
            inner, cstyle = token[2:-2], "CrimsonBoldSpan"
        elif token.startswith('__') and token.endswith('__'):
            inner, cstyle = token[2:-2], "CrimsonItalicSpan"
        elif token.startswith('*') and token.endswith('*'):
            inner, cstyle = token[1:-1], "ItalicSpan"
        elif token.startswith('`') and token.endswith('`'):
            inner, cstyle = token[1:-1], "CodeSpan"
        else:
            inner, cstyle = token, None

        b_len = len(inner.encode('utf-8'))
        if cstyle and b_len > 0:
            spans.append((byte_pos, byte_pos + b_len, cstyle))
        record_thai_spans(inner, byte_pos)
        plain_parts.append(inner)
        byte_pos += b_len
        last_idx = m.end()

    if last_idx < len(raw_text):
        tail = raw_text[last_idx:]
        record_thai_spans(tail, byte_pos)
        plain_parts.append(tail)

    return "".join(plain_parts), spans


class BatchBuilder:
    def __init__(self):
        self.cmds = []

    def add(self, command, params=None):
        self.cmds.append({"command": command, "params": params or {}})
        return len(self.cmds) - 1

    def add_rect(self, spread, rect, fill="[None]", stroke="[None]", stroke_weight=1.0):
        idx = self.add("frame.create", {
            "spread": spread,
            "rect": [round(v, 2) for v in rect],
            "content": "unassigned"
        })
        if fill != "[None]":
            self.add("object.fill", {"ids": [f"${idx}.id"], "swatch": fill})
        else:
            self.add("object.fill", {"ids": [f"${idx}.id"], "swatch": "[None]"})
        if stroke != "[None]":
            self.add("object.stroke", {"ids": [f"${idx}.id"], "swatch": stroke, "weight": stroke_weight})
        else:
            # Explicitly clear DesignCraft's default 1pt black stroke!
            self.add("object.stroke", {"ids": [f"${idx}.id"], "swatch": "[None]", "weight": 0})
        return idx

    def add_line(self, spread, a, b, swatch="InkBlack", weight=1.0, dashed=False):
        idx = self.add("line.create", {
            "spread": spread,
            "a": [round(a[0], 2), round(a[1], 2)],
            "b": [round(b[0], 2), round(b[1], 2)]
        })
        stroke_params = {"ids": [f"${idx}.id"], "swatch": swatch, "weight": weight}
        if dashed:
            stroke_params["type"] = {"kind": "dashed", "pattern": [2, 2]}
        self.add("object.stroke", stroke_params)
        return idx

    def add_image(self, spread, rect, path, fit_mode="fitProportionally", stroke="[None]", stroke_weight=0.75):
        idx = self.add("frame.create", {
            "spread": spread,
            "rect": [round(v, 2) for v in rect],
            "content": "graphic"
        })
        if stroke != "[None]":
            self.add("object.stroke", {"ids": [f"${idx}.id"], "swatch": stroke, "weight": stroke_weight})
        else:
            self.add("object.stroke", {"ids": [f"${idx}.id"], "swatch": "[None]", "weight": 0})
        self.add("place.load", {"path": path, "embed": False})
        self.add("place.drop", {"frame": f"${idx}.id"})
        self.add("object.fit", {"mode": fit_mode, "ids": [f"${idx}.id"]})
        return idx

    def add_rich_text(
        self, spread, rect, paragraphs,
        columns=1, gutter=11, column_rule=False,
        inset=0, fill="[None]", stroke="[None]", stroke_weight=1.0,
        vertical_just="top", optical_margin=False, size_override=None, leading_override=None,
        align_override=None, space_after_override=None, thread_to=None
    ):
        plain_paras = []
        para_ranges = []
        all_spans = []
        cur_byte = 0

        expanded = []
        for p_style, raw in paragraphs:
            for line in raw.split("\n"):
                expanded.append((p_style, line))

        for p_style, raw in expanded:
            plain, spans = parse_inline_markup(raw)
            p_bytes = len(plain.encode('utf-8'))
            para_ranges.append((cur_byte, cur_byte + p_bytes, p_style))
            for sb, eb, cs in spans:
                all_spans.append((cur_byte + sb, cur_byte + eb, cs))
            plain_paras.append(plain)
            cur_byte += p_bytes + 1

        full_text = "\n".join(plain_paras)
        f_idx = self.add("frame.create", {
            "spread": spread,
            "rect": [round(v, 2) for v in rect],
            "content": "text",
            "text": full_text
        })

        if fill != "[None]":
            self.add("object.fill", {"ids": [f"${f_idx}.id"], "swatch": fill})
        if stroke != "[None]":
            self.add("object.stroke", {"ids": [f"${f_idx}.id"], "swatch": stroke, "weight": stroke_weight})
        else:
            self.add("object.stroke", {"ids": [f"${f_idx}.id"], "swatch": "[None]", "weight": 0})

        tf_opts = {"ids": [f"${f_idx}.id"], "verticalJustification": vertical_just}
        if inset:
            tf_opts["inset"] = inset
        if columns > 1:
            tf_opts["columns"] = columns
            tf_opts["gutter"] = gutter
            if column_rule:
                tf_opts["columnRule"] = True
                tf_opts["columnRuleWeight"] = 0.6
                tf_opts["columnRuleColor"] = "RuleGray"
        self.add("object.textFrameOptions", tf_opts)

        for p_start, p_end, p_style in para_ranges:
            self.add("text.select", {"story": f"${f_idx}.story", "anchor": p_start, "focus": p_start})
            self.add("style.paragraph.apply", {"name": p_style, "clearOverrides": True})
            p_ovr = {}
            if align_override:
                p_ovr["align"] = align_override
            if space_after_override is not None and p_style in ("BodyP", "BodyDropCapP", "BodyFlushP", "BoxBodyP", "WireBodyP"):
                p_ovr["spaceAfter"] = space_after_override
            if p_ovr:
                self.add("type.para", {"attrs": p_ovr})

            if (size_override or leading_override) and p_style in ("BodyP", "BodyDropCapP", "BodyFlushP", "BoxBodyP", "WireBodyP"):
                if p_end > p_start:
                    self.add("text.select", {"story": f"${f_idx}.story", "anchor": p_start, "focus": p_end})
                    attrs = {}
                    if size_override:
                        attrs["size"] = size_override
                    if leading_override:
                        attrs["leading"] = {"kind": "points", "value": leading_override}
                    self.add("type.char", {"attrs": attrs})

        for s_start, s_end, c_style in all_spans:
            self.add("text.select", {"story": f"${f_idx}.story", "anchor": s_start, "focus": s_end})
            self.add("style.character.apply", {"name": c_style})

        if optical_margin:
            self.add("story.options", {"frame": f"${f_idx}.id", "opticalMargin": True, "opticalMarginSize": 9.5})

        return f_idx


def add_page_chrome(b, spread, x_off, page_num, section_label, footer_right, is_cover=False):
    # Full-bleed NewsprintBg with ZERO stroke!
    b.add_rect(spread, [x_off, 0, x_off + PW, PH], fill="NewsprintBg", stroke="[None]")
    lx = x_off + ML
    rx = x_off + PW - MR

    if not is_cover:
        b.add_rich_text(spread, [lx, 14.5, lx + 220, 26], [("ChromeMonoP", "THE CITADEL CHRONICLE • SAT 5 DEC 2026")], align_override="left")
        b.add_rich_text(spread, [lx + 175, 14.5, rx - 80, 26], [("ChromeMonoP", section_label)], align_override="center")
        b.add_rich_text(spread, [rx - 80, 14.5, rx, 26], [("ChromeMonoP", f"PAGE {page_num} OF 8")], align_override="right")
        b.add_line(spread, [lx, 27.5], [rx, 27.5], swatch="InkBlack", weight=1.0)

    b.add_line(spread, [lx, 816], [rx, 816], swatch="InkBlack", weight=0.75)
    b.add_rich_text(spread, [lx, 819, lx + 195, 832], [("ChromeMonoP", "THE CITADEL CHRONICLE • ISSUE NO. 06")], align_override="left")
    b.add_rich_text(spread, [lx + 175, 819, rx - 175, 832], [("ChromeMonoP", "BLOCK HEIGHT: 978,859 • 1–2 SAT/vB")], align_override="center")
    b.add_rich_text(spread, [rx - 185, 819, rx, 832], [("ChromeMonoP", footer_right)], align_override="right")


def save_script(name, b):
    lines = [f"{c['command']} {json.dumps(c['params'], ensure_ascii=False, separators=(',', ':'))}" for c in b.cmds]
    txt = "\n".join(lines)
    p = f"{OUT_DIR}/{name}.script"
    with open(p, "w", encoding="utf-8") as f:
        f.write(txt)
    print(f"Wrote {name}.script ({len(b.cmds)} cmds, {len(txt)} bytes)")


def build_spread_0():
    """PAGE 1 — FRONT COVER"""
    b = BatchBuilder()
    add_page_chrome(b, 0, 0.0, 1, "FRONT COVER", "PAGE 1 OF 8 (FRONT COVER)", is_cover=True)
    lx, rx = ML, PW - MR  # 24.0 .. 571.28

    # --- MASTHEAD & EARS (y = 16..86) ---
    b.add_rich_text(
        0, [lx, 16, lx + 122, 86],
        [
            ("EarMonoP", "**MEMPOOL DISPATCH**"),
            ("EarMonoP", "**BLOCK:** 978,859"),
            ("EarMonoP", "**FEES:** 1–2 SAT/vB"),
            ("EarMonoP", "**HASH:** 968 EH/s"),
            ("EarMonoP", "**HALVING:** +959 DAYS"),
            ("EarMonoP", "*ZERO-CONF CLEARING*")
        ],
        fill="BoxCream", stroke="InkBlack", stroke_weight=1.0, inset=[4, 5, 4, 5]
    )
    b.add_line(0, [lx + 4, 29.5], [lx + 118, 29.5], swatch="InkBlack", weight=0.8)

    b.add_rich_text(0, [lx + 128, 16, rx - 128, 54], [("MastheadP", "The Citadel Chronicle")])

    divider_svg = '<svg width="260" height="9" viewBox="0 0 260 9"><line x1="0" y1="4.5" x2="98" y2="4.5" stroke="#0d0c0a" stroke-width="1.1"/><rect x="98" y="1.5" width="12" height="6" rx="3" fill="none" stroke="#0d0c0a" stroke-width="1.1"/><line x1="110" y1="4.5" x2="124" y2="4.5" stroke="#0d0c0a" stroke-width="1.4"/><circle cx="130" cy="4.5" r="3" fill="#0d0c0a"/><line x1="136" y1="4.5" x2="150" y2="4.5" stroke="#0d0c0a" stroke-width="1.4"/><rect x="150" y="1.5" width="12" height="6" rx="3" fill="none" stroke="#0d0c0a" stroke-width="1.1"/><line x1="162" y1="4.5" x2="260" y2="4.5" stroke="#0d0c0a" stroke-width="1.1"/></svg>'
    b.add("edit.pasteSvg", {"svg": divider_svg, "spread": 0, "at": [PW / 2, 59.5]})

    b.add_rich_text(
        0, [lx + 126, 67, rx - 126, 84],
        [("TaglineP", "COLD STORAGE, HOT TAKES • CITADELCHRONICLE.COM • EST. 2026")]
    )

    b.add_rich_text(
        0, [rx - 122, 16, rx, 86],
        [
            ("EarMonoP", "**TAVERN INDEX**"),
            ("EarMonoP", "**ROAST:** Tamarind Wood"),
            ("EarMonoP", "**GUARD:** Daeng + 9 Pups"),
            ("EarMonoP", "**FIAT VALUE:** ZERO"),
            ("EarMonoP", "**SETTLEMENT:** INSTANT"),
            ("EarMonoP", "*100% BEARER ASSET*")
        ],
        fill="BoxCream", stroke="InkBlack", stroke_weight=1.0, inset=[4, 5, 4, 5]
    )
    b.add_line(0, [rx - 118, 29.5], [rx - 4, 29.5], swatch="InkBlack", weight=0.8)

    # Dateline Bar (y = 90..107)
    b.add_line(0, [lx, 90], [rx, 90], swatch="InkBlack", weight=1.8)
    b.add_rich_text(0, [lx, 92.5, lx + 310, 105.5], [("EarMonoP", "**VOL. XXI • NO. 06** • BLOCK: **978,859** • SATURDAY, 5 DECEMBER 2026")], align_override="left")
    b.add_rich_text(0, [rx - 235, 92.5, rx, 105.5], [("EarMonoP", "DOUBLE A3 8-PAGE BOOKLET • BANGKOK // PATHUM THANI")], align_override="right")
    b.add_line(0, [lx, 107.5], [rx, 107.5], swatch="InkBlack", weight=1.8)

    # Lead Banner (y = 111..187)
    b.add_rich_text(
        0, [lx, 111, rx, 187],
        [
            ("KickerCenterP", "• BITCOIN THAILAND 2026 • SAMYAN MITRTOWN HALL • 1,448 ATTEND •"),
            ("HeadlineHeroP", "NOT JUST ESPRESSO: THREE BARISTAS LEAD AS 1,448 REBELS PACK SAMYAN MITRTOWN"),
            ("DeckMonoCenterP", "MONTHS OF PREPARATION • TWO DAYS • 3 CITADEL BARISTAS EMCEEING & TEACHING • DOUBLE 2023/2024 TURNOUT")
        ]
    )
    b.add_line(0, [lx, 189], [rx, 189], swatch="InkBlack", weight=1.5)

    # Main 2-Zone Grid (Left 24..392 | Rule 398 | Right 404..571.28)
    b.add_line(0, [398, 193], [398, 812], swatch="InkBlack", weight=1.0)

    # Enlarged Hero Crowd Photo (w=358pt -> h=238.4pt exact 3:2)
    b.add_rect(0, [lx, 193, 392, 452], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_image(0, [lx + 5, 198, 387, 436.4], f"{ADS_DIR}/btc2026_crowd_hero.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(
        0, [lx + 5, 438, 387, 450.5],
        [("CaptionMonoP", "PLATE 1: 1,448 REBELS IN THE HALL — Ajarn Tum, Maniporn & crowd, Samyan Mitrtown")]
    )

    # Lead Copy (y = 458..812, 2 cols, larger 9.15/11.05!)
    lead_paras = [
        ("BodyDropCapP", "Months of preparation. Two packed days at Samyan Mitrtown Hall. **1,448 attendees**. And at the centre of the action—emceeing, speaking on panels, and running standing-room-only workshops—**three Citadel Coffee baristas**. What? You thought our baristas only pulled a decent espresso?"),
        ("BodyP", "While Bangkok’s financial establishment nursed another round of macro anxieties, **Bitcoin Thailand 2026** more than doubled the attendance of **2023 and 2024**—turning the hall into what barista **Tendou** summed up afterwards as *\"the biggest gathering of rebels in the history of the country.\"*"),
        ("SubheadP", "Tendou: The 8:00 AM Roll Call & Proof of Roots"),
        ("BodyFlushP", "For Tendou, working both sides of the stage microphone, the real tell was not merely the headcount—it was the clock. *\"Who holds an event at eight o’clock on a weekend morning?\"* he asked afterwards. Yet when the opening session began at **8:00 AM**, the room was full."),
        ("BodyP", "Polling the crowd from the front, Tendou asked first-timers to raise their hands; rows right across the front and centre went up. Then he asked who had travelled from outside Bangkok—and nearly as many hands rose again. The community has clearly taken root beyond the capital, and it wakes up early."),
        ("SubheadP", "Terng: Chaos, Conviction & End of Alternatives"),
        ("BodyFlushP", "Out on the floor, barista **Terng** called the two-day marathon *\"chaotic, yet a huge experience\"*—echoing surprise at how many newcomers walked through the doors. In past cycles, rookies chased quick speculative gains. Today the mood has sobered: people see that equities and even gold cannot be fully trusted, and arrive ready to study Bitcoin because there is quite simply no other alternative left."),
        ("SubheadP", "Standing Room Only: Techin on Dice & Entropy"),
        ("BodyFlushP", "While seats remained in the Main Hall and the Citadel Stage held a quieter pace, barista **Techin’s** morning workshop packed out standing-room-only. Caught genuinely off guard by intense curiosity over how dice entropy creates a seed phrase—and how to roll sovereign keys offline without hardware wallets—Techin carried that momentum onto a Day 2 panel with **Tendou, Omi**, and **P’Jingjo**, moderated by **Isara**."),
        ("BodyP", "Across thirty rapid-fire topics, one simple question lingered: *What is a Bitcoiner?* Rather than a label, it is a shared commitment to truth. Conferences, clips, books, and broadsheets all feed the same on-ramp for builders. Bitcoin’s technical resilience lives in validating nodes, yet its human network depends on educators: **dedicate yourself to the community, and you are the node.**")
    ]
    b.add_rich_text(
        0, [lx, 458, 392, 812],
        lead_paras,
        columns=2, gutter=11.0, column_rule=True, optical_margin=True,
        size_override=9.15, leading_override=11.05, space_after_override=2.5
    )

    # Right Rail (x = 404..571.28)
    rx0, rx1 = 404, rx
    b.add_rect(0, [rx0, 193, rx1, 476], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(0, [rx0 + 5, 198, rx1 - 5, 211], fill="CrimsonInk")
    b.add_rich_text(0, [rx0 + 5, 199.5, rx1 - 5, 210.5], [("BannerBarP", "INSIDE THIS ISSUE")])
    b.add_rich_text(
        0, [rx0 + 6, 216, rx1 - 6, 472],
        [
            ("BoxBodyP", "!!PAGE 2 • SOVEREIGN MIND:!! *Mass Psychosis*—Dr. Atapol on fear vs. verification, plus **Ajarn Khing’s Dec 12 Clinic**."),
            ("BoxBodyP", "!!PAGE 3 • QUANTUM & TRAVEL RULE:!! *Bitcoin Is Dead Again*—why $43k rinsed speculators while rules leak public keys *(Plate 2)*."),
            ("BoxBodyP", "!!PAGE 4 • COMPUTING & CRYPTO:!! *Pocket-Sized Anguish*—Android & PGPony lap desktop Linux for RFC 9980 v6 *(Plate 3)*."),
            ("BoxBodyP", "!!PAGE 5 • EAST ASIA DISPATCH:!! *Mushrooms, Mycelium & Hangul*—Seoul’s divided scene & 50-year roots *(Plate 4)*."),
            ("BoxBodyP", "!!PAGE 6 • SEOUL TECH & BOOKS:!! *50,000 vs. 5,000*—Origin House translators, Nifty, Waxwing’s LN-GAP & P’Jim."),
            ("BoxBodyP", "!!PAGE 7 • 0-CONF WIRE & ROASTERY:!! ETF exits, SET paper funds, Gold bruises & Citadel guard-dog ads."),
            ("BoxBodyP", "!!PAGE 8 • THOUGHTS FROM THE EDITOR:!! Don, Aom & Jim at Mitrtown: Thai BOI seals in Vietnam.")
        ],
        size_override=7.75, leading_override=9.55, space_after_override=2.4
    )

    b.add_rect(0, [rx0, 483, rx1, 638], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_rich_text(
        0, [rx0 + 6, 489, rx1 - 6, 634],
        [
            ("KickerP", "• SATHORN CURRENCY BAROMETER"),
            ("EarMonoP", "**• 1 BITCOIN:** ฿1,531,340 / $45,066"),
            ("EarMonoP", "**• 1 SAT:** ฿0.0153 (65 SATS = ฿1)"),
            ("EarMonoP", "**• QUANTUM EXPOSED:** ~2.3M BTC"),
            ("EarMonoP", "**• DEC 3 ETF EXIT:** -$715.6M (1-DAY)"),
            ("EarMonoP", "**• USD / THB:** ฿33.98 / $1.00"),
            ("CaptionP", "“Dedicating yourself to the community means you are the node.” — **BTC2026**")
        ]
    )

    b.add_rect(0, [rx0, 645, rx1, 812], fill="BoxCream", stroke="InkBlack", stroke_weight=1.0)
    b.add_rect(0, [rx0 + 5, 650, rx1 - 5, 663], fill="InkBlack")
    b.add_rich_text(0, [rx0 + 5, 651.5, rx1 - 5, 662.5], [("BannerBarP", "STOP PRESS • 0-CONF TELEGRAPH")])
    b.add_rich_text(
        0, [rx0 + 6, 668, rx1 - 6, 808],
        [
            ("BoxBodyP", "**NSA / ANTHROPIC TREMORS:** Theoretical lattice math paper + US advisory triggered $3.6bn in liquidations past $42.7k before snapping back above $45k."),
            ("BoxBodyP", "**CITADEL GUARD DETAIL:** Daeng & all nine puppies have permanently graduated to patrol the compound perimeter."),
            ("BoxBodyP", "**DEC 12 CLINIC:** Ajarn Khing moves passphrase & multisig into his foundational wallet class (p. 2).")
        ],
        size_override=8.1, leading_override=9.85, space_after_override=2.8
    )

    save_script("spread0_p1", b)


def build_spread_1():
    """SPREAD 1 — PAGE 2 (LEFT) & PAGE 3 (RIGHT)"""
    b = BatchBuilder()
    # --- PAGE 2 (x_off = 0) ---
    add_page_chrome(b, 1, 0.0, 2, "SOVEREIGN MIND & BITCOIN THAILAND 2026", "PAGE 2 OF 8 (SOVEREIGN MIND)")
    lx, rx = ML, PW - MR  # 24.0 .. 571.28

    b.add_rich_text(
        1, [lx, 32, rx, 102],
        [
            ("KickerP", "• SOVEREIGN MIND • BITCOIN THAILAND CONFERENCE 2026"),
            ("HeadlineArticleP", "THE CURE FOR MASS PSYCHOSIS: WHY VERIFYING BEATS THE HERD IN AN AGE OF FEAR"),
            ("DeckP", "Chulalongkorn Hospital psychiatrist Dr. Atapol Na Pattalung on Covid-19, 9/11’s unasked questions, and why a packed dice-entropy workshop gave him genuine hope.")
        ]
    )
    b.add_line(1, [lx, 104], [rx, 104], swatch="InkBlack", weight=1.4)

    # Vertical rule separating Left 2-col story (24..360) from Right Rail Ads (372..571.28)
    b.add_line(1, [366, 109], [366, 812], swatch="InkBlack", weight=1.0)

    # Enlarged Stage Photo Box (w=326pt -> h=216.8pt!)
    b.add_rect(1, [lx, 109, 360, 351], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_image(1, [lx + 5, 114, 355, 330.8], f"{ADS_DIR}/dr_atapol_psychosis_btc2026.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(
        1, [lx + 5, 333, 355, 349.5],
        [("CaptionP", "PLATE 2A: Dr. Atapol Na Pattalung on “Fixed False Belief” in his crimson Stay Humble haori.")]
    )

    p2_paras = [
        ("BodyDropCapP", "In the world of Bitcoin, the first commandment is short and uncompromising: **don’t trust, verify**. Outside those doors, however, daily life runs on the exact opposite operating system."),
        ("BodyP", "Addressing a packed hall at **Bitcoin Thailand Conference 2026**—clad in a crimson *Stay Humble* haori over grey linen—**Dr. Atapol Na Pattalung** of Chulalongkorn Hospital’s Department of Psychiatry turned the diagnostic lens of clinical medicine onto the modern citizen. Standing before slides defining *Psychosis* as a **fixed, false belief** paired with **illogical thinking**, he examined how authority manufactures obedience when citizens stop checking facts."),
        ("BodyP", "Whoever or whatever *\"they\"* may be, Dr. Atapol argued, the formula relies on the same pairing: fear blended with curated misinformation to produce misplaced trust."),
        ("BodyP", "**Covid-19** offered a textbook specimen. Fear of the unknown arrived hand in hand with a dangling hope—that ordinary life would be handed back on the sole condition of compliance. What was sold as public medicine acted as a stress-test, and a lever, herding populations toward a fake saviour."),
        ("BodyP", "Look back to **9/11**, he added, and the identical template repeats: terror, sharp us-versus-them tribalism, and a promise of safety for those who fall in line. Never mind the inexplicable free-fall rate of collapse, or the troubling fate of **World Trade Center Building 7**. *Why do we stop thinking? Why do we stop questioning? Why do we refuse to verify and settle for trusting?*"),
        ("BodyP", "Clinically, **psychosis** means clinging to a fixed falsehood immune to evidence; **mass psychosis** occurs when an entire populace is inducted into that delusion simultaneously."),
        ("BodyP", "Yet what struck Dr. Atapol hardest happened **away from his own stage**. In an era when younger generations scarcely read past a short scroll, how could a morning workshop on **randomness and dice entropy** draw standing room only? Walking the concourse, he found no feverish obsession with get-rich-quick schemes—only talk of community, freedom, and Bitcoin as the lone exit from a bleak fiat future."),
        ("BodyP", "How fitting that one of his final slides circled back to what it means to be **Thai** itself: **to be free**—a **sovereign individual**.")
    ]
    b.add_rich_text(
        1, [lx, 357, 360, 686],
        p2_paras,
        columns=2, gutter=11.0, column_rule=True, optical_margin=True,
        size_override=9.05, leading_override=10.95, space_after_override=2.4
    )

    # Tighter, Zero-Void Clinical Slide Notes Box (y=693..812)
    b.add_rect(1, [lx, 693, 360, 812], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(1, [lx + 5, 698, 355, 711], fill="InkBlack")
    b.add_rich_text(1, [lx + 5, 699.5, 355, 710.5], [("BannerBarP", "CLINICAL SLIDE NOTES • VERIFY DON’T TRUST")])
    b.add_rich_text(
        1, [lx + 7, 716, 353, 808],
        [
            ("BoxBodyP", "**DIAGNOSIS — PSYCHOSIS (วิกลจริต คือ ?):** A *Fixed False Belief* (**เชื่อเรื่องไม่จริงอย่าง “ฝังใจ”**) coupled with *Illogical Thinking* (**คิดไม่เป็น ตรรกะ**)."),
            ("BoxBodyP", "**THE SOCIAL VECTOR:** Engineered panic + artificial scarcity + conditional promises of normalcy until compliance overrides personal verification."),
            ("BoxBodyP", "**THE SAMYAN ANTIDOTE:** A Saturday dice-entropy workshop stood room-only—young Thais choosing cryptographic proof, community, and personal sovereignty over quick fiat riches.")
        ],
        size_override=8.45, leading_override=10.45, space_after_override=3.4
    )

    # Right Rail on Page 2 (x = 372..571.28, w=199.28pt)
    rx0, rx1 = 372, rx
    b.add_rect(1, [rx0, 109, rx1, 484], fill="BoxCream", stroke="InkBlack", stroke_weight=1.3)
    b.add_rect(1, [rx0 + 5, 114, rx1 - 5, 127], fill="CrimsonInk")
    b.add_rich_text(1, [rx0 + 5, 115.5, rx1 - 5, 126.5], [("BannerBarP", "RIGHT SHIFT • NEW-NORMAL HARDWARE WALLET")])
    b.add_image(1, [rx0 + 6, 131, rx1 - 6, 318], f"{ADS_DIR}/aj_khing_new_normal_hw.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.8)
    b.add_rich_text(
        1, [rx0 + 6, 323, rx1 - 62, 480],
        [
            ("HeadlineSubP", "SINGLE-SIG • PASSPHRASE • MULTISIG"),
            ("BoxBodyP", "**SAT 12 DEC 2026 • CDC FOUNDATION.** Fresh off #BTC2026’s overflow multisig clinic, **Ajarn Khing** overhauls his 6-run starter for the AI-exploit era: trusting one device isn’t enough."),
            ("BoxBodyP", "Go from beginner single-sig to paranoid multisig in 1 day. Bring just **one hardware signer** (pair with hot wallet or classmates). *Nong Kha is merely presenter; Khing teaches!*")
        ],
        size_override=7.75, leading_override=9.35, space_after_override=2.2
    )
    b.add_image(1, [rx1 - 58, 414, rx1 - 6, 466], f"{ADS_DIR}/aj_khing_course_qr.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(1, [rx1 - 60, 468, rx1 - 4, 481], [("CaptionMonoP", "SCAN TO BOOK")])

    b.add_rect(1, [rx0, 492, rx1, 812], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(1, [rx0 + 5, 497, rx1 - 5, 510], fill="InkBlack")
    b.add_rich_text(1, [rx0 + 5, 498.5, rx1 - 5, 509.5], [("BannerBarP", "UNHOSTED MATCHA THERAPY • UJI (100.-)")])
    b.add_image(1, [rx0 + 12, 515, rx1 - 12, 761], f"{ADS_DIR}/matcha_latte.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(
        1, [rx0 + 6, 765, rx1 - 6, 808],
        [("BoxBodyP", "**CEREMONIAL UJI MATCHA LATTE (100.-):** Whisked cold over pasture milk to soothe consecutive-translation vertigo. Does not cure Mass Psychosis, but pairs superbly with running a node.")],
        size_override=7.75, leading_override=9.35
    )

    # --- PAGE 3 (x_off = PW = 595.28) ---
    p3x = PW
    add_page_chrome(b, 1, p3x, 3, "MARKET & PROTOCOL • QUANTUM & TRAVEL RULE", "PAGE 3 OF 8 (MARKET & PROTOCOL)")
    lx3, rx3 = p3x + ML, p3x + PW - MR  # 619.28 .. 1166.55

    b.add_rich_text(
        1, [lx3, 32, rx3, 105],
        [
            ("KickerP", "• MARKET & PROTOCOL • ELLIPTIC CURVE FORENSICS"),
            ("HeadlineArticleP", "BITCOIN IS DEAD AGAIN — AND REGULATORS ARE HANDING QUANTUM THIEVES THE KEYS"),
            ("DeckP", "As Bitcoin tumbles toward $43,000 amid NSA and Anthropic cryptography panics, leveraged speculators get rinsed while Travel Rule mandates push holders into public-key exposure.")
        ]
    )
    b.add_line(1, [lx3, 107], [rx3, 107], swatch="InkBlack", weight=1.4)

    # Vertical rule separating Left 2-col main zone (p3x+24..p3x+392) from Right Rail (p3x+404..p3x+571.28)
    b.add_line(1, [p3x + 398, 112], [p3x + 398, 812], swatch="InkBlack", weight=1.0)

    # Enlarged Top Plate (w=358pt -> h=272.5pt exact 1135:864)
    b.add_rect(1, [lx3, 112, p3x + 392, 405], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_image(1, [lx3 + 5, 117, p3x + 387, 389.5], f"{ADS_DIR}/quantum_travel_rule_woodcut.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(
        1, [lx3 + 5, 391.5, p3x + 387, 403.5],
        [("CaptionMonoP", "PLATE 2B: COMPLIANCE THEATRE UNDER THE CLOCKWORK QUANTUM ENGINE")]
    )

    p3_paras = [
        ("BodyDropCapP", "Bitcoin is dead again. At the time of writing it hovers around **$43,000**—well below its $60,000 floor and a long fall from dizzying heights only months ago. The culprit? A collision between Silicon Valley cryptanalysis and Washington panic. Anthropic disclosed theoretical research showing an unreleased Claude model uncovering optimisations against *lattice-based* post-quantum algorithms—an attack of purely “galactic” computational cost. Days later, the US National Security Agency (NSA) issued an urgent advisory urging rapid migration to post-quantum standards. Markets failed to read past the headline: even though Bitcoin relies on elliptic curves rather than lattices, **$3.6 billion** in leveraged longs liquidated straight past $42,700 before bouncing."),
        ("BodyP", "Now let us breathe and think. In any system there are known unknowns and unknown unknowns. An AI finding an unforeseen flaw is an unknown unknown; if it happens, we react. Elliptic curve cryptography eventually falling to a sufficiently scaled quantum computer, however, is a *known*—the only unknown is **when**."),
        ("BodyP", "Yet apart from earliest Pay-to-Public-Key (`P2PK`) scripts, most Bitcoin rests in Pay-to-Public-Key-Hash (`P2PKH`) or `P2SH` outputs. In 2009–2011 (`P2PK`), your public key itself served as your address. Around 2011 Bitcoin shifted to `P2PKH`: your address became the cryptographic hash of your public key via `SHA-256`. While elliptic curves fall to Shor’s algorithm someday, `SHA-256` remains quantum-safe. Expose a raw public key, and future attackers can derive the private key; keep funds inside an unspent `P2PKH` hash, and the **H** keeps your public key hidden."),
        ("BodyP", "Under that lens, **1.7 million BTC** sit in early `P2PK` coins—including Satoshi’s—plus **0.6 million BTC** in reused `P2PKH` outputs whose unhashed keys leaked the instant they spent. Add **Taproot** (`P2TR`), and roughly **2.3 million BTC** stand exposed. Staggering? Yes. Fatal? Hardly."),
        ("BodyP", "What ought to keep people awake, however, is how **traders** are herded into the crosshairs by regulators. Under the **Travel Rule**, compliance desks force users withdrawing to self-custody to prove wallet ownership—often not via offline signatures, but by **moving coins on-chain**. Regulators compel cautious holders to strip off their `SHA-256` blindfold, dump their raw key onto the permanent ledger, and file their coins neatly onto future attackers’ hit-lists. Stupid—like the entire premise of control. Sweeping to a fresh address helps today, yet if compromised tomorrow it becomes a block-space footrace between you and the thief."),
        ("BodyP", "In the end, the washout is fitting. People who understand the protocol are calm: quantum attacks are not here yet, their `SHA-256` shields still hold, and 2.3 million exposed coins sit unmoved. It is over-leveraged, non-technical speculators who are panicking. **Everything is just as it should be.**")
    ]
    b.add_rich_text(
        1, [lx3, 411, p3x + 392, 812],
        p3_paras,
        columns=2, gutter=11.0, column_rule=True, optical_margin=True,
        size_override=9.35, leading_override=11.4, space_after_override=3.2
    )

    # Right Rail Top: 2.3M BTC EXPOSURE LEDGER
    rx3_0 = p3x + 404
    b.add_rect(1, [rx3_0, 112, rx3, 464], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(1, [rx3_0 + 5, 117, rx3 - 5, 130], fill="CrimsonInk")
    b.add_rich_text(1, [rx3_0 + 5, 118.5, rx3 - 5, 129.5], [("BannerBarP", "THE 2.3M BTC EXPOSURE LEDGER")])
    b.add_rich_text(
        1, [rx3_0 + 6, 136, rx3 - 6, 460],
        [
            ("BoxBodyP", "**• ANCIENT P2PK OUTPUTS:** ~1.7M BTC (2009–2011 incl. Satoshi’s stash). Raw public keys visible forever."),
            ("BoxBodyP", "**• REUSED P2PKH ADDRESSES:** ~0.6M BTC. Spending once reveals the unhashed public key in the mempool."),
            ("BoxBodyP", "**• TAPROOT (P2TR):** Commits directly to a tweaked public key on-chain."),
            ("BoxBodyP", "!!• TOTAL QUANTUM TARGET: ~2.3M BTC!! sitting quietly in public view as a living canary."),
            ("BoxBodyP", "**• UNSPENT P2PKH SHIELD:** `RIPEMD-160(SHA-256)` hides your public key behind quantum-safe hashes."),
            ("BoxBodyP", "**• TRAVEL RULE FOLLY:** Compliance desks forcing on-chain *“Satoshi tests”* strip away your SHA-256 shield on demand.")
        ],
        size_override=8.6, leading_override=10.85, space_after_override=5.0
    )

    # Right Rail Bottom: BLOCK-SPACE FOOTRACE NOTE
    b.add_rect(1, [rx3_0, 472, rx3, 812], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(1, [rx3_0 + 5, 477, rx3 - 5, 490], fill="InkBlack")
    b.add_rich_text(1, [rx3_0 + 5, 478.5, rx3 - 5, 489.5], [("BannerBarP", "THE ON-CHAIN FOOTRACE")])
    b.add_rich_text(
        1, [rx3_0 + 6, 496, rx3 - 6, 808],
        [
            ("BoxBodyP", "**WHY SWEEPING HELPS—UP TO A POINT:** Moving coins from an exposed UTXO to a fresh unspent `P2PKH` or `P2SH` address restores hash protection today."),
            ("BoxBodyP", "**MEMPOOL RACE CONDITION:** Once a future quantum machine can invert keys faster than block times, *every spend from an exposed key* becomes a literal footrace against thieves watching the mempool."),
            ("BoxBodyP", "**PRACTICAL HYGIENE:**"),
            ("EarMonoP", "• NEVER REUSE ADDRESSES\n• REJECT SATOSHI TESTS\n• SIGN WITH BIP-322 / MSG\n• PREFER UNEXPOSED HASHES"),
            ("CaptionP", "“Sweeping to a fresh address helps today, yet if compromised tomorrow it becomes a block-space footrace between you and the thief.”")
        ],
        size_override=8.6, leading_override=10.9, space_after_override=5.2
    )

    save_script("spread1_p2_p3", b)


def build_spread_2():
    """SPREAD 2 — PAGE 4 (LEFT) & PAGE 5 (RIGHT) — CENTERFOLD"""
    b = BatchBuilder()
    # --- PAGE 4 (x_off = 0) ---
    add_page_chrome(b, 2, 0.0, 4, "COMPUTING & CRYPTOGRAPHY • POST-QUANTUM PGP", "PAGE 4 OF 8 (CENTERFOLD • LEFT)")
    lx, rx = ML, PW - MR

    b.add_rich_text(
        2, [lx, 32, rx, 105],
        [
            ("KickerP", "• COMPUTING & CRYPTOGRAPHY • QUANTUM HORIZON"),
            ("HeadlineArticleP", "POCKET-SIZED ANGUISH: WHY ANDROID IS MORE READY FOR THE QUANTUM APOCALYPSE THAN LINUX"),
            ("DeckP", "While desktop stalwarts bicker over packet formats and bloat, indie mobile apps brought RFC 9980 post-quantum PGP into your pocket—condemning purists to hot, always-on glass.")
        ]
    )
    b.add_line(2, [lx, 107], [rx, 107], swatch="InkBlack", weight=1.4)

    b.add_line(2, [398, 112], [398, 812], swatch="InkBlack", weight=1.0)

    # Enlarged Top Plate (w=358pt -> h=256.0pt exact 1060:758)
    b.add_rect(2, [lx, 112, 392, 389], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_image(2, [lx + 5, 117, 387, 373.0], f"{ADS_DIR}/pqc_pocket_anguish_woodcut.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(2, [lx + 5, 375, 387, 387.5], [("CaptionMonoP", "PLATE 3: HOT GLASS OVER COLD SILICON — PGPony & CarrierPony")])

    p4_paras = [
        ("BodyDropCapP", "For years, canonical privacy advice was delightfully straightforward: buy a proper Linux workstation, keep your keys isolated, and treat mobile phones as chatty tracking beacons you carry begrudgingly. Venture into **post-quantum cryptography (PQC)** today, however, and that tidy hierarchy flips upside down. To generate, sign, and exchange genuine IETF OpenPGP v6 post-quantum keys right now, the sleekest setup sits not on Ubuntu—nor inside a hardware token—but on Android."),
        ("BodyP", "For purists wedded to an air-gapped PGP card or YubiKey, the mental anguish is palpable. Instead of tapping cold silicon, you store fresh quantum-era keys on a hot slab of Android glass running cellular radios and app sandboxes that never truly sleep. Every keystroke carries a tiny itch—yet urgency is real: SSH already enjoys hybrid `mlkem768x25519-sha256`, while email and archives face **“Harvest Now, Decrypt Later”** interception."),
        ("BodyP", "Enter **RFC 9980**, pairing lattice heavyweights—`ML-KEM` encryption and `ML-DSA` signatures—with classical elliptic curves as a fallback. The catch is physical heft: next to `Ed25519`’s svelte 64-byte signatures, an `ML-DSA-87` / `ML-KEM-1024` block bloats into kilobytes of dense base64 ASCII armour, giving Usenet purists heart palpitations and making inline email feel like pasting a small novella."),
        ("BodyP", "Worse, OpenPGP chose this moment for a standards schism: Werner Koch’s **GnuPG**—which kept free encryption alive for decades—pushes **LibrePGP (v5)** while the IETF, Proton, Rust-based **Sequoia PGP**, Debian, and Ubuntu march behind **OpenPGP v6**. Classic mailers like Claws Mail and NeoMutt stay tethered to `gpgme`, YubiKeys lack PQC chips, and Thunderbird—even after ditching GnuPG for RNP—treats v6 cautiously, forcing enthusiasts to hand-compile Sequoia’s *Octopus* over `librnp.so`."),
        ("BodyP", "Contrast that desktop obstacle course with Android. With APG dead and OpenKeychain frozen in v4, indie project **PGPony** lapped half the desktop world: generating full RFC 9980 v6 keys (`ML-KEM-768/1024`, `ML-DSA-65/87`) inside the Android Keystore and plugging into Thunderbird for Android, K-9 Mail, and FairEmail. Sister app **CarrierPony** wraps that engine into an account-free messenger ferrying sealed v6 envelopes over Nostr relays with zero compilers."),
        ("BodyP", "Desktop Linux and hardware tokens will catch up via Debian/Ubuntu’s Sequoia plumbing, Delta Chat’s `rPGP`, and native Thunderbird flags. Until then, the irony stings for the tinfoil-hat brigade: **swallow your hardware-token pride, endure the warm glow of always-on glass, and reach for your Android.**")
    ]
    b.add_rich_text(
        2, [lx, 395, 392, 812],
        p4_paras,
        columns=2, gutter=11.0, column_rule=True, optical_margin=True,
        size_override=9.3, leading_override=11.35, space_after_override=3.2
    )

    # Right Rail on Page 4 (404..571.28)
    rx4_0 = 404
    b.add_rect(2, [rx4_0, 112, rx, 488], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(2, [rx4_0 + 5, 117, rx - 5, 130], fill="CrimsonInk")
    b.add_rich_text(2, [rx4_0 + 5, 118.5, rx - 5, 129.5], [("BannerBarP", "THE OPENPGP v6 STANDARDS SCHISM")])
    b.add_rich_text(
        2, [rx4_0 + 6, 136, rx - 6, 484],
        [
            ("BoxBodyP", "**• IETF v6 (RFC 9580 / 9980):** Backed by Proton, Sequoia PGP, Debian & Ubuntu. Hybrid `ML-KEM` + `ML-DSA` + curves."),
            ("BoxBodyP", "**• GNUPG LIBREPGP (v5):** Werner Koch’s rival dialect. Does not natively interoperate with v6."),
            ("BoxBodyP", "**• BLOAT TAX:** Kilobytes of base64 ASCII armour vs. svelte 64-byte `Ed25519`."),
            ("BoxBodyP", "**• LINUX DESKTOP GAP:** Claws & NeoMutt tied to `gpgme`; Thunderbird needs custom Rust `librnp.so`."),
            ("BoxBodyP", "**• HARDWARE CARDS:** YubiKeys & smartcards still cannot hold post-quantum PGP keys on-chip."),
            ("BoxBodyP", "!!• MOBILE WINNER: PGPONY!! + **CarrierPony** over Nostr relays run v6 out of the box.")
        ],
        size_override=8.55, leading_override=10.8, space_after_override=5.0
    )

    b.add_rect(2, [rx4_0, 496, rx, 812], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(2, [rx4_0 + 5, 501, rx - 5, 514], fill="InkBlack")
    b.add_rich_text(2, [rx4_0 + 5, 502.5, rx - 5, 513.5], [("BannerBarP", "POCKET TOOLKIT • KEY SPECS")])
    b.add_rich_text(
        2, [rx4_0 + 6, 520, rx - 6, 808],
        [
            ("BoxBodyP", "**ON-DEVICE KEYSTORE:** **PGPony** locks private key material inside hardware-backed Android Keystore enclaves."),
            ("BoxBodyP", "**CIPHER SUITES:** Supports **ML-KEM-768/1024** key encapsulation and **ML-DSA-65/87** signatures paired with classical fallbacks."),
            ("BoxBodyP", "**CLIENT ECOSYSTEM:**"),
            ("EarMonoP", "• THUNDERBIRD FOR ANDROID\n• K-9 MAIL & FAIREMAIL\n• CARRIERPONY OVER NOSTR"),
            ("CaptionP", "“Should my quantum-era keys really be living on a phone that spends half its life online?”")
        ],
        size_override=8.6, leading_override=10.95, space_after_override=5.4
    )

    # --- PAGE 5 (x_off = PW = 595.28) ---
    p5x = PW
    add_page_chrome(b, 2, p5x, 5, "EAST ASIA DISPATCH • BITCOIN KOREA 2026", "PAGE 5 OF 8 (CENTERFOLD • RIGHT)")
    lx5, rx5 = p5x + ML, p5x + PW - MR

    b.add_rich_text(
        2, [lx5, 32, rx5, 105],
        [
            ("KickerP", "• EAST ASIA DISPATCH • BITCOIN KOREA CONFERENCE 2026 (SEOUL)"),
            ("HeadlineArticleP", "MUSHROOMS, MYCELIUM & HANGUL:\nWHY YOU CANNOT TRANSPLANT A CITADEL"),
            ("DeckP", "Inside Seoul’s three-conference autumn split—where foreign builders asked how Thailand built a grassroots scene and Ajarn Tum prescribed fifty years of underground roots.")
        ]
    )
    b.add_line(2, [lx5, 107], [rx5, 107], swatch="InkBlack", weight=1.4)

    b.add_line(2, [p5x + 398, 112], [p5x + 398, 812], swatch="InkBlack", weight=1.0)

    # Enlarged Woodcut (w=358pt -> h=264.6pt exact 1112:822)
    b.add_rect(2, [lx5, 112, p5x + 392, 397], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_image(2, [lx5 + 5, 117, p5x + 387, 381.6], f"{ADS_DIR}/mushrooms_mycelium_woodcut.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(2, [lx5 + 5, 383.5, p5x + 387, 395.5], [("CaptionMonoP", "PLATE 4: SURFACE MUSHROOMS ABOVE, MYCELIUM & HANGUL ROOTS BELOW")])

    p5_paras = [
        ("BodyDropCapP", "In 2026, South Korea staged no fewer than **three separate Bitcoin conferences**—and therein lies half the story. Early in summer came corporate, exchange-backed *Bitcoin Seoul*; two months before November came trader-led *Origin Bitcoin* at Lotte World Tower; and across 5–8 November came **bitcoin++ Seoul (Privacy Edition)** led by *niftynei* alongside the third **Bitcoin Korea Conference (BKC)**—where **Ajarn Tum** (Piriya Sambandaraksa) delivered the closing address."),
        ("BodyP", "Korean organisers had playfully teased Tum about Bangkok running three simultaneous stages at Bitcoin Thailand. Yet BKC split itself across **two separate buildings on consecutive days**—Saturday inside Gangnam’s **COEX** and Sunday in a **Myeongdong Community House** hall—packing an auditorium, workshops, and a Lightning Market of its own."),
        ("BodyP", "In the hallways, foreign builders kept asking how Thailand grew BLC chapters, meetups, merchants, and ~80,000 Right Shift followers—nearly **10% Bitcoiners** among local participants versus barely 1% in speculative markets. Tum’s keynote, *“Orangepilling a Country,”* offered a blunt lesson in mycology: clubs and conferences are merely **mushrooms** (*“reproductive organs,”* he joked). Pluck one from Bangkok and stick it in Seoul dirt without an underground **mycelium network**, and it withers within a season."),
        ("BodyP", "Thailand’s mycelium ran quietly for **ten years**: absorbing social-media outrage (*“calling the tour bus”*), translating economics, and dropping honest questions into mainstream interviews (*What actually causes inflation? Why does your savings buy less?*) rather than preaching *Bitcoin only*. Wait a decade, and quiet seeds sprout into people arriving at sovereignty on their own. Societal change runs on a **30-to-50-year clock**—just like South Korea’s 50-to-60-year cultural soft-power blueprint."),
        ("BodyP", "Over fried chicken and beer (*chimaek*), **Louis** of **Coconut Wallet** shared a Korean echo: **King Sejong’s Hangul**. Invented in the 1440s to break the Confucian literati’s monopoly on Classical Chinese—and sneered at as vulgar script fit for *“women, the uneducated, and monks”*—it took **100 years** to saturate the peninsula, until citizen literacy made palace disdain irrelevant.")
    ]
    b.add_rich_text(
        2, [lx5, 403, p5x + 392, 692],
        p5_paras,
        columns=2, gutter=11.0, column_rule=True, optical_margin=True,
        size_override=9.05, leading_override=10.95, space_after_override=2.5
    )

    # Tighter Chimaek Benchmark (y=699..812)
    b.add_rect(2, [lx5, 699, p5x + 392, 812], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(2, [lx5 + 5, 704, p5x + 387, 717], fill="InkBlack")
    b.add_rich_text(2, [lx5 + 5, 705.5, p5x + 387, 716.5], [("BannerBarP", "CHIMAEK BENCHMARK • KING SEJONG’S HANGUL PRECEDENT")])
    b.add_rich_text(
        2, [lx5 + 7, 722, p5x + 385, 808],
        [
            ("BoxBodyP", "**MONOPOLY BROKEN FROM BELOW:** Over fried chicken and beer, **Louis** of **Coconut Wallet** recalled why Korea’s King Sejong faced fierce scholarly outrage in the 1440s for replacing Classical Chinese gatekeeping with phonetic Hangul."),
            ("BoxBodyP", "**100-YEAR HORIZON:** Dismissed for decades as script fit only for *“women, the uneducated, and monks,”* literacy quietly became irreversible—until palace bureaucrats lost their veto.")
        ],
        size_override=8.45, leading_override=10.45, space_after_override=3.5
    )

    # Right Rail Top: FROZEN BEHIND THE PODIUM (p5x+404..rx5, y=112..460)
    rx5_0 = p5x + 404
    b.add_rect(2, [rx5_0, 112, rx5, 460], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(2, [rx5_0 + 5, 117, rx5 - 5, 130], fill="InkBlack")
    b.add_rich_text(2, [rx5_0 + 5, 118.5, rx5 - 5, 129.5], [("BannerBarP", "FROZEN BEHIND THE PODIUM")])
    b.add_rich_text(
        2, [rx5_0 + 6, 136, rx5 - 6, 456],
        [
            ("BoxBodyP", "**CONSECUTIVE PANIC:** Closing the final BKC slot meant standing podium-bound under strict sentence-by-sentence Korean translation."),
            ("BoxBodyP", "Every English speaker froze mid-air—including energetic **P’Jim**, suspended mid-gesture while waiting silently for the interpreter to finish."),
            ("BoxBodyP", "*“You stand smiling and sweating, praying you remember your own point once she suddenly stops,”* Tum laughed."),
            ("BoxBodyP", "**KHAMIN AT COEX:** Doubling as an autumn trip with eldest daughter **Khamin**, food-court breaks cured stage fatigue—plus pitching **Wallet of Satoshi’s Daniel James** on Bangkok’s Lightning Market.")
        ],
        size_override=8.95, leading_override=11.55, space_after_override=5.5
    )

    # Right Rail Bottom: MYCOLOGY SCOREBOARD (p5x+404..rx5, y=468..812)
    b.add_rect(2, [rx5_0, 468, rx5, 812], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(2, [rx5_0 + 5, 473, rx5 - 5, 486], fill="CrimsonInk")
    b.add_rich_text(2, [rx5_0 + 5, 474.5, rx5 - 5, 485.5], [("BannerBarP", "THE 50-YEAR MYCELIUM LEDGER")])
    b.add_rich_text(
        2, [rx5_0 + 6, 492, rx5 - 6, 808],
        [
            ("BoxBodyP", "**• SEOUL SPLIT (2026):** 3 separate conferences (*Bitcoin Seoul*, *Origin Bitcoin*, *bitcoin++ / BKC*)."),
            ("BoxBodyP", "**• THAI DEPTH:** ~80,000 Right Shift followers; ~10% local Bitcoiners vs. ~1% elsewhere."),
            ("BoxBodyP", "**• ROOT CLOCK:** 10 years underground mycelium; 30–50 years generational horizon."),
            ("BoxBodyP", "**• HANGUL PRECEDENT:** 1440s royal script → 100 years to bypass elite gatekeeping."),
            ("CaptionP", "“Pluck a mushroom without underground mycelium, and it withers within a season.” — **Ajarn Tum, BKC 2026**")
        ],
        size_override=8.95, leading_override=11.8, space_after_override=6.5
    )

    save_script("spread2_p4_p5", b)


def build_spread_3():
    """SPREAD 3 — PAGE 6 (LEFT) & PAGE 7 (RIGHT)"""
    b = BatchBuilder()
    # --- PAGE 6 (x_off = 0) ---
    add_page_chrome(b, 3, 0.0, 6, "THE SEGREGATED WITNESS • SEOUL TRANSLATORS & TECH", "PAGE 6 OF 8 (THE SEGREGATED WITNESS)")
    lx, rx = ML, PW - MR

    b.add_rich_text(
        3, [lx, 32, rx, 102],
        [
            ("KickerP", "• TRANSLATION & PROTOCOL • GANGNAM TO MYEONGDONG"),
            ("HeadlineArticleP", "50,000 COPIES VS. 5,000: THE TRANSLATOR’S PROOF-OF-WORK AT ORIGIN HOUSE"),
            ("DeckP", "An evening Gangnam roundtable contrasted Thai book appetites with Japan’s—before a warning against “eighth-grader syndrome” and technical notes from bitcoin++ Seoul.")
        ]
    )
    b.add_line(3, [lx, 104], [rx, 104], swatch="InkBlack", weight=1.4)

    # Vertical rule separating Left 2-col zone (24..378) from Right Lime Soda Ad (390..571.28)
    b.add_line(3, [384, 109], [384, 812], swatch="InkBlack", weight=1.0)

    p6_top = [
        ("BodyDropCapP", "Before taking the COEX stage, **Ajarn Tum** joined an intimate evening panel at **Origin House Bitcoin** in Gangnam alongside two fellow translators shaping Asian Bitcoin literacy from the page up: **Teruko Neriki** (translator of *The Bitcoin Standard* and forthcoming *The Fiat Standard* into Japanese) and the Korean translator of Korea’s newly revised second edition of *The Bitcoin Standard*, updated for clearer everyday cadence."),
        ("BodyP", "Comparing notes exposed a startling cultural gap in reading appetites. Teruko powered through *The Bitcoin Standard* in a blistering **six months**, moving roughly **5,000 copies**, while *The Fiat Standard* demanded four painstaking years. Tum’s Thai team spent **three and a half years** on *The Bitcoin Standard* and one year on *The Fiat Standard*—yet moved **50,000 copies**, ten times Japan’s volume (a figure Tum could not resist playfully citing on stage)."),
        ("BodyP", "Listening to peers also forced an overdue epiphany. Overseas, translating Saifedean Ammous serves as instant **Proof-of-Work** and trust collateral. Yet reflexive Thai modesty routinely led Tum to introduce himself abroad as *“just an unemployed architect making YouTube videos,”* rather than leading with a shelf spanning *TBS, TFS, Layered Money*, and *Inventing Bitcoin*."),
        ("BodyP", "Even so, Tum closed with a blunt warning against **Chuunibyou** (*โรคเด็ก ม.2*, or **“eighth-grader syndrome”**): reading *The Bitcoin Standard* and strutting about as though one book explains everything. It sparks the right *“wait a second”* instincts, yet true study begins when readers chase its footnotes and read opposing economists too.")
    ]
    b.add_rich_text(
        3, [lx, 109, 378, 344],
        p6_top,
        columns=2, gutter=11.0, column_rule=True, optical_margin=True,
        size_override=8.95, leading_override=10.8, space_after_override=2.3
    )

    # Tighter, Zero-Void Origin House Roundtable (24..378, y = 351..516)
    b.add_rect(3, [lx, 351, 378, 516], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(3, [lx + 5, 356, 373, 369], fill="InkBlack")
    b.add_rich_text(3, [lx + 5, 357.5, 373, 368.5], [("BannerBarP", "ORIGIN HOUSE ROUNDTABLE • ASIA BOOK BENCHMARK")])
    b.add_rich_text(
        3, [lx + 7, 375, 371, 512],
        [
            ("BoxBodyP", "**THAILAND (AJARN TUM):** 3.5 years on *The Bitcoin Standard* + 1 year on *The Fiat Standard* → **~50,000 copies** sold, ten times Japan’s volume. Core shelf adds *Layered Money* & *Inventing Bitcoin*."),
            ("BoxBodyP", "**JAPAN (TERUKO NERIKI):** Completed *The Bitcoin Standard* in a blistering 6 months (**~5,000 copies**), while *The Fiat Standard* demanded 4 years of painstaking rendering."),
            ("BoxBodyP", "**SOUTH KOREA:** Newly revised 2nd edition of *The Bitcoin Standard* tuned for clearer everyday reader cadence across Gangnam and Myeongdong."),
            ("BoxBodyP", "!!ANTI-CHUUNIBYOU RULE (โรคเด็ก ม.2):!! Never treat book one as gospel; treat *TBS* as a doorway, chase its footnotes, and read rival economists too.")
        ],
        columns=1,
        size_override=8.65, leading_override=10.75, space_after_override=4.2
    )

    # Bottom Broad Tech Strip: SEOUL TECH NOTES (24..378, y = 524..812, balanced 2 cols!)
    b.add_rect(3, [lx, 524, 378, 812], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(3, [lx + 5, 529, 373, 542], fill="CrimsonInk")
    b.add_rich_text(3, [lx + 5, 530.5, 373, 541.5], [("BannerBarP", "SEOUL TECH NOTES • BITCOIN++ PRIVACY EDITION & BKC")])
    p6_tech = [
        ("BoxBodyP", "!!NO PANIC-FORKS ON QUANTUM FUD:!! Opening at *bitcoin++ Seoul* on post-quantum threats, developer **Nifty** (*niftynei* / **Lisa Neigut**) cut straight through conference hype. Anyone insisting Bitcoin rush a consensus hard fork to a brand-new signature algorithm tomorrow is talking nonsense: premature protocol surgery carries far deadlier systemic risks than patient preparation while engineers track real-world timelines."),
        ("BoxBodyP", "!!SATOSHI’S POKER TABLE ON LIGHTNING:!! Privacy researcher **Adam Gibson** (*waxwing*) presented **LN-GAP**, picking up an abandoned early design thread from Satoshi Nakamoto himself: trustless, permissionless peer-to-peer games—such as poker or chess—played off-chain inside Lightning channels at full speed cleanly without middlemen."),
        ("BoxBodyP", "!!MINERS AS AI SHOCK ABSORBERS:!! **P’Jim** detailed the emerging **Hybrid Compute** model for modern mining: power infrastructure built to feed high-margin AI data centres at peak demand, with Bitcoin ASICs immediately soaking up idle surplus load the moment compute orders dip—cutting baseline energy overheads for both industries."),
        ("BoxBodyP", "!!A WORD THAT DOES NOT EXIST:!! In one of the week’s sharpest cultural observations inside the host city of *bitcoin++ Privacy Edition*, Utreexo core developer **Calvin Kim** pointed out a quiet linguistic blind spot: **Korean has no native word for “privacy.”**")
    ]
    b.add_rich_text(
        3, [lx + 7, 548, 371, 808],
        p6_tech,
        columns=2, gutter=10.5, column_rule=True,
        size_override=9.05, leading_override=11.1, space_after_override=4.8
    )

    # Right Column Display Ad (390..571.28 -> w=181.28pt)
    rx0, rx1 = 390, rx
    b.add_rect(3, [rx0, 109, rx1, 812], fill="BoxCream", stroke="InkBlack", stroke_weight=1.3)
    b.add_rect(3, [rx0 + 5, 114, rx1 - 5, 127], fill="InkBlack")
    b.add_rich_text(3, [rx0 + 5, 115.5, rx1 - 5, 126.5], [("BannerBarP", "CITADEL CITRUS DEFENSE • LIME SODA")])
    b.add_image(3, [rx0 + 6, 132, rx1 - 6, 374], f"{ADS_DIR}/lime_soda.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(
        3, [rx0 + 6, 378, rx1 - 6, 468],
        [
            ("HeadlineSubP", "QUANTUM-SAFE LIME SODA (75.-)"),
            ("BoxBodyP", "Cold-pressed garden lime, sparkling soda, cracked ice. Zero lattice math required, zero public keys leaked into the mempool, and clinically proven to steady hands trembling after an exchange Satoshi test.")
        ],
        size_override=8.0, leading_override=9.65
    )
    b.add_line(3, [rx0 + 6, 472], [rx1 - 6, 472], swatch="InkBlack", weight=1.0)
    b.add_rect(3, [rx0 + 5, 477, rx1 - 5, 490], fill="CrimsonInk")
    b.add_rich_text(3, [rx0 + 5, 478.5, rx1 - 5, 489.5], [("BannerBarP", "9-PUPPY PERIMETER ESPRESSO (90.-)")])
    b.add_image(3, [rx0 + 6, 495, rx1 - 6, 737], f"{ADS_DIR}/citadel_coffee_thai_style.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(
        3, [rx0 + 6, 741, rx1 - 6, 808],
        [("BoxBodyP", "**UNHOSTED ROAST:** Chiang Rai Arabica & condensed milk, patrolled by Daeng and nine hounds. Never frozen by an exchange compliance desk.")],
        size_override=8.0, leading_override=9.65
    )

    # --- PAGE 7 (x_off = PW = 595.28) ---
    p7x = PW
    add_page_chrome(b, 3, p7x, 7, "0-CONF DISPATCHES & SOVEREIGN MARKET", "PAGE 7 OF 8 (0-CONF WIRE & ADS)")
    lx7, rx7 = p7x + ML, p7x + PW - MR  # 619.28 .. 1166.55
    mid7 = p7x + PW / 2

    # Left Column (p7x+24 .. mid7-6, w=267.6pt)
    b.add_rect(3, [lx7, 32, mid7 - 6, 464], fill="BoxCream", stroke="InkBlack", stroke_weight=1.2)
    b.add_rect(3, [lx7 + 5, 37, mid7 - 11, 51], fill="CrimsonInk")
    b.add_rich_text(3, [lx7 + 5, 39, mid7 - 11, 50], [("BannerBarP", "0-CONF DISPATCHES • UNCONFIRMED WIRE (DEC 5)")])
    wire_paras = [
        ("WireBodyP", "**ETF FAST-MONEY HEADS FOR THE EXITS:** As spot Bitcoin dipped beneath $43,000 on 4 December amid Washington’s post-quantum scare, US spot ETFs suffered a sharp stampede—led by **$715.6 million** in single-day net outflows on 3 December, with BlackRock’s IBIT bearing the brunt. Institutional “diamond hands,” it turns out, expire the moment a risk committee spots a drawdown."),
        ("WireBodyP", "**SET WELCOMES BITCOIN ETFs — LEAVE KEYS AT THE DOOR:** Following 11 Thai SEC notifications effective 16 October, local asset managers can list single-asset spot BTC and ETH funds on the SET (80%+ NAV with licensed custodians, zero margin). Buying paper Bitcoin on the stock exchange is respectable; buying a flat white with sats remains taboo."),
        ("WireBodyP", "**SOVEREIGN DEBT IN TOKEN CLOTHING:** The Bank of Thailand’s THB stablecoin consultation framework welcomes distributed-ledger trials—provided every Baht token carries 100% reserve backing parked largely in government bonds. Programmable money is welcome when programmed to fund the Treasury."),
        ("WireBodyP", "**EVEN GOLD TOOK A NOVEMBER BRUISING:** Bullion suffered three consecutive monthly drops in November, sliding to lows near **$3,426/oz** before rebounding past **$3,620/oz** ahead of the US Federal Reserve’s 8–9 December huddle. Small wonder BTC2026 newcomers told barista Terng neither equities nor bullion feel untouchable."),
        ("WireBodyP", "**THE $6.3BN SHADOW OVER CUSTODIANS:** More than a month after late October’s historic **$6.3 billion** Binance exchange breach, lingering counterparty distrust turned self-custody from niche obsession into survival hygiene—explaining why a morning dice-entropy clinic in Samyan Mitrtown ran out of floor space."),
        ("WireBodyP", "**PERMANENT GUARD DETAIL AT CITADEL:** Mother **Daeng** and all **nine puppies** have formally graduated from the nursery rug to permanent perimeter guard duty. Happy together and aggressively indifferent to altcoin pitches, the pack inspects every visitor before granting passage to the espresso bar.")
    ]
    b.add_rich_text(
        3, [lx7 + 7, 56, mid7 - 13, 460],
        wire_paras,
        optical_margin=True, size_override=8.75, leading_override=10.65, space_after_override=3.4
    )

    # Bottom Left Box: SATIRICAL CLASSIFIEDS (y = 472..812)
    b.add_rect(3, [lx7, 472, mid7 - 6, 812], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(3, [lx7 + 5, 477, mid7 - 11, 490], fill="InkBlack")
    b.add_rich_text(3, [lx7 + 5, 478.5, mid7 - 11, 489.5], [("BannerBarP", "SATIRICAL CLASSIFIEDS & CITADEL NOTICES")])
    b.add_rich_text(
        3, [lx7 + 7, 496, mid7 - 13, 808],
        [
            ("BoxBodyP", "**MUG OWNERSHIP ATTESTATION (TRAVEL RULE):** Effective immediately, customers ordering takeaway espressos must sign an on-chain transaction proving custody of their own ceramic mug, thus publishing their coffee history onto the permanent ledger forever."),
            ("BoxBodyP", "**CITADEL GUARD CANINES — STRICTLY UNHOSTED:** Inquiries to adopt Mother Daeng or any of her nine assistants are politely declined. All ten hounds remain happily bonded at the compound on full snack-backed guard duty."),
            ("BoxBodyP", "**FOUND — ONE YUBIKEY IN A LINUX DRAWER:** Clean, cold, air-gapped, and currently unable to sign an RFC 9980 v6 packet. Owner advised to sigh deeply and reach for an Android handset."),
            ("BoxBodyP", "**BOI-AGED ESPRESSO MACHINERY TENDER:** Perfectly functional ten-year-old stainless boilers must vacate tax-free zone immediately at sharp discount. Customs and Excise seals intact; ideal for neighbouring cafés across the Mekong."),
            ("BoxBodyP", "**PATHUM THANI ROASTERY HOURS:** Open daily for bearer caffeine, entropy debates, and node verification. Altcoin whitepapers used exclusively for compost.")
        ],
        size_override=8.9, leading_override=11.15, space_after_override=5.4
    )

    # Right Column (mid7 + 6 .. rx7, w=267.6pt)
    rx7_0, rx7_1 = mid7 + 6, rx7
    b.add_rect(3, [rx7_0, 32, rx7_1, 508], fill="BoxCream", stroke="InkBlack", stroke_weight=1.3)
    b.add_rect(3, [rx7_0 + 5, 37, rx7_1 - 5, 51], fill="CrimsonInk")
    b.add_rich_text(3, [rx7_0 + 5, 39, rx7_1 - 5, 50], [("BannerBarP", "CITADEL PASTRY KITCHEN • ORANGE CAKE (100.-)")])
    # Enlarged Orange Cake poster (w=251.6 -> h=355.8pt!)
    b.add_image(3, [rx7_0 + 8, 56, rx7_1 - 8, 412], f"{ADS_DIR}/orange_cake.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.8)
    b.add_rich_text(
        3, [rx7_0 + 7, 416, rx7_1 - 7, 504],
        [
            ("HeadlineSubP", "CITADEL FRESH ORANGE CAKE 100.-"),
            ("BoxBodyP", "Classic Thai sponge infused with fresh orange zest and bittersweet mandarin glaze. Guarded by nine puppies on the roastery porch. Pay in sats via Lightning — zero paper ETFs accepted.")
        ],
        size_override=8.45, leading_override=10.35
    )

    b.add_rect(3, [rx7_0, 516, rx7_1, 812], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(3, [rx7_0 + 5, 521, rx7_1 - 5, 534], fill="InkBlack")
    b.add_rich_text(3, [rx7_0 + 5, 522.5, rx7_1 - 5, 533.5], [("BannerBarP", "CITADEL FOUNDRY • 0-CONF ROAST STANDARDS")])
    b.add_rich_text(
        3, [rx7_0 + 7, 540, rx7_1 - 7, 808],
        [
            ("HeadlineSubP", "THREE BARISTAS. ZERO CUSTODIANS. ONE ROASTERY."),
            ("BoxBodyP", "Unlike Wall Street spot ETFs that dump $715.6 million at the first sign of volatility—or centralised exchanges still apologising for $6.3 billion holes—every espresso pulled at **Citadel Coffee** settles peer-to-peer at the counter."),
            ("BoxBodyP", "**100% PROOF-OF-ROAST:** Highland Arabica roasted over seasoned tamarind wood. Zero seed-phrase cloud backups, zero Travel Rule mug inspections, and an absolute guarantee that our baristas spend weekends teaching dice entropy rather than shilling tokens."),
            ("BoxBodyP", "**THE GUARD DOG AUDIT:** Independently patrolled around the clock by **Mother Daeng** and nine energetic associates. Please bring treats rather than shitcoins."),
            ("CaptionMonoP", "PATHUM THANI • LIGHTNING ACCEPTED • STAY HUMBLE")
        ],
        size_override=8.95, leading_override=11.15, space_after_override=5.4
    )

    save_script("spread3_p6_p7", b)


def build_spread_4():
    """SPREAD 4 — PAGE 8 (BACK COVER)"""
    b = BatchBuilder()
    add_page_chrome(b, 4, 0.0, 8, "PUBLISHER’S NOTE & CITADEL COLOPHON", "PAGE 8 OF 8 (BACK COVER)")
    lx, rx = ML, PW - MR  # 24.0 .. 571.28

    b.add_rich_text(
        4, [lx, 32, rx, 106],
        [
            ("KickerP", "• PUBLISHER’S NOTE • SAMYAN MITRTOWN TO THE CITADEL"),
            ("HeadlineArticleP", "THOUGHTS FROM THE EDITOR: CORRIDOR CONFESSIONS & BOI SEALS IN VIETNAM"),
            ("DeckP", "Why a reporter’s notebook stayed closed at BTC2026—and how Thailand’s own industrial red tape accidentally equipped Vietnamese electronics factories twenty years ago.")
        ]
    )
    b.add_line(4, [lx, 108], [rx, 108], swatch="InkBlack", weight=1.4)

    # Enlarged Plate 5 (24..308 -> img w=274pt -> h=182.5pt!)
    b.add_rect(4, [lx, 113, 308, 324], fill="BoxCream", stroke="InkBlack", stroke_weight=1.1)
    b.add_image(4, [lx + 5, 118, 303, 300.5], f"{ADS_DIR}/don_aom_jim_btc2026.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(
        4, [lx + 5, 302.5, 303, 322],
        [("CaptionP", "PLATE 5: Left to right: Khun Jim, Khun Aom (Watcharaporn Donsaeng, CEO of Dig Dig & Code Kids), and Editor Don at Samyan Mitrtown.")]
    )

    # Coming in Issue 07 Box (24..308, y=331..476)
    b.add_rect(4, [lx, 331, 308, 476], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.1)
    b.add_rect(4, [lx + 5, 336, 303, 349], fill="CrimsonInk")
    b.add_rich_text(4, [lx + 5, 337.5, 303, 348.5], [("BannerBarP", "COMING IN ISSUE 07 • SAMYAN TAPE REEL")])
    b.add_rich_text(
        4, [lx + 7, 355, 301, 472],
        [
            ("BoxBodyP", "**• KHUN AOM (DIG DIG & CODE KIDS):** Two hours beside the Day 2 stage diagnosing bureaucratic drag."),
            ("BoxBodyP", "**• KHUN JIM’S AI WARNING:** Why Thailand risks missing the compute & talent wave."),
            ("BoxBodyP", "**• BOI & IPR FILES:** Ten-year machinery rules, foreign IP incorporation, and notes rescued from the *Bangkok Post* archive.")
        ],
        size_override=8.55, leading_override=10.8, space_after_override=4.2
    )

    # Right Column (318..571.28, y=113..476): Luxurious, easy-to-read Editor's Column!
    b.add_rich_text(
        4, [318, 113, rx, 476],
        [
            ("BodyDropCapP", "Over the next few weeks we shall be going into detail on the presentations at **Bitcoin Thailand Conference 2026**. I walked into Samyan Mitrtown hoping to wear my *Citadel Chronicle* hat and take tidy notes. Instead, adoring fans and inquisitive Bitcoiners soon put paid to that plan—yielding dozens of lengthy, unfiltered corridor conversations."),
            ("BodyP", "One huddle stood out. Right after her talk, **Khun Aom** (Watcharaporn Donsaeng, CEO of **Dig Dig** and **Code Kids**) spent almost two hours beside the Day 2 board with **Khun Jim** and me dissecting what is wrong with the Thai government."),
            ("BodyP", "For my part, I added to their woes with a bulging dossier of insane red tape from my days at the *Bangkok Post*. Jim worried that Thailand is failing to seize the **artificial intelligence** wave. I reminded him how twenty years ago, Thailand’s own investment rules gave rise to the electronics industry in **Vietnam**."),
            ("BodyP", "The **Board of Investment (BOI)** cheerfully grants investors generous ten-year tax breaks. That sounds fine—until year ten ends and perfectly good machinery can no longer be used in a tax-free zone, so factories export it on the cheap. Within years, Vietnamese plants were full of equipment still wearing **Thai BOI, Customs, and Excise seals and stamps**."),
            ("BodyP", "Or take the movie studios and software houses employing artists and engineers here while keeping every shred of intellectual property safely in **Hollywood or Silicon Valley** due to antiquated IPR laws—plus the myriad tales of pure corruption that chase investors away."),
            ("BodyP", "**All of this—and much more—for the next issue of The Citadel Chronicle.**")
        ],
        columns=1, optical_margin=True,
        size_override=9.65, leading_override=12.1, space_after_override=3.8
    )

    b.add_line(4, [lx, 482], [rx, 482], swatch="InkBlack", weight=1.6)

    # Lower Half: Roastery Showcase (24..358) | Colophon & Nostr (366..571.28)
    b.add_rect(4, [lx, 488, 358, 812], fill="BoxCream", stroke="InkBlack", stroke_weight=1.2)
    b.add_rect(4, [lx + 5, 493, 353, 507], fill="CrimsonInk")
    b.add_rich_text(4, [lx + 5, 495, 353, 506], [("BannerBarP", "THE CITADEL ROASTERY • TAMARIND-WOOD HERITAGE")])

    # Cappuccino (w=146 -> h=206.5pt)
    b.add_image(4, [lx + 6, 513, lx + 152, 719], f"{ADS_DIR}/cappuccino.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(
        4, [lx + 6, 723, lx + 152, 808],
        [
            ("HeadlineSubP", "CHIANG RAI ARABICA (90.-)"),
            ("BoxBodyP", "Single-origin highland beans roasted over seasoned tamarind wood, crowned with microfoam and our Bitcoin cinnamon stencil. Zero counterparty risk.")
        ],
        size_override=8.0, leading_override=9.7
    )

    # Coconut Cake (landscape 4:3: w=164 -> h=123pt)
    b.add_image(4, [lx + 162, 513, 352, 655], f"{ADS_DIR}/citadel_coconut_cake.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.75)
    b.add_rich_text(
        4, [lx + 162, 659, 352, 808],
        [
            ("HeadlineSubP", "YOUNG COCONUT CAKE (100.-)"),
            ("BoxBodyP", "Delicate sponge layered with freshly shredded young coconut cream alongside flaky French butter croissants. Baked daily in Pathum Thani."),
            ("BoxBodyP", "**VISIT THE PORCH:** Talk self-custody, trade books, inspect the Sathorn Barometer, or say hello to Daeng and the nine permanent guard hounds.")
        ],
        size_override=8.1, leading_override=9.95, space_after_override=3.0
    )

    # Lower Right: COLOPHON & NOSTR DIRECTORY (366..571.28, y=488..812)
    rx0, rx1 = 366, rx
    b.add_rect(4, [rx0, 488, rx1, 812], fill="BoxAlt", stroke="InkBlack", stroke_weight=1.2)
    b.add_rect(4, [rx0 + 5, 493, rx1 - 5, 507], fill="InkBlack")
    b.add_rich_text(4, [rx0 + 5, 495, rx1 - 5, 506], [("BannerBarP", "THE NOSTR DIRECTORY & COLOPHON")])

    b.add_image(4, [rx0 + 7, 513, rx0 + 75, 581], f"{ADS_DIR}/nostr_qr.png", fit_mode="fitProportionally", stroke="InkBlack", stroke_weight=0.8)
    b.add_rich_text(
        4, [rx0 + 80, 513, rx1 - 6, 583],
        [
            ("KickerP", "SCAN TO FOLLOW ON NOSTR"),
            ("BoxBodyP", "Cryptographically signed dispatches published straight to independent relays. Zero algorithms.")
        ],
        size_override=7.9, leading_override=9.6
    )

    b.add_line(4, [rx0 + 6, 587], [rx1 - 6, 587], swatch="InkBlack", weight=0.8)
    b.add_rich_text(
        4, [rx0 + 7, 592, rx1 - 7, 808],
        [
            ("KickerP", "• LIGHTNING TIP JAR (LUD-16)"),
            ("EarMonoP", "**don@citadelchronicle.com**"),
            ("KickerP", "• NEWSROOM COLOPHON"),
            ("BoxBodyP", "**Editor-in-Chief:** Don Sambandaraksa\n**Chairman Emeritus:** Uncle Chaloke\n**Contributing Faculty:** Ajarn Tum & Ajarn Khing\n**Security Detail:** Mother Daeng + 9 Guard Pups\n**Print Edition:** 8-Page Double A3 Broadsheet\n**Design Engine:** Built natively in DesignCraft"),
            ("KickerP", "• PROOF OF PUBLICATION"),
            ("BoxBodyP", "Timestamped at Bitcoin Block **978,859** (5 Dec 2026). Neither banks nor bureaucrats may retroactively edit or censor this chronicle.")
        ],
        size_override=8.0, leading_override=9.85, space_after_override=2.5
    )

    save_script("spread4_p8", b)


if __name__ == "__main__":
    build_spread_0()
    build_spread_1()
    build_spread_2()
    build_spread_3()
    build_spread_4()
