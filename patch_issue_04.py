import re

with open("/home/don/citadelchronicle/build_issue_04.py", "r", encoding="utf-8") as f:
    text = f.read()

# 1. Update Page 4 image height
text = text.replace("max-height: 122mm; object-fit: cover;", "max-height: 94mm; object-fit: cover;")

# 2. Update Page 6 HTML to unified layout
new_page_6 = '''PAGE_6_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • WEDNESDAY, 4 NOVEMBER 2026</div>
            <div>THE SEGREGATED WITNESS • BY DON SAMBANDARAKSA</div>
            <div>PAGE 6 OF 8</div>
        </div>

        <!-- HEADER BANNER -->
        <div style="border-bottom: 1.5px solid #000; padding-bottom: 2px; margin-bottom: 3px;">
            <div style="font-family: \'Courier Prime\', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.08em;">
                ■ THE SEGREGATED WITNESS • FAMILY DINNERS, UNUSED LAND TAXES & BANGKOK LORE
            </div>
            <h2 class="font-headline" style="font-size: 1.34rem; font-weight: 900; line-height: 1.1; margin: 1.5px 0;">
                THE BUFFALO CAROUSEL OF SAPHAN KHWAI
            </h2>
            <div style="font-family: \'Playfair Display\', serif; font-style: italic; font-size: 8.8pt; line-height: 1.2; color: var(--ink-secondary);">
                In which my father’s dinner-table childhood myth of railway-crossing herders collides with municipal tax loopholes, Britain’s foot-and-mouth subsidy racket, and an unsparing AI fact-check.
            </div>
        </div>

        <!-- MAIN SPREAD: 2 COLS STORY (LEFT) + 1 COL SIDEBAR (RIGHT) -->
        <div style="display: grid; grid-template-columns: 1.85fr 1.15fr; gap: 11px; align-items: stretch; flex-grow: 1;">
            <!-- Left: 2 Columns of Story -->
            <div style="column-count: 2; column-gap: 10px; column-rule: 1px solid #ccc; text-align: justify;">
                <p class="p-copy drop-cap">
                    Around our family dining table, history is not an academic discipline but a rolling oral epic presided over by my father, Uncle Chaloke. His memories of post-war Bangkok possess a pastoral romance that sounds utterly fantastical amidst the concrete canyons of modern Phahonyothin. Chief among these dinnertime parables is the legend of Saphan Khwai—the "Buffalo Bridge."
                </p>
                <p class="p-copy">
                    In Dad’s childhood recollection, northern Bangkok was an emerald sea of paddy. At its heart stood a wooden bridge across the railway, built because splayed hooves slipped on iron tracks. And who herded these beasts? Dad insisted with absolute conviction they were driven by an immigrant clan known as the <em>Khaek Kratip</em>—<em>Khaek</em> meaning South Asian, and <em>Kratip</em> the woven sticky-rice basket. For decades, this was undisputed Bangkok gospel.
                </p>
                <p class="p-copy">
                    The legend resurfaced recently thanks to Thailand’s Land and Building Tax Act. To dodge escalating taxes on "vacant land," tycoons famously plant sad banana trees on prime plots along Rama IX. Surveying our own acreage, Dad lamented that planting hundreds of bananas was a dreadful nuisance. In years past, Dad would happily don his indigo <em>Mor Hom</em> farmer shirt, wade knee-deep into flooded paddy mud, and plant rice seedlings with his own hands (Plate 6). But with his knees now retired from manual labour, I reviewed the tax code and helpfully suggested purchasing a small herd of water buffaloes instead.
                </p>
                <p class="p-copy">
                    Dad was immediately intrigued. My mother, sitting across the table, was decidedly not amused.
                </p>
                <p class="p-copy">
                    The Royal Gazette is remarkably accommodating: the Ministry of Finance mandates merely <strong>one buffalo per five rai</strong>. On a ten-rai plot, two lethargic beasts chewing cud instantly transform prime real estate into a tax-exempt agricultural paradise. Better yet, why keep them permanently? Why not buy two cooperative calves and operate a mobile bovine rotation in a pickup truck? When the district officer audits Plot A on Tuesday, the buffaloes graze peacefully. On Wednesday, they are driven across town to inspect Plot B.
                </p>
                <p class="p-copy">
                    This scheme has venerable precedent. In 1990s Britain, the EU tied farm subsidies to "headage payments" per live beast on census days. Livestock dealers promptly invented the "livestock carousel," trucking thousands of animals between fields just ahead of ministry inspectors. When Foot-and-Mouth struck in 2001, this regulatory carousel became a biological super-spreader, resulting in the culling of six million beasts. In Bangkok, our carousel wouldn\'t trigger a plague; at worst, an epic tailback on the Don Mueang Tollway as two calves attempt to cross three lanes of traffic to beat the revenue assessor.
                </p>
                <p class="p-copy">
                    As Dad recounted the tale once more, I pulled out my phone and asked Gemini to cross-reference his memory of the <em>Khaek Kratip</em>. What the AI returned sent a roar of laughter through the room:
                </p>
                <p class="p-copy">
                    Over eighty years, Dad’s memory had blended three separate histories into one glorious mythological stew: First, it was never <em>Kratip</em>; it was <strong>Nai Hang E.M. Katib</strong> (Fazal Ali Katib), an affluent Indian Muslim merchant who imported French perfumes and Bohemian crystal for King Chulalongkorn\'s court, later subdividing his hundred-rai estate into <strong>Soi Ari</strong>. Second, the immigrants leasing his land were Pashtun beef traders and Uttar Pradesh Hindus running urban dairy pastures, delivering fresh milk in glass bottles. Third, the buffaloes were driven from the Northeast by legendary Isan drovers, <strong>Nai Hoi</strong>, resting their herds before selling to Central Plains farmers. Dad had combined a crystal merchant, sticky rice, Pashtun dairy cows, and Isan drovers into a fabled tribe of buffalo cowboys!
                </p>
                <p class="p-copy">
                    While the table dissolved into laughter, my mother nodded with serene vindication. "Of course it was Katib," Mom said calmly. As a schoolgirl in the 1950s, she accompanied her mother—my grandmother—to that very department store. More remarkably, my grandmother had worked as an estate agent—or "realtor"—brokering land sales for Nai Hang Katib himself as he turned his dairy pastures into Soi Ari. While Dad mythologised the buffaloes from a schoolboy’s distance, Mom and Grandma had actually done business with the man who built the suburb.
                </p>
                <p class="p-copy">
                    Dad chuckled, unbothered. Human memory is much like an unconfirmed mempool: it aggregates disparate inputs, strips out inconvenient signatures, and settles into whatever narrative best warms the soul. Besides, if City Hall ever audits our livestock exemption, we can simply explain our rotating calves are direct descendants of Nai Hang Katib’s herd—and invite the assessor to walk across the bridge to count them himself.
                </p>
            </div>

            <!-- Right Sidebar: Photo of Uncle Chaloke on top + Citadel Emergency Espresso on bottom -->
            <div style="display: flex; flex-direction: column; justify-content: space-between; gap: 5px;">
                <!-- Photo Box -->
                <div style="border: 1.5px solid #000; padding: 4px; background: #faf8f5;">
                    <div style="background: #000; color: #fff; text-align: center; font-family: \'Courier Prime\', monospace; font-size: 6.6pt; font-weight: bold; padding: 1px; text-transform: uppercase;">
                        PLATE 6: THE AGRARIAN SOVEREIGN • UNCLE CHALOKE
                    </div>
                    <img src="issue-04/ads/chaloke_rice_paddy_wide.jpg" style="width: 100%; height: auto; max-height: 48mm; object-fit: cover; display: block; margin: 2px auto; border: 0.5px solid #ccc;">
                    <div style="font-family: \'Playfair Display\', serif; font-style: italic; font-size: 7.2pt; line-height: 1.18; text-align: center; color: var(--ink-secondary); padding: 1px 2px 0 2px;">
                        <strong>Plate 6: The Agrarian Sovereign.</strong> Uncle Chaloke Sambandaraksa wading knee-deep into the mud in traditional indigo <em>Mor Hom</em> to plant rice seedlings. Now that his knees have retired from manual labour, his son’s helpful proposal to substitute rice planting with a herd of tax-deductible water buffaloes failed to win matriarchal approval.
                    </div>
                </div>

                <!-- Emergency Espresso Ad Box -->
                <div style="border: 1.5px solid #000; padding: 5px; background: #faf8f5; font-family: \'Courier Prime\', monospace; font-size: 6.8pt; line-height: 1.20; flex-grow: 1; display: flex; flex-direction: column; justify-content: space-between;">
                    <div>
                        <div style="background: var(--ink-accent); color: #fff; text-align: center; font-weight: bold; padding: 1.2px; font-size: 6.8pt;">
                            ■ CITADEL COFFEE SPECIAL DISPATCH • MEDICINAL
                        </div>
                        <div style="font-family: \'Playfair Display\', serif; font-size: 0.96rem; font-weight: 900; text-align: center; margin: 2px 0 1px 0;">
                            THE EMERGENCY ZERO-CONF ESPRESSO
                        </div>
                        <div style="text-align: center; font-style: italic; font-size: 7.0pt; border-bottom: 1px solid #000; padding-bottom: 1.5px; margin-bottom: 2px;">
                            "DARK ROAST FOR DARK POOLS"
                        </div>
                        <p style="text-indent: 0; margin-bottom: 2px; font-size: 6.6pt;">
                            Formulated for technology journalists, exchange DevOps engineers, and sovereign citizens surviving 72-hour zero-day audits.
                        </p>
                        <div style="font-size: 6.4pt; margin-bottom: 2px;">
                            • <strong>350% MORE CAFFEINE</strong> than statutory guidelines permit.<br>
                            • <strong>INSTANT STATE RESET:</strong> Clears transaction backlogs in 12s.<br>
                            • <strong>ZERO-KNOWLEDGE PROOF:</strong> Wakefulness without identity leak.
                        </div>
                        <div style="background: #fff; border: 1px solid #ccc; padding: 2.5px; font-size: 6.4pt;">
                            <strong>ENDORSED BY UNCLE CHALOKE:</strong><br>
                            <em>"Strong enough to revive a water buffalo stuck in the railway mud."</em>
                        </div>
                    </div>

                    <div style="border-top: 1px solid #000; padding-top: 2px; font-size: 5.6pt; text-align: center; color: #555;">
                        WARNING: DO NOT CONSUME BEFORE BEDTIME UNLESS AUDITING BITCOIN CORE.<br>
                        <strong>SERVED DAILY AT CITADEL COFFEE • LIGHTNING SETTLED</strong>
                    </div>
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 04</div>
            <div>BLOCK HEIGHT: 974,250 • 1 SAT/vB</div>
            <div>PAGE 6 OF 8 (THE SEGREGATED WITNESS)</div>
        </div>
    </div>
"""'''

text = re.sub(r'PAGE_6_HTML = """(.*?)"""\n\nPAGE_7_HTML', new_page_6 + '\n\nPAGE_7_HTML', text, flags=re.DOTALL)

# 3. Update Page 7
text = text.replace("max-height: 40mm; object-fit: contain;", "max-height: 30mm; object-fit: contain;")
text = text.replace("max-height: 32mm; object-fit: cover;", "max-height: 25mm; object-fit: cover;")

# Streamline Page 7 left text paragraphs
old_p7_sea = """                        <p class="p-copy" style="font-size: 9.2pt; line-height: 1.30;">
                            Consider Southeast Asia’s recent war of words. Tensions flared when political figures in Singapore smugly reminded Jakarta that Indonesia’s internet relies almost entirely on traffic routing through the Lion City’s data hubs, provocatively questioning what might happen if those links were severed. Indonesia’s Minister of Communication and Digital, Meutya Hafid, delivered a blistering reply: Singapore’s prized subsea cables do not float in the ether—they pass directly through <strong>Indonesian territorial waters</strong>. Were those cables cut, eighty per cent of Singapore’s international bandwidth would vanish into the Java Sea overnight. Jakarta is now aggressively laying direct "southern bypass" cables to Australia and building server farms in Batam to ensure Indonesian data never has to "trombone" through a foreign neighbour's switchboard.
                        </p>"""

new_p7_sea = """                        <p class="p-copy" style="font-size: 9.2pt; line-height: 1.30;">
                            Consider Southeast Asia’s recent war of words. Political figures in Singapore smugly reminded Jakarta that Indonesia’s internet relies on traffic routing through the Lion City’s data hubs. Indonesia’s Minister of Communication and Digital, Meutya Hafid, delivered a blistering reply: Singapore’s prized subsea cables do not float in the ether—they pass directly through <strong>Indonesian territorial waters</strong>. Were those cables cut, eighty per cent of Singapore’s international bandwidth would vanish into the Java Sea overnight. Jakarta is now aggressively laying direct bypass cables to Australia and building server farms in Batam to ensure data never has to "trombone" through a foreign neighbour's switchboard.
                        </p>"""

if old_p7_sea in text:
    text = text.replace(old_p7_sea, new_p7_sea)

with open("/home/don/citadelchronicle/build_issue_04.py", "w", encoding="utf-8") as f:
    f.write(text)

print("build_issue_04.py patched successfully!")
