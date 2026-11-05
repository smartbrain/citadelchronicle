#!/usr/bin/env python3
"""
The Citadel Chronicle — Complete Issue 05 Production Engine
8-Page Double A3 Broadsheet Booklet Specification
Date: Tuesday, 3 November 2026 • Block: 974,386
Includes spine dashed hairline and grey pill folding notches on Sheet 1 Outside.
"""

import os
import subprocess
import shutil
from PIL import Image, ImageDraw

WORKING_DIR = "/home/don/blockcandchain"
DOWNLOADS_DIR = "/home/don/Downloads"
CITADEL_DIR = "/home/don/citadelchronicle"

os.makedirs(os.path.join(WORKING_DIR, "issue-05/ads"), exist_ok=True)

BASE_CSS = """
    :root {
        --paper-bg: #fcfbf8;
        --paper-bg-alt: #f4eee2;
        --ink-primary: #0d0c0a;
        --ink-secondary: #2c2824;
        --ink-accent: #8b1e1e;
        --rule-color: #1a1815;
    }
    * {
        box-sizing: border-box;
        margin: 0;
        padding: 0;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
    }
    body {
        margin: 0;
        padding: 0;
        background: #ffffff;
        color: var(--ink-primary);
        font-family: 'EB Garamond', Georgia, serif;
        -webkit-font-smoothing: antialiased;
        text-rendering: optimizeLegibility;
    }
    
    .font-masthead {
        font-family: 'UnifrakturMaguntia', 'Cinzel Decorative', serif !important;
        line-height: 0.95;
    }
    .font-headline { font-family: 'Playfair Display', Georgia, serif; }
    .font-body { font-family: 'EB Garamond', Georgia, serif; }
    .font-mono-tech { font-family: 'Courier Prime', monospace; }
    .font-thai-title { font-family: 'Pridi', serif; }
    .font-thai-body { font-family: 'Sarabun', sans-serif; }

    /* Strict A4 Base Page Sheet: Exact 210mm x 297mm */
    .a4-sheet-inner {
        width: 210mm;
        height: 297mm;
        max-height: 297mm;
        overflow: hidden;
        padding: 7.5mm 13mm 6.0mm 13mm;
        box-sizing: border-box;
        background: var(--paper-bg);
        position: relative;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }

    /* Strict Legibility Typography Scale */
    .p-copy {
        font-family: 'EB Garamond', Georgia, serif;
        font-size: 9.7pt;
        line-height: 1.33;
        color: var(--ink-primary);
        text-align: justify;
        text-justify: inter-word;
        text-indent: 11pt;
        margin-bottom: 2.5px;
    }
    .p-copy.no-indent { text-indent: 0; }

    .drop-cap::first-letter {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 2.85rem;
        float: left;
        line-height: 0.82;
        padding-top: 2px;
        padding-right: 5px;
        font-weight: 900;
        color: var(--ink-primary);
    }

    .running-header {
        white-space: nowrap;
        border-bottom: 1.5px solid var(--rule-color);
        padding-bottom: 2px;
        margin-bottom: 4px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-family: 'Courier Prime', monospace;
        font-size: 6.5pt;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 0.02em;
    }

    .footer-line {
        white-space: nowrap;
        border-top: 1.5px solid var(--rule-color);
        padding-top: 2px;
        margin-top: 3px;
        font-family: 'Courier Prime', monospace;
        font-size: 6.5pt;
        display: flex;
        justify-content: space-between;
        align-items: center;
        text-transform: uppercase;
        letter-spacing: 0.02em;
    }

    /* Print & Screen Rules */
    @page {
        size: A4 portrait;
        margin: 0;
    }
    @media print {
        body { background: #ffffff !important; margin: 0 !important; padding: 0 !important; }
        .no-print { display: none !important; }
        main#chronicleRoot { margin: 0 !important; padding: 0 !important; display: block !important; }
        .a4-page {
            width: 210mm !important;
            height: 297mm !important;
            max-height: 297mm !important;
            min-height: 297mm !important;
            margin: 0 !important;
            padding: 0 !important;
            box-shadow: none !important;
            border: none !important;
            overflow: hidden !important;
            page-break-after: always !important;
            break-after: page !important;
        }
        .a4-page:last-child {
            page-break-after: avoid !important;
            break-after: avoid !important;
        }
        .a4-sheet-inner {
            width: 210mm !important;
            height: 297mm !important;
            max-height: 297mm !important;
            overflow: hidden !important;
            page-break-after: avoid !important;
            break-after: avoid !important;
        }
    }
    @media screen {
        body {
            background: #1c1b18;
            padding: 20px 10px;
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .a4-sheet-inner {
            margin-bottom: 28px;
            box-shadow: 0 16px 40px rgba(0,0,0,0.7);
        }
    }
"""

PAGE_1_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- MASTHEAD & EARS -->
        <header style="border-bottom: 2px solid #000; padding-bottom: 2.5px; display: grid; grid-template-columns: 140px 1fr 140px; gap: 8px; align-items: stretch;">
            <!-- Left Ear: Network Weather -->
            <div style="border: 1px solid #000; padding: 3px 5px; background: #faf8f5; font-family: 'Courier Prime', monospace; font-size: 6.8pt; line-height: 1.22; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="font-weight: bold; border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 1.5px; display: flex; justify-content: space-between;">
                        <span>MEMPOOL DISPATCH</span>
                        <span>⚡📡</span>
                    </div>
                    <div><strong>BLOCK:</strong> 974,386</div>
                    <div><strong>FEES:</strong> 1–3 SAT/vB</div>
                    <div><strong>HASH:</strong> 1,026 EH/s</div>
                    <div><strong>HALVING:</strong> +933 DAYS</div>
                </div>
                <div style="font-size: 5.8pt; text-transform: uppercase; border-top: 0.5px solid #ccc; padding-top: 1px; text-align: right;">ZERO-CONF CLEARING</div>
            </div>

            <!-- Center: Gothic Title & Tagline -->
            <div style="text-align: center; display: flex; flex-direction: column; justify-content: center; align-items: center;">
                <h1 class="font-masthead" style="font-size: 2.65rem; font-weight: 900; letter-spacing: -0.01em; margin: 0; line-height: 0.95;">
                    The Citadel Chronicle
                </h1>
                <div style="width: 100%; display: flex; align-items: center; justify-content: center; margin: 2px 0;">
                    <svg width="100%" height="9" viewBox="0 0 200 9" preserveAspectRatio="none" style="stroke: #000; fill: none;">
                        <line x1="0" y1="5.5" x2="69" y2="5.5" stroke-width="1.2"></line>
                        <rect x="69" y="2.5" width="12" height="6" rx="3" stroke-width="1.2"></rect>
                        <line x1="81" y1="5.5" x2="91" y2="5.5" stroke-width="1.5"></line>
                        <circle cx="100" cy="5.5" r="3.2" fill="#000"></circle>
                        <line x1="109" y1="5.5" x2="119" y2="5.5" stroke-width="1.5"></line>
                        <rect x="119" y="2.5" width="12" height="6" rx="3" stroke-width="1.2"></rect>
                        <line x1="131" y1="5.5" x2="200" y2="5.5" stroke-width="1.2"></line>
                    </svg>
                </div>
                <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.5pt; font-weight: bold; white-space: nowrap;">
                    COLD STORAGE, HOT TAKES • <span style="font-family: 'Courier Prime', monospace; font-style: normal; font-weight: bold; font-size: 7pt;">CITADELCHRONICLE.COM • ESTABLISHED 2026</span>
                </div>
            </div>

            <!-- Right Ear: Tavern Index -->
            <div style="border: 1px solid #000; padding: 3px 5px; background: #faf8f5; font-family: 'Courier Prime', monospace; font-size: 6.8pt; line-height: 1.22; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="font-weight: bold; border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 1.5px; display: flex; justify-content: space-between;">
                        <span>TAVERN INDEX</span>
                        <span>☕🪙</span>
                    </div>
                    <div><strong>ROAST:</strong> Tamarind Wood</div>
                    <div><strong>PUPPY POOL:</strong> 9 PUPS + DAENG</div>
                    <div><strong>FIAT VALUE:</strong> ZERO</div>
                    <div><strong>SETTLEMENT:</strong> INSTANT</div>
                </div>
                <div style="font-size: 5.8pt; text-transform: uppercase; border-top: 0.5px solid #ccc; padding-top: 1px; text-align: right;">100% BEARER ASSET</div>
            </div>
        </header>

        <!-- DATELINE BAR -->
        <div style="display: flex; justify-content: space-between; align-items: center; font-family: 'Courier Prime', monospace; font-size: 6.8pt; padding: 2.5px 0; border-bottom: 2px solid #000; white-space: nowrap;">
            <div><strong>VOL. XXI • NO. 05</strong> • BLOCK: <strong>974,386</strong> • TUESDAY, 3 NOVEMBER 2026</div>
            <div>DOUBLE A3 8-PAGE BOOKLET • BANGKOK // PATHUM THANI</div>
        </div>

        <!-- FRONT PAGE LEAD BANNER -->
        <div style="text-align: center; margin-top: 2px; margin-bottom: 3.5px;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.4pt; text-transform: uppercase; letter-spacing: 0.12em; color: var(--ink-accent); font-weight: bold;">
                ■ MACRO PORTFOLIO ALLOCATION • THE 0% GAMBLE • BETTERTRADE 2026 SPECIAL REPORT
            </div>
            <h2 class="font-headline" style="font-size: 1.45rem; font-weight: 900; line-height: 1.06; margin: 1.5px 0; letter-spacing: -0.01em;">
                THE MOST RECKLESS TRADE IN ASIA: WHY HOLDING ZERO BITCOIN IS A 100% BET ON FIAT
            </h2>
            <div style="font-family: 'Courier Prime', monospace; font-size: 8.3pt; font-weight: bold; text-transform: uppercase; color: var(--ink-accent); margin-bottom: 2px;">
                THAI M2 EXPANDS 2.4-FOLD • WALL STREET INSTITUTIONS MANDATE 1% TO 10% ALLOCATIONS
            </div>
            <p style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.8pt; line-height: 1.22; opacity: 0.95; max-width: 98%; margin: 0 auto; border-bottom: 1.5px solid #000; padding-bottom: 3px;">
                At Bangkok's BetterTrade 2026 expo, Ajarn Tum skipped the maximalist preachings to deliver a cold mathematical reality check: with fiat rulers shrinking year upon year, the "conservative" saver sitting in 100% paper cash is running the most aggressive unhedged short in modern financial history.
            </p>
        </div>

        <!-- MAIN BODY SPREAD (COFFEE AD KICKED TO P4! LEAD HERO PIC IS MUCH BIGGER!) -->
        <div style="display: grid; grid-template-columns: 1.95fr 1.05fr; gap: 11px; align-items: stretch; flex-grow: 1;">
            <!-- Left 2-Column Broad: Big Hero Photo + 2-Column Lead Story Copy + 0% Gamble Matrix -->
            <div style="display: flex; flex-direction: column; justify-content: space-between;">
                <!-- HERO PHOTO: AJARN TUM ON STAGE (BIGGER!) -->
                <div style="border: 1.5px solid #000; padding: 4px; background: #faf8f5; margin-bottom: 4px;">
                    <div style="display: grid; grid-template-columns: 145px 1fr; gap: 10px; align-items: center;">
                        <img src="issue-05/ads/piriya_bettertrade_2026_crop.jpg" style="width: 100%; height: 60mm; object-fit: cover; object-position: top; display: block; border: 1px solid #000;">
                        <div style="font-size: 7.8pt; line-height: 1.24;">
                            <div style="font-family: 'Courier Prime', monospace; font-size: 6.8pt; font-weight: bold; color: var(--ink-accent); border-bottom: 1.5px solid #000; padding-bottom: 1.5px; margin-bottom: 2.5px;">
                                PLATE 1: AJARN TUM (PIRIYA SAMBANDARAKSA) AT BETTERTRADE 2026
                            </div>
                            <p style="text-indent: 0; font-family: 'Playfair Display', serif; font-style: italic; margin-bottom: 3px;">
                                <strong>"Bitcoin 0%: Not Holding Any Might Be Riskier Than You Think."</strong> Addressing thousands of retail investors at Bangkok's Samyan Mitrtown Hall, Piriya demonstrated through portfolio variance mathematics that zero allocation to an un-inflatable bearer asset is not a conservative hedge—it is a leveraged bet on sovereign debasement.
                            </p>
                            <div style="font-family: 'Courier Prime', monospace; font-size: 6.2pt; color: #555;">
                                BY DON SAMBANDARAKSA, EDITOR-IN-CHIEF
                            </div>
                        </div>
                    </div>
                </div>

                <!-- 2 Columns Lead Copy -->
                <div style="column-count: 2; column-gap: 10px; column-rule: 1px solid #ccc; text-align: justify; flex-grow: 1;">
                    <p class="p-copy drop-cap" style="font-size: 9.7pt; line-height: 1.34;">
                        On the exhibition stages of Samyan Mitrtown, where the efin <em>BetterTrade 2026</em> conference assembled Bangkok’s trading elite, the air was thick with the usual speculative narcotics: automated Forex bots, algorithmic candlestick sorcery, and day-traders hunting five-minute momentum scalps.
                    </p>
                    <p class="p-copy" style="font-size: 9.7pt; line-height: 1.34;">
                        Into this carnival of high-leverage hustle stepped <strong>Ajarn Tum</strong>—Piriya Sambandaraksa. Dressed in crisp white cotton and chinos, he carried neither laser-eyed banners nor apocalyptic decrees. Instead, he presented the gathered retail crowd with a slide so disarmingly understated it bordered on polite insolence: <em>"Bitcoin 0%: Not Holding Any Might Be Riskier Than You Think."</em>
                    </p>
                    <p class="p-copy" style="font-size: 9.7pt; line-height: 1.34;">
                        Beneath its velvet phrasing lay a mathematical wrecking ball aimed straight at conventional Thai wealth management. For generations, the middle-class investor in Sathorn and Silom has been taught an article of religious faith: cash is safety. Park your wealth in commercial bank fixed deposits at 1.5 per cent, clip coupons, and let the outside world pass you by.
                    </p>
                    <p class="p-copy" style="font-size: 9.7pt; line-height: 1.34;">
                        "We have been conditioned to believe that holding cash carries zero risk," Piriya observed quietly to a packed auditorium. "In reality, holding zero Bitcoin is not a neutral position. It is an active, aggressive, 100 per cent unhedged bet on paper fiat." Over the past decade and a half, the Bank of Thailand’s broad money supply (M2) has quietly expanded roughly <strong>2.4 times</strong>.
                    </p>
                    <p class="p-copy" style="font-size: 9.7pt; line-height: 1.34;">
                        "If you measure the length of a table with a ruler that shrinks ten per cent every few years," Piriya reminded the room, "you don't end up with more wood—you end up with broken furniture. When you measure investment returns against an inflating fiat denominator, supposed profits dissolve into the Chao Phraya River."
                    </p>
                    <p class="p-copy" style="font-size: 9.7pt; line-height: 1.34;">
                        Nor is this Austrian critique confined to the porches of the Citadel. Even the most conservative asset custodians now publicly mandate what was once career-ending heresy: BlackRock steers wealth managers towards 1% to 2%; Morgan Stanley sanctions 0% to 4%; Fidelity recommends 2% to 5%; and River Financial advocates 10%.
                    </p>
                </div>

                <!-- Allocation Matrix Box at Bottom of Left Column -->
                <div style="border: 1.5px solid #000; padding: 4px 6px; background: #faf8f5; font-family: 'Courier Prime', monospace; font-size: 6.6pt; line-height: 1.25; margin-top: 3.5px;">
                    <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1.5px; margin-bottom: 2px; display: flex; justify-content: space-between;">
                        <span>■ THE 0% GAMBLE: BENCHMARK ALLOCATIONS &amp; DRAWDOWN REALITY</span>
                        <span>BETTERTRADE 2026 DOSSIER</span>
                    </div>
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px;">
                        <div>
                            <div>• <strong>BLACKROCK (2024-2026):</strong> 1% - 2% Conservative Model</div>
                            <div>• <strong>MORGAN STANLEY:</strong> 0% - 4% Multi-Asset Wealth</div>
                            <div>• <strong>FIDELITY INVESTMENTS:</strong> 2% - 5% All-Weather Target</div>
                        </div>
                        <div style="border-left: 0.5px solid #ccc; padding-left: 8px;">
                            <div>• <strong>RIVER FINANCIAL:</strong> 10% Convexity Hedge</div>
                            <div>• <strong>THAI SAVER (0% BTC):</strong> 100% Unhedged Baht Short</div>
                            <div>• <strong>SET INDEX 10-YR REAL:</strong> -42% Adjusted for M2 Expansion</div>
                        </div>
                    </div>
                </div>
            </div>

                        <!-- Right Column: Booklet Index + Sathorn Currency Barometer + Stop Press -->
            <div style="border: 1.5px solid #000; padding: 5px 6.5px; background: #faf8f5; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <!-- Index Header -->
                    <div style="font-family: 'Courier Prime', monospace; font-size: 7.6pt; font-weight: bold; border-bottom: 1.5px solid #000; padding-bottom: 2px; text-transform: uppercase; color: var(--ink-accent); display: flex; justify-content: space-between;">
                        <span>IN THIS 8-PAGE BOOKLET</span>
                        <span>ISSUE 05</span>
                    </div>
                    
                    <div style="margin-top: 3.5px; font-size: 7.7pt; line-height: 1.25;">
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong style="color: var(--ink-accent);">PAGE 2 • MONASTIC DISPATCH &amp; FORUM</strong><br>
                            <em>From the Isle of Wight to Somdet:</em> Ajahn Jayasaro, Monastic Statistics &amp; Bitcoin Thailand 2026.
                        </div>
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong style="color: var(--ink-accent);">PAGE 3 • PROTOCOL FORENSICS &amp; MACRO</strong><br>
                            <em>The Accidental Fed:</em> XRPL 11-Year Integer Overflow, Chao Phraya Mining &amp; The Sathorn Axiom.
                        </div>
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px; background: #fdf2e9; padding: 2.5px; border-left: 2px solid var(--ink-accent);">
                            <strong style="color: var(--ink-accent);">PAGES 4–5 • THE SOVEREIGN CENTERFOLD</strong><br>
                            <strong>THE ARCHITECTURE OF TRUE GIVING:</strong> <em>Kathin Consensus</em>, Wat Khao Wanchai &amp; Ajahn Chah's Sleeping Dog (Plates 2 &amp; 3).
                        </div>
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong style="color: var(--ink-accent);">PAGE 6 • THE SEGREGATED WITNESS</strong><br>
                            <em>The Trojan Horse of Sathorn:</em> From HackingTeam to Pegasus, Thailand’s Spyware Appetite (Plate 4).
                        </div>
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong style="color: var(--ink-accent);">PAGE 7 • FAMILIARS &amp; 0-CONF WIRE</strong><br>
                            <em>Proof-of-Kibble Consensus:</em> Mother Daeng &amp; Nine Puppies at the Citadel, Dr. Balm &amp; Unconfirmed Dispatches (Plate 5).
                        </div>
                        <div style="padding-bottom: 2px; border-bottom: 1px solid #000;">
                            <strong style="color: var(--ink-accent);">PAGE 8 • THE SOVEREIGN MARKET</strong><br>
                            Citadel Coffee, Young Coconut Cake, Newsroom Colophon &amp; Nostr Directory.
                        </div>
                    </div>

                    <!-- SATHORN CURRENCY BAROMETER (LOWER RIGHT FEATURE) -->
                    <div style="border: 1.5px solid #000; background: #fff; padding: 4px 6px; margin-top: 4.5px; font-family: 'Courier Prime', monospace; font-size: 6.6pt; line-height: 1.25;">
                        <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 2px; display: flex; justify-content: space-between;">
                            <span>■ SATHORN CURRENCY BAROMETER</span>
                            <span>THE REAL DENOMINATOR</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin-bottom: 1px;">
                            <span>• 1 BITCOIN (BTC):</span><strong>฿3,450,000 / $102,400</strong>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin-bottom: 1px;">
                            <span>• 1 SATOSHI:</span><strong>฿0.0345 (29 SATS = ฿1.00)</strong>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin-bottom: 1px;">
                            <span>• THAI M2 SUPPLY (15-YR):</span><strong>+140% (2.4x EXPANSION)</strong>
                        </div>
                        <div style="display: flex; justify-content: space-between; margin-bottom: 1px;">
                            <span>• PURCHASING POWER (฿100):</span><strong>-58% SINCE 2011</strong>
                        </div>
                        <div style="border-top: 0.5px dashed #ccc; padding-top: 1.5px; margin-top: 2px; font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.5pt; line-height: 1.18; text-align: center; color: var(--ink-accent);">
                            “Holding zero Bitcoin is an aggressive 100% unhedged bet on paper fiat.” — Ajarn Tum
                        </div>
                    </div>

                    <!-- STOP PRESS: 0-CONF MEMPOOL TELEGRAPH -->
                    <div style="border: 1px solid #000; background: #faf8f5; padding: 3.5px 5.5px; margin-top: 4.5px; font-family: 'Courier Prime', monospace; font-size: 6.3pt; line-height: 1.22;">
                        <div style="background: #000; color: #fff; padding: 1px 3px; font-weight: bold; text-transform: uppercase; display: flex; justify-content: space-between; margin-bottom: 2px;">
                            <span>■ STOP PRESS • 0-CONF TELEGRAPH</span>
                            <span>⚡ LATE WIRE</span>
                        </div>
                        <div style="margin-bottom: 1.5px;">
                            <strong>HASH RATE ATH:</strong> Global hash breaches 728 EH/s as Mekong hydro miners join the global pool.
                        </div>
                        <div>
                            <strong>TREASURY CLARIFICATION:</strong> Thai Revenue Dept affirms individual self-custodied UTXO holdings face zero capital gains reporting.
                        </div>
                    </div>
                </div>

                <div style="border-top: 1px solid #000; padding-top: 2.5px; font-family: 'Courier Prime', monospace; font-size: 6.2pt; text-transform: uppercase; color: #555; text-align: center;">
                    PRINTED ON DOUBLE-SIDED A3 • FOLDED INTO A4 BOOKLET
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 05</div>
            <div>BLOCK HEIGHT: 974,386 • 1 SAT/vB</div>
            <div>PAGE 1 OF 8 (FRONT COVER)</div>
        </div>
    </div>
"""

PAGE_2_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • TUESDAY, 3 NOVEMBER 2026</div>
            <div>MONASTIC DISPATCH, EDITORIAL &amp; THE SOVEREIGN FORUM</div>
            <div>PAGE 2 OF 8</div>
        </div>

        <!-- TOP SECTION: AJAHN JAYASARO TRIBUTE -->
        <div style="border-bottom: 2px solid #000; padding-bottom: 4px; margin-bottom: 4px;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.08em;">
                ■ SANGHA HERITAGE • MONASTIC DIPLOMACY • HISTORIC ELEVATION
            </div>
            <h2 class="font-headline" style="font-size: 1.36rem; font-weight: 900; line-height: 1.08; margin: 1.5px 0;">
                FROM THE ISLE OF WIGHT TO SOMDET: THE QUIET MIRACLE OF AJAHN JAYASARO
            </h2>
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.9pt; line-height: 1.22; margin-bottom: 4px; color: var(--ink-secondary);">
                Born Shaun Michael Chiverton in England, ordained under Luang Pho Chah at Wat Nong Pah Pong, and elevated to Somdet Phra Maha Phatcharayanamuni: why true spiritual sovereignty transcends passport borders and bureaucratic lineage.
            </div>

            <div style="column-count: 3; column-gap: 11px; column-rule: 1px solid #ccc; text-align: justify;">
                <p class="p-copy drop-cap" style="font-size: 9.8pt; line-height: 1.34;">
                    In an historic milestone for the Thai Sangha that reverberates far beyond the kingdom's borders, Venerable Ajahn Jayasaro was recently elevated by royal decree to the supreme monastic rank of <strong>Somdet Phra Maha Phatcharayanamuni</strong>. In the seven-century recorded history of the Siamese ecclesiastic hierarchy, he becomes the first foreign-born monk to attain the exalted rank of Somdet—second only to the Supreme Patriarch himself.
                </p>
                <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                    To those who follow the lineage of the late Luang Pho Chah of Wat Nong Pah Pong, Ajahn Jayasaro's trajectory is the antithesis of institutional ladder-climbing. Born Shaun Michael Chiverton on the Isle of Wight in 1958, he embarked on an overland quest to Asia in his youth, seeking a living lineage that wedded rigorous philosophical enquiry with unyielding ascetic discipline.
                </p>
                <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                    Arriving in Ubon Ratchathani in 1978, he surrendered his Western assumptions on the swept-dirt paths of the forest monastery. Ordained as a bhikkhu in 1980 with Ajahn Chah as his preceptor, he served as abbot of the international monastery Wat Pah Nanachat from 1997 to 2002 before retiring into solitary practice at Ban Rai Tor See hermitage in the foothills of Pak Chong.
                </p>
                <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                    Chairman Emeritus Uncle Chaloke Sambandaraksa, whose annual Kathin pilgrimage to Wat Khao Wanchai takes him regularly through the Pak Chong valleys, hailed the elevation as a masterclass in quiet merit: <em>"In an age where Bangkok commentators love to sensationalise every monastic misstep, here stands a living exemplar of the Dhamma who has never sought titles, never solicited media cameras, and yet commands the deepest reverence of the palace, the Sangha, and ordinary villagers alike."</em>
                </p>
                <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                    Uncle Chaloke offered a necessary statistical corrective to secular cynics: Thailand is home to over <strong>250,000 ordained Buddhist monks</strong> across 40,000 temples. If three or four rogue figures make the tabloid headlines each year for illicit behaviour, that represents a delinquency rate of 0.0016%—a record of moral discipline that would make any secular parliament, corporate boardroom, or constabulary blush with envy.
                </p>
                <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                    Ajahn Jayasaro's life proves that true sovereignty is an inward achievement. When an Englishman can sit barefoot beneath an Ubon bodhi tree, master archaic Isan idioms, translate profound psychological insights into flawless Thai prose, and be elevated to the highest ecclesiastical council, it reminds us that sound practice—like sound money—knows no borders, no race, and no central gatekeeper.
                </p>
            </div>
        </div>

        <!-- STATISTICAL CORRECTIVE & PULL QUOTE BANNER -->
        <div style="border: 1.5px solid #000; background: #faf8f5; padding: 4px 8px; margin-bottom: 4px; display: flex; justify-content: space-between; align-items: center;">
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-weight: bold; font-size: 9.0pt; color: var(--ink-accent);">
                “Sound practice—like sound money—knows no borders, no race, and no central gatekeeper.”
            </div>
            <div style="font-family: 'Courier Prime', monospace; font-size: 6.8pt; font-weight: bold;">
                SANGHA CENSUS: 250,000 MONKS • 40,000 TEMPLES • 0.0016% DELINQUENCY
            </div>
        </div>

        <!-- LOWER SECTION: BITCOIN THAILAND 2026 (BIGGER!) + FLOURLESS MATCHA CAKE (BIGGER!) -->
        <div style="display: grid; grid-template-columns: 1.15fr 0.85fr; gap: 11px; align-items: stretch; flex-grow: 1;">
            <!-- Left Column: Bitcoin Thailand Conference 2026 Display Ad (With Larger Artwork!) -->
            <div style="border: 1.5px solid #000; padding: 6px 8px; background: #faf8f5; display: flex; flex-direction: column; justify-content: space-between; font-family: 'Courier Prime', monospace; font-size: 7.1pt; line-height: 1.28;">
                <div>
                    <div style="background: #000; color: #fff; text-align: center; font-weight: bold; padding: 2px; font-size: 7.4pt; letter-spacing: 0.06em;">
                        ★ THE OFFICIAL SOVEREIGN GATHERING ★
                    </div>
                    <div style="text-align: center; font-family: 'Playfair Display', serif; font-size: 11.2pt; font-weight: 900; margin: 3px 0 1px 0;">
                        BITCOIN THAILAND CONFERENCE 2026
                    </div>
                    <div style="text-align: center; font-size: 6.8pt; border-bottom: 1.5px solid #000; padding-bottom: 3px; margin-bottom: 4px;">
                        SAMYAN MITRTOWN HALL • 5TH FL, BANGKOK • 28–29 NOV 2026
                    </div>
                    
                    <div style="display: grid; grid-template-columns: 110px 1fr; gap: 9px; align-items: center; margin-bottom: 5px;">
                        <img src="issue-05/ads/ad_bitcoin_thailand_2026_hires.jpg" style="width: 100%; height: auto; border: 1.5px solid #000; display: block;">
                        <div>
                            <strong style="color: var(--ink-accent); font-size: 7.4pt;">RIGHT SHIFT • TWO DAYS OF IMMUTABLE DIALOGUE</strong><br>
                            Featuring Ajarn Tum (Piriya Sambandaraksa), Uncle Chaloke, and international cypherpunks on the future of sound money, Lightning scaling, and sovereign self-custody.
                        </div>
                    </div>

                    <div style="margin-bottom: 3px;">
                        <strong>1. PLEB PASS (฿2,190):</strong> Standing room behind bronze bust of Michael Saylor &amp; municipal water cooler access.
                    </div>
                    <div style="margin-bottom: 3px;">
                        <strong>2. SUPPORTER PASS (฿5,190):</strong> Plastic seat within 40m of main stage &amp; front-row view of hardware wallet live demos.
                    </div>
                    <div style="margin-bottom: 3px;">
                        <strong>3. THE WHALE PASS™ (฿160,000):</strong> Velvet-rope bunker access, wagyu jerky cured in Antminer S21 exhaust heat, and 3-minute audience with Singapore VCs.
                    </div>
                    <div style="margin-bottom: 3px;">
                        <strong>4. CITADEL SOVEREIGN BUNGALOW (1.0 BTC):</strong> Faraday nap pod, unlimited tamarind espresso, and zero Web3 gaming panels.
                    </div>
                </div>

                <div style="border-top: 1.5px solid #000; padding-top: 3px; font-size: 6.5pt; text-align: center;">
                    FIAT ACCEPTED RELUCTANTLY. ALL SALES IMMUTABLE.<br>
                    <strong>BOOK PASSES: BITCOINTHAILAND.CO • NOSTR DM</strong>
                </div>
            </div>

            <!-- Right Column: Flourless Matcha Dream Cake Poster (BIGGER!) -->
            <div style="border: 1.5px solid #000; padding: 6px 8px; background: #faf8f5; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="background: var(--ink-accent); color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 7.0pt; font-weight: bold; padding: 2px; text-transform: uppercase;">
                        🍵 BAKERY SPOTLIGHT • CITADEL COFFEE ROASTERS
                    </div>
                    <img src="issue-05/ads/citadel_coffee_matcha_cake.png" style="width: 100%; height: 84mm; object-fit: cover; display: block; margin: 4px auto; border: 1px solid #ccc;">
                    <div style="font-family: 'Playfair Display', serif; font-size: 10.2pt; font-weight: bold; text-align: center; margin-top: 3px; color: var(--ink-accent);">
                        FLOURLESS MATCHA DREAM CAKE 100.-
                    </div>
                    <div style="font-size: 8.0pt; line-height: 1.26; text-align: justify; margin-top: 3px;">
                        Crafted daily at the Bitcoin Citadel without a single gram of grain flour or wheat fillers. Bound with crushed almonds, ceremonial-grade Japanese green tea from Uji, and pure pasture butter. Zero glucose spikes. Pure sustained brain fuel.
                    </div>
                </div>

                <div style="border-top: 1px solid #000; padding-top: 3px; font-family: 'Courier Prime', monospace; font-size: 6.4pt; text-transform: uppercase; color: #555; text-align: center;">
                    ZERO FLOUR • ZERO FIAT DEBASEMENT • PAY IN SATS AT THE COUNTER
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 05</div>
            <div>BLOCK HEIGHT: 974,386 • 1 SAT/vB</div>
            <div>PAGE 2 OF 8 (MONASTIC DISPATCH &amp; FORUM)</div>
        </div>
    </div>
"""

PAGE_3_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • TUESDAY, 3 NOVEMBER 2026</div>
            <div>PROTOCOL FORENSICS &amp; MACRO INVESTIGATION</div>
            <div>PAGE 3 OF 8</div>
        </div>

        <!-- ARTICLE HEADER: THE ACCIDENTAL FED -->
        <div style="border-bottom: 1.5px solid #000; padding-bottom: 2.5px; margin-bottom: 4px;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.08em;">
                ■ PROTOCOL FORENSICS • 11-YEAR ZERO-DAY VULNERABILITY • SPECIAL REPORT
            </div>
            <h2 class="font-headline" style="font-size: 1.34rem; font-weight: 900; line-height: 1.08; margin: 1.5px 0;">
                THE ACCIDENTAL FED: INSIDE THE 100-BILLION-TOKEN ODOMETER
            </h2>
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.9pt; line-height: 1.22; color: var(--ink-secondary);">
                When RippleX rushed out emergency patch xrpld 3.4.1 to squash an eleven-year-old integer overflow, they spared the financial elite an exquisite embarrassment: a cross-border ledger that could print infinite tokens out of a rounding error.
            </div>
        </div>

        <!-- UPPER TEXT: 3 COLUMNS -->
        <div style="column-count: 3; column-gap: 11px; column-rule: 1px solid #ccc; text-align: justify; margin-bottom: 3px;">
            <p class="p-copy drop-cap" style="font-size: 9.7pt; line-height: 1.33;">
                For over a decade, marketing pitchmen for the XRP Ledger have serenaded international central bankers and commercial SWIFT consortiums with a soothing lullaby: here, they promised, was the adult in the room. Unlike the unwashed cypherpunks tinkering with Bitcoin, XRPL offered an enterprise-grade, consensus-driven financial superhighway tailored for sovereign settlements.
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.33;">
                Then arrived security researchers Cayden Liao and the forensic auditing collective at Veria AI. Rummaging through the C++ source code of the Ripple reference node (`xrpld`), they uncovered a vulnerability that reads like a high-school arithmetic comedy: an eleven-year-old integer overflow sitting squarely inside the core payment engine.
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.33;">
                By manipulating complex multi-currency liquidity paths across order books, an attacker could trigger a mathematical wrap-around in a 64-bit unsigned integer counter. Much like an abused mechanical taximeter clicking past 999,999 miles and rolling back to zero, the engine could be tricked into evaluating astronomical negative debts as colossal positive balances.
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.33;">
                Had the flaw been exploited on the live mainnet, an attacker could have conjured billions of unbacked XRP out of the digital ether, completely breaking the sacred 100-billion supply ceiling and transforming the token into an accidental Federal Reserve printing press.
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.33;">
                To their credit, RippleX engineers recognized the existential threat, paid out a bounty, and mobilized validators to pass emergency patch `xrpld 3.4.1`. Yet the episode arrived on the heels of the `XLS-56` batch transaction glitch and the `fixCleanup3_4_0` validator stall, exposing the brittle complexity that inevitably plagues systems trying to bolt banking features into a shared state machine.
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.33;">
                The contrast with Bitcoin could hardly be more profound. In Bitcoin Core, the supply cap is protected by elementary, uncompromising invariant checks: `money.h` enforces a strict 21-million limit (`MAX_MONEY = 21000000 * COIN`), and every transaction input and output is asserted against zero and total value before signature verification even commences. Bitcoin does not need emergency patches to keep its odometer from rolling backward.
            </p>
        </div>

        <!-- MIDDLE DOSSIER BOX: ANATOMY OF A 64-BIT INTEGER WRAP-AROUND -->
        <div style="border: 1.5px solid #000; padding: 4px 6px; background: #faf8f5; font-family: 'Courier Prime', monospace; font-size: 6.6pt; line-height: 1.25; margin-bottom: 3.5px;">
            <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 2px; display: flex; justify-content: space-between;">
                <span>■ ANATOMY OF A 64-BIT INTEGER WRAP-AROUND vs. BITCOIN CORE INVARIANT</span>
                <span>VERIA AI AUDIT DOSSIER</span>
            </div>
            <div style="display: grid; grid-template-columns: 1.2fr 1fr; gap: 8px;">
                <div>
                    <div>• <strong>AFFECTED RELEASES:</strong> Ripple xrpld v0.20 through v3.4.0 (11 continuous years).</div>
                    <div>• <strong>MECHANISM:</strong> Unchecked Arithmetic Underflow in Cross-Currency Path Finding.</div>
                    <div>• <strong>RISK FACTOR:</strong> Infinite token minting exceeding the 100,000,000,000 hard ceiling.</div>
                </div>
                <div style="border-left: 0.5px solid #ccc; padding-left: 6px;">
                    <div><strong>BITCOIN CORE INVARIANT:</strong></div>
                    <div><code>CAmount nValue; // int64_t bounded by 21,000,000 * 100,000,000</code></div>
                    <div><code>MoneyRange(nValue) { return (nValue &gt;= 0 &amp;&amp; nValue &lt;= MAX_MONEY); }</code></div>
                    <div style="color: var(--ink-accent); font-weight: bold;">Simplicity is the only real cryptographic shield.</div>
                </div>
            </div>
        </div>

        <!-- LOWER SECTION: SATHORN AXIOM & CHAO PHRAYA MINING (LEFT) + DUAL CITADEL ADS (RIGHT) -->
        <div style="display: grid; grid-template-columns: 1.25fr 1fr; gap: 10px; align-items: stretch; flex-grow: 1;">
            <!-- Left: Sathorn Axiom & Chao Phraya Hydro Mining -->
            <div style="border: 1.5px solid #000; padding: 5px 7px; background: #faf8f5; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="font-family: 'Courier Prime', monospace; font-size: 7.0pt; font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 3px;">
                        ■ THE SHRINKING RULER OF SATHORN • PIRIYA'S AXIOM CONTINUED
                    </div>
                    <p class="p-copy" style="font-size: 9.3pt; line-height: 1.30; margin-bottom: 3px;">
                        Addressing the retail trading mindset at BetterTrade, Ajarn Tum reminded the audience that chasing 100x altcoins is merely a symptom of a debased monetary base: when the unit of account shrinks constantly, people are forced into speculative roulette just to stand still.
                    </p>
                    <p class="p-copy" style="font-size: 9.3pt; line-height: 1.30; margin-bottom: 3px;">
                        Yet Bitcoin demands severe psychological maturity. "Size your position so you can sit through a brutal fifty-per-cent drawdown without your hands trembling over the panic button," he warned. He concluded with a two-line dictum:
                    </p>
                    <div style="background: #fff; border: 1px solid #000; padding: 3px 5px; font-family: 'Playfair Display', serif; font-style: italic; font-weight: bold; font-size: 8.8pt; line-height: 1.22; color: var(--ink-accent); text-align: center; margin-bottom: 3px;">
                        “Hold baht only as much as you are willing to let inflation eat;<br>
                        and hold Bitcoin only as much as you can ride out a correction.”
                    </div>

                    <div style="border-top: 1px solid #000; padding-top: 3px; margin-top: 3px;">
                        <div style="font-family: 'Courier Prime', monospace; font-size: 6.8pt; font-weight: bold; color: var(--ink-accent); margin-bottom: 1.5px;">
                            ■ TERAHASH ON THE CHAO PHRAYA: HYDROECONOMIC CURTAILMENT
                        </div>
                        <p class="p-copy" style="font-size: 8.8pt; line-height: 1.26;">
                            Upstream from Nakhon Sawan to Chiang Rai, seasonal river run-off frequently overwhelms provincial substation capacities. By installing modular, containerized mining pods directly at small weir installations, private operators are monetizing curtailed hydropower without requiring state grid subsidies.
                        </p>
                    </div>
                </div>
                <div style="font-family: 'Courier Prime', monospace; font-size: 6.0pt; text-align: right; color: #555; border-top: 0.5px solid #ccc; padding-top: 1.5px;">
                    EDITORIAL ARCHIVE • SATHORN MACRO &amp; INFRASTRUCTURE SERIES
                </div>
            </div>

            <!-- Right: Dual Citadel Display Ads (Thai Style Ice Coffee + Fresh Young Coconut Cake) -->
            <div style="display: flex; flex-direction: column; justify-content: space-between; gap: 6px;">
                <!-- Ad 1: Thai Style Ice Coffee -->
                <div style="border: 1.5px solid #000; padding: 4.5px 6px; background: #faf8f5;">
                    <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.6pt; font-weight: bold; padding: 1.5px; text-transform: uppercase;">
                        ☕ CITADEL SIGNATURE • THAI STYLE ICE COFFEE (90.-)
                    </div>
                    <img src="issue-05/ads/citadel_coffee_thai_style.png" style="width: 100%; height: 65mm; object-fit: cover; display: block; margin: 2.5px auto; border: 0.5px solid #ccc;">
                    <div style="font-size: 7.4pt; line-height: 1.20; text-align: center;">
                        Rich double-shot espresso sweetened with real condensed milk over ice. The definitive fuel for node auditing and long-range macro reading. Served daily at the Bitcoin Citadel.
                    </div>
                </div>

                <!-- Ad 2: Fresh Citadel Young Coconut Cake -->
                <div style="border: 1.5px solid #000; padding: 4px 6px; background: #faf8f5;">
                    <div style="background: var(--ink-accent); color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.6pt; font-weight: bold; padding: 1.5px; text-transform: uppercase;">
                        🥥 CITADEL BAKERY • YOUNG COCONUT CAKE (110.-)
                    </div>
                    <div style="display: grid; grid-template-columns: 55px 1fr; gap: 7px; align-items: center; margin-top: 2.5px;">
                        <img src="issue-05/ads/citadel_coconut_cake.jpg" style="width: 100%; height: 34mm; object-fit: cover; border: 0.5px solid #000; display: block;">
                        <div style="font-size: 7.2pt; line-height: 1.20;">
                            Clouds of tender chiffon cake layered with fresh Nam Hom coconut cream. Baked daily at the Citadel kitchen. Pay in sats over Lightning!
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 05</div>
            <div>BLOCK HEIGHT: 974,386 • 1 SAT/vB</div>
            <div>PAGE 3 OF 8 (PROTOCOL FORENSICS &amp; MACRO)</div>
        </div>
    </div>
"""

PAGE_4_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • TUESDAY, 3 NOVEMBER 2026</div>
            <div>THE CENTERFOLD SPREAD • MONASTIC ECONOMICS &amp; DHAMMA • PART I</div>
            <div>PAGE 4 OF 8</div>
        </div>

        <!-- CONTINUOUS CENTERFOLD SPREAD BANNER -->
        <div style="border-bottom: 2px solid #000; padding-bottom: 3px; margin-bottom: 4px; text-align: center;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.4pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.12em;">
                ■ THE SOVEREIGN CENTERFOLD • MONASTIC ECONOMICS • APPLIED DHAMMA
            </div>
            <h2 class="font-headline" style="font-size: 1.40rem; font-weight: 900; line-height: 1.08; margin: 2px 0;">
                ONE PIECE OF CLOTH, THREE HELPINGS OF MERIT: THE 2,500-YEAR KATHIN CONSENSUS
            </h2>
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.8pt; line-height: 1.22; color: var(--ink-secondary);">
                Returning from his annual pilgrimage to Wat Khao Wanchai in Pak Chong, Chairman Emeritus Uncle Chaloke Sambandaraksa unpacks the ancient protocol of the robe offering, where scarcity creates solidarity and intention settles the ledger.
            </div>
        </div>

        <!-- MAIN SPREAD: 2 COLUMNS (LEFT: STORY + KICKED COFFEE DISPLAY AD // RIGHT: 3 INTENTIONS & 500-BAHT MATRIX) -->
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 13px; align-items: stretch; flex-grow: 1;">
            <!-- Column 1: Story Opening + Wat Khao Wanchai Field Notes + KICKED COFFEE AD -->
            <div style="display: flex; flex-direction: column; justify-content: space-between; text-align: justify;">
                <div>
                    <p class="p-copy drop-cap" style="font-size: 9.8pt; line-height: 1.35;">
                        Returning from his annual pilgrimage to Wat Khao Wanchai amidst the limestone crags of Pak Chong—a journey he has undertaken faithfully for more than a decade—Chairman Emeritus Uncle Chaloke Sambandaraksa settled into the newsroom chair to explain why this solitary autumn ritual stands as the "great giving" of the Buddhist year.
                    </p>
                    <p class="p-copy" style="font-size: 9.8pt; line-height: 1.35;">
                        In our era of industrial excess, where petrochemical polyester pours from automated looms by the mega-tonne, the spiritual gravity of the Kathin robe is easily obscured. As Uncle Chaloke reminded listeners: <em>"Two thousand five hundred years ago in the Ganges basin, there were no weaving mills."</em> Monastic cloth was exceptionally rare—pieced together by wandering mendicants from discarded rags, shrouds, and scraps salvaged from charnel grounds, washed, boiled with tree bark, and stitched by hand.
                    </p>
                    <p class="p-copy" style="font-size: 9.8pt; line-height: 1.35;">
                        The Vinaya code regulates the ceremony with mathematical austerity: First, the <strong>Strict Window</strong>: Kathin may only be offered during the single lunar month immediately following the three-month rains retreat (<em>Vassa</em>). Second, <strong>One Per Temple</strong>: each monastery may accept the offering exactly once in any twelve-month cycle. Third, the <strong>Common Robe</strong>: in a <em>Kathin Samakkhi</em> (communal Kathin), there is no solitary patron, no executive committee, and no high-society photo-op. It is one unadorned robe offered by the collective body of ordinary villagers.
                    </p>
                </div>

                <!-- Callout Banner: Wat Khao Wanchai Field Notes -->
                <div style="border: 1.5px solid #000; background: #faf8f5; padding: 4px 6px; font-family: 'Courier Prime', monospace; font-size: 6.6pt; line-height: 1.24; margin-bottom: 3.5px;">
                    <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 0.5px solid #ccc; padding-bottom: 1px; margin-bottom: 1.5px; display: flex; justify-content: space-between;">
                        <span>■ PILGRIMAGE FIELD NOTES: WAT KHAO WANCHAI, PAK CHONG</span>
                        <span>OCT 2026</span>
                    </div>
                    <div>• <strong>MONASTERY ELEVATION:</strong> Forest mountain refuge; limestone cliffs; unpaved footpaths.</div>
                    <div>• <strong>LINEAGE:</strong> Forest tradition of Luang Pho Chah &amp; strict Vinaya observance.</div>
                    <div>• <strong>PILGRIM CONSENSUS:</strong> Arrive before dawn; sweep temple stairs; offer alms with silent reverence.</div>
                </div>

                <!-- KICKED CITADEL COFFEE DISPLAY POSTER (PICCOLO LATTE) -->
                <div style="border: 1.5px solid #000; padding: 5px 6px; background: #faf8f5;">
                    <div style="background: var(--ink-accent); color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.8pt; font-weight: bold; padding: 1.5px; text-transform: uppercase; letter-spacing: 0.05em;">
                        ☕ CITADEL COFFEE SIGNATURE • MONASTIC REPAST
                    </div>
                    <img src="issue-05/ads/citadel_coffee_piccolo.png" style="width: 100%; height: 52mm; object-fit: cover; display: block; margin: 3px auto; border: 0.5px solid #ccc;">
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.4pt; line-height: 1.20; text-align: center; color: var(--ink-secondary); padding: 1px 2px;">
                        <strong>Piccolo Latte 90.-</strong> Single-origin Chiang Rai Arabica extracted with precision and steamed with silky microfoam. Served daily at the Citadel Roastery, Pathum Thani. The definitive fuel for dawn chanting and long-range contemplation.
                    </div>
                    <div style="border-top: 0.5px solid #ccc; padding-top: 1.5px; margin-top: 2px; font-family: 'Courier Prime', monospace; font-size: 6.0pt; text-align: center; color: #555;">
                        PAY IN SATS OVER LIGHTNING • 100% BEARER COFFEE
                    </div>
                </div>
            </div>

            <!-- Column 2: The Three Epochs of Intention & Moral Matrix -->
            <div style="display: flex; flex-direction: column; justify-content: space-between; text-align: justify;">
                <div>
                    <h3 class="font-headline" style="font-size: 10.8pt; font-weight: bold; text-transform: uppercase; border-bottom: 1.5px solid #000; padding-bottom: 1.5px; margin-bottom: 3px; color: var(--ink-accent);">
                        The Three Epochs of Intention
                    </h3>
                    <p class="p-copy" style="font-size: 9.8pt; line-height: 1.35;">
                        Crucially, Uncle Chaloke explained, merit (<em>puñña</em>) is not a physical commodity traded across an exchange counter; it is mental purification structured across three distinct temporal epochs:
                    </p>
                    <div style="background: #faf8f5; border: 1px solid #000; padding: 4.5px 6.5px; font-family: 'Courier Prime', monospace; font-size: 6.8pt; line-height: 1.26; margin-bottom: 3.5px;">
                        <div>• <strong>PUBBA-CETANĀ (Pre-Settlement):</strong> The joyful planning and sacrifice in the weeks beforehand.</div>
                        <div>• <strong>MUÑCANA-CETANĀ (Execution):</strong> The resolute surrender at the exact moment the cloth is relinquished.</div>
                        <div>• <strong>APARA-CETANĀ (Perpetual Memory):</strong> The recurring, uncorrupted recollection of the gift days, months, and decades later (<em>cāgānussati</em>).</div>
                    </div>
                    <p class="p-copy" style="font-size: 9.8pt; line-height: 1.35;">
                        <em>"Just the uncorrupted intention to offer Kathin is already the full fruit of merit,"</em> Uncle Chaloke noted. <em>"The intention alone settles the block; the outward ceremony is merely the physical broadcast."</em>
                    </p>
                    <p class="p-copy" style="font-size: 9.8pt; line-height: 1.35;">
                        He cited a famous aphorism of Luang Pho Ruesi Ling Dam: participate in Kathin sincerely with your own hands at least once in your human lifetime, and you are granted an ironclad guarantee against falling into the lower realms—<em>"for at least one lifetime; as for your second lifetime, well... we shall have to negotiate that later."</em>
                    </p>
                    <p class="p-copy" style="font-size: 9.8pt; line-height: 1.35;">
                        For those watching distant livestreams from Bangkok office cubicles, Uncle Chaloke offered a tart warning against digital complacency: clicking <em>"Anumodana Krub"</em> in a Facebook comment section does not close the circuit. <em>"Turn off notifications, sit in silence for two minutes, and genuinely rejoice in the monastery's good fortune. That is real mind-training."</em>
                    </p>
                </div>

                <!-- Framed Moral Matrix Dossier -->
                <div style="border: 1.5px solid #000; padding: 4.5px 6px; background: #faf8f5; font-family: 'Courier Prime', monospace; font-size: 6.6pt; line-height: 1.25; margin-bottom: 3px;">
                    <div style="background: #000; color: #fff; text-align: center; font-weight: bold; padding: 1.5px; font-size: 6.6pt; text-transform: uppercase; margin-bottom: 2.5px;">
                        ■ THE 500-BAHT MULTIPLIER &amp; THE PURITY COEFFICIENT
                    </div>
                    <div>• 500 Baht from a distracted, careless donor = 500 Baht Value</div>
                    <div>• 500 Baht from a mind keeping the 5 Precepts = 5,000 to 50,000 Multiplier</div>
                    <div style="margin-top: 1.5px; border-top: 0.5px dashed #ccc; padding-top: 1.5px;">
                        <strong>OPERATIONAL CEREMONY SEQUENCE:</strong> 1. Namo (Homage) ➔ 2. Refuge in Triple Gem ➔ 3. Pañca-sīla (Five Precepts) ➔ 4. Words of Offering.
                    </div>
                </div>

                <div style="background: #faf8f5; border: 1.5px solid #000; padding: 3px 6px; font-family: 'Courier Prime', monospace; font-size: 6.8pt; display: flex; justify-content: space-between; align-items: center;">
                    <span>■ SPREAD CONTINUES ACROSS THE GUTTER</span>
                    <span style="font-weight: bold; color: var(--ink-accent);">TURN TO PAGE 5 →</span>
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 05</div>
            <div>BLOCK HEIGHT: 974,386 • 1 SAT/vB</div>
            <div>PAGE 4 OF 8 (CENTERFOLD SPREAD • LEFT)</div>
        </div>
    </div>
"""

PAGE_5_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • TUESDAY, 3 NOVEMBER 2026</div>
            <div>THE CENTERFOLD SPREAD • MONASTIC ECONOMICS &amp; DHAMMA • PART II</div>
            <div>PAGE 5 OF 8</div>
        </div>

        <!-- HERO WOODCUT PLATE: SLEEPING DOG OF UBON -->
        <div style="border: 1.5px solid #000; padding: 3.5px; background: #faf8f5; margin-bottom: 3.5px;">
            <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.6pt; font-weight: bold; padding: 1.5px; text-transform: uppercase; letter-spacing: 0.06em;">
                PLATE 2: THE SEVERED CORD &amp; THE SLEEPING DOG OF UBON
            </div>
            <img src="issue-05/ads/severed_cord_sleeping_dog_ubon_trimmed.jpg" style="width: 100%; height: auto; display: block; margin: 2px auto; border: 0.5px solid #ccc;">
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.4pt; line-height: 1.18; text-align: justify; color: var(--ink-secondary); padding: 1px 2px 0 2px;">
                <strong>Plate 2: The Severed Cord &amp; The Sleeping Dog of Wat Nong Pah Pong.</strong> Observing a stray mongrel asleep on the stone terrace under the forest trees, Luang Pho Chah delivered a timeless lesson to Uncle Chaloke: <em>“Our only job in keeping a dog is to feed it; growing up is the dog's job, not ours.”</em> The donor walking into the trees with severed cord trailing behind illustrates the pure legal doctrine of non-possession.
            </div>
        </div>

        <!-- 3-COLUMN STORY BODY -->
        <div style="column-count: 3; column-gap: 11px; column-rule: 1px solid #ccc; text-align: justify; margin-bottom: 3px; flex-grow: 1;">
            <p class="p-copy drop-cap" style="font-size: 9.75pt; line-height: 1.34;">
                When co-host Piriya raised a dilemma that plagues well-meaning donors—the perennial headlines of temple abbots mismanaging funds or buying luxury cars—Uncle Chaloke delivered a verdict as sharp as a razor: give with faith, and instantly snip the cord.
            </p>
            <p class="p-copy" style="font-size: 9.75pt; line-height: 1.34;">
                <em>"Give it, and let it be cut off, loose, and completely free,"</em> he insisted. <em>"Never follow your donation around the courtyard acting like you still own it."</em>
            </p>
            <p class="p-copy" style="font-size: 9.75pt; line-height: 1.34;">
                In modern criminal law, courts uphold the doctrine of separate offences (<em>Tang Kam, Tang Wara</em>): different acts committed by different parties at different times cannot be legally conflated. The donor’s case closes the millisecond the alms leave the palm. What a custodian does with the funds is an entirely separate indictment on their own cosmic ledger.
            </p>
            <p class="p-copy" style="font-size: 9.75pt; line-height: 1.34;">
                To illuminate the point, Uncle Chaloke recounted an encounter with the legendary forest master Luang Pho Chah at Wat Nong Pah Pong in Ubon Ratchathani decades ago. Observing a stray mongrel dog asleep on the stone terrace, Ajahn Chah delivered the core dictum: <em>“Our only job in keeping a dog is to feed it. Growing up is the dog's job, not ours.”</em>
            </p>
            <p class="p-copy" style="font-size: 9.75pt; line-height: 1.34;">
                If you feed a dog and then spend your afternoon pulling its ears and stretching its limbs to force it to grow faster, you will merely torment yourself and terrify the animal. When you offer alms to a monk or a temple, your duty ends with the feeding. The spiritual cultivation of the monastery belongs to the Sangha.
            </p>
            <p class="p-copy" style="font-size: 9.75pt; line-height: 1.34;">
                The discussion concluded with a stern warning against the supreme spiritual pollutant of our era: the algorithmic social media feed. Uncle Chaloke observed that mobile phones and social networks are actively hollowing out contemplation. While strict forest monasteries strictly forbid monks from carrying personal handsets, elsewhere the sight of saffron robes browsing short-form video feeds in secluded huts has become a tragic parody of monastic renunciation.
            </p>
            <p class="p-copy" style="font-size: 9.75pt; line-height: 1.34;">
                Quoting an ancient warning shared decades ago by a Turkish trading friend—echoing the Old Testament prophecy of Hosea—Uncle Chaloke cautioned: <strong>“Do not plant a seed of wind; for it will grow up and become a hurricane.”</strong> In Buddhist psychology, mental torment (<em>papañca</em>) starts with a single careless glance (<em>vitakka</em>) before compounding into an inescapable mental storm (<em>vicāra</em>).
            </p>
            <p class="p-copy" style="font-size: 9.75pt; line-height: 1.34;">
                The only antidote is rigorous mental athletics. If you allow the algorithmic breeze to whisper unchallenged into your handset, you will inevitably reap the whirlwind.
            </p>
        </div>

        <!-- LOWER CALLOUT BOX: THE BOXER'S LEGS -->
        <div style="border: 1.5px solid #000; padding: 4px 6px; background: #faf8f5;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 6.8pt; font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 2px; display: flex; justify-content: space-between;">
                <span>■ THE BOXER'S LEGS: A PRACTICAL FIELD GUIDE TO MENTAL ATHLETICS</span>
                <span>CDC PHILOSOPHICAL ARCHIVE</span>
            </div>
            <div style="font-size: 8.0pt; line-height: 1.24; text-align: justify;">
                <em>"How do you make a boxer's legs strong? You run. How do you strengthen the mind? You anchor it to a single object—the breath, the word Buddho, or the tip of your finger—and haul it back every single time the algorithm tries to blow it away."</em> Catching the mental wind before it becomes a hurricane is the foundational training of the sovereign human being.
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 05</div>
            <div>BLOCK HEIGHT: 974,386 • 1 SAT/vB</div>
            <div>PAGE 5 OF 8 (CENTERFOLD SPREAD • RIGHT)</div>
        </div>
    </div>
"""

PAGE_6_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • TUESDAY, 3 NOVEMBER 2026</div>
            <div>THE SEGREGATED WITNESS • BY DON SAMBANDARAKSA</div>
            <div>PAGE 6 OF 8</div>
        </div>

        <!-- HEADER BANNER -->
        <div style="border-bottom: 1.5px solid #000; padding-bottom: 2px; margin-bottom: 2.5px;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.08em;">
                ■ THE SEGREGATED WITNESS • MERCENARY CYBER-ARMS, INVOICE SCRAMBLES &amp; BANGKOK SPOOKS
            </div>
            <h2 class="font-headline" style="font-size: 1.34rem; font-weight: 900; line-height: 1.08; margin: 1.5px 0;">
                THE TROJAN HORSE OF SATHORN: FROM HACKINGTEAM TO PEGASUS, THAILAND’S SPYWARE APPETITE NEVER SLEEPS
            </h2>
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.8pt; line-height: 1.2; color: var(--ink-secondary);">
                When former Prime Minister Abhisit Vejjajiva found an Apple threat notification on his iPhone warning of state malware, the timeline erupted in partisan finger-pointing. But as our archives from the 2015 HackingTeam leaks reveal, Bangkok’s spooks have spent decades shopping for zero-days—complete with a mandatory ten-per-cent local discount.
            </div>
        </div>

        <!-- HERO PLATE: PEGASUS TROJAN STEED (FULL WOODCUT UNCROPPED, NATURAL ASPECT RATIO) -->
        <div style="border: 1.5px solid #000; padding: 3px; background: #faf8f5; margin-bottom: 2.5px;">
            <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.6pt; font-weight: bold; padding: 1.5px; text-transform: uppercase;">
                PLATE 3: THE TROJAN HORSE OF SATHORN: WHO PEERS INTO THE HANDSET?
            </div>
            <img src="issue-05/ads/pegasus_trojan_steed_trimmed.jpg" style="max-height: 118mm; width: auto; max-width: 100%; object-fit: contain; display: block; margin: 2px auto; border: 0.5px solid #ccc;">
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.3pt; line-height: 1.18; text-align: center; color: var(--ink-secondary); padding: 1px 3px 0 3px;">
                <strong>Plate 3: The Trojan Steed of Sathorn.</strong> Pegasus bursting out of a shattered iPhone while medaled generals, bowler-hatted spooks, and procurement middlemen peer through brass trumpets and magnifying glasses.
            </div>
        </div>

        <!-- 3-COLUMN STORY TEXT (RESTORED TO 9.6pt TO FILL NATURALLY WITH ZERO UNWANTED WHITESPACE) -->
        <div style="column-count: 3; column-gap: 10.5px; column-rule: 1px solid #ccc; text-align: justify; flex-grow: 1; margin-bottom: 2.5px;">
            <p class="p-copy drop-cap" style="font-size: 9.6pt; line-height: 1.32;">
                When former Prime Minister and erstwhile Democrat Party leader Abhisit Vejjajiva recently picked up his iPhone, he was greeted not by a polite constituent message, but by Cupertino’s chilling threat notification: his handset was likely under targeted surveillance by state-sponsored cyber-mercenaries wielding NSO Group’s Pegasus spyware.
            </p>
            <p class="p-copy" style="font-size: 9.6pt; line-height: 1.32;">
                Instantly, Bangkok’s digital commentariat retreated into their customary partisan trenches. Half the keyboard warriors swore the civilian administration was eavesdropping ahead of an imminent no-confidence motion. The other half, with practiced cynicism, pointed fingers at military intelligence apparatchiks and the shadowy recesses of ISOC.
            </p>
            <p class="p-copy" style="font-size: 9.6pt; line-height: 1.32;">
                Watching the spectacle unfold, this Editor could only offer a weary smile. Acronyms evolve and ministers rotate through Government House, but the Thai deep state’s voracious appetite to snoop on encrypted chats is one of the few immutable institutions in the Kingdom. We know this because in September 2015, while writing for <em>Disruptive Asia</em>, I spent weeks trawling through the colossal 400-gigabyte Wikileaks archive dumped from Milan-based mercenary vendor <strong>HackingTeam</strong>.
            </p>
            <p class="p-copy" style="font-size: 9.6pt; line-height: 1.32;">
                While the press fixated on a single military contract that then-Junta leader General Prayuth Chan-o-cha unblinkingly insisted <em>"never happened,"</em> the real comedy was buried in commercial threads. Among the most astonishing was a <strong>$375,000 procurement</strong> contracted for the <strong>Department of Corrections</strong> under the Ministry of Justice. Why prison wardens required enterprise zero-days to remotely command room microphones was left to the reader's imagination.
            </p>
            <p class="p-copy" style="font-size: 9.6pt; line-height: 1.32;">
                The deal was brokered through Singapore-based NICE and local conglomerate <strong>Samart</strong>—the very same firm that operated as a state-enterprise MVNO and coincidentally owned the commercial building the Ministry of Justice was leasing! Then came the quintessentially Siamese climax: with negotiations concluding, local intermediaries abruptly demanded a last-minute <strong>ten per cent discount</strong>, explaining with straight-faced earnestness that <em>"this is simply how business works in Thailand."</em>
            </p>
            <p class="p-copy" style="font-size: 9.6pt; line-height: 1.32;">
                Exasperated Italian executives acidly remarked that the agency ought to be renamed the <strong>Department of Corruption</strong>. To add the final comic flourish, Samart frantically implored HackingTeam to scrub their name and re-issue the invoice under an innocuous shell: <em>"IT Absolute Company Limited."</em> Live demos were also pitched to the Armed Forces Security Centre (AFSC), Narcotics Suppression Bureau, and Army Signals (procurement cover for Military Intelligence). A decade later, the faces shift, but the playbook never deviates: someone reads your chat logs, and someone pockets ten per cent.
            </p>
        </div>

        <!-- LOWER LEDGER STRIP -->
        <div style="border: 1.5px solid #000; padding: 2.5px 6px; background: #faf8f5; font-family: 'Courier Prime', monospace; font-size: 6.4pt; line-height: 1.22;">
            <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 0.5px solid #ccc; padding-bottom: 1px; margin-bottom: 1px; display: flex; justify-content: space-between;">
                <span>■ THE BANGKOK SPYWARE LEDGER (2015–2026)</span>
                <span>DOSSIER: DISRUPTIVE ASIA ARCHIVES</span>
            </div>
            <div>• <strong>HACKINGTEAM RCS (2015):</strong> $375,000 via Samart / IT Absolute for Dept of Corrections (10% local discount demanded).</div>
            <div>• <strong>NSO PEGASUS (2022–2026):</strong> Zero-click exploits against opposition politicians, civil society lawyers &amp; activist devices.</div>
            <div>• <strong>SOVEREIGN DEFENCE:</strong> Air-gapped cold storage, hardware security keys, and zero state backdoors.</div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 05</div>
            <div>BLOCK HEIGHT: 974,386 • 1 SAT/vB</div>
            <div>PAGE 6 OF 8 (THE SEGREGATED WITNESS)</div>
        </div>
    </div>
"""

PAGE_7_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • TUESDAY, 3 NOVEMBER 2026</div>
            <div>NEWSROOM FAMILIARS, CLASSIFIEDS &amp; 0-CONF WIRE</div>
            <div>PAGE 7 OF 8</div>
        </div>

        <!-- MAIN SPREAD: 2 COLS (LEFT: PUPPIES & CONSENSUS // RIGHT: 0-CONF WIRE & ENLARGED CAKE AD) -->
        <div style="display: grid; grid-template-columns: 1.25fr 1.25fr; gap: 11px; align-items: stretch; flex-grow: 1;">
            <!-- Left Column: Adopt a Familiar + Radial Photo + Proof-of-Kibble Copy -->
            <div style="display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="border-bottom: 1.5px solid #000; padding-bottom: 2px; margin-bottom: 3.5px;">
                        <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.08em;">
                            ■ ADOPT A FAMILIAR • PROOF-OF-KIBBLE CONSENSUS • CITADEL NURSERY
                        </div>
                        <h2 class="font-headline" style="font-size: 1.22rem; font-weight: 900; line-height: 1.1; margin: 1.5px 0;">
                            DAENG’S SANCTUARY: NINE PUPPIES, ONE SOVEREIGN VET, AND THE CITADEL REFUGE
                        </h2>
                        <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.3pt; line-height: 1.2; color: var(--ink-secondary);">
                            How a pregnant mother dog named Daeng sought refuge at the roastery porch, following the sanctuary legacy of a scrap merchant’s familiar, leaving the newsroom with a nine-puppy consensus.
                        </div>
                    </div>

                    <!-- Hero Puppy Photo (Radial Wheel - PROMINENT!) -->
                    <div style="border: 1.5px solid #000; padding: 3.5px; background: #faf8f5; margin-bottom: 3.5px;">
                        <img src="issue-05/ads/free_dogesats_radial_puppies_crop.jpg" style="width: 100%; height: 70mm; object-fit: cover; display: block; border: 1px solid #000;">
                        <div style="font-family: 'Courier Prime', monospace; font-size: 6.4pt; text-align: center; color: var(--ink-accent); font-weight: bold; margin-top: 2px;">
                            PLATE 5: THE RADIAL KIBBLE WHEEL • 100% PROOF-OF-SLEEP (PoS) CONSENSUS
                        </div>
                    </div>

                    <p class="p-copy drop-cap" style="font-size: 9.25pt; line-height: 1.29;">
                        The covered porch at Citadel Coffee has officially surrendered to a nine-puppy consensus. Years ago, the Sambandaraksa household reluctantly called time on keeping outdoor dogs after the quiet rural track outside was widened into a dangerous four-lane bypass.
                    </p>
                    <p class="p-copy" style="font-size: 9.25pt; line-height: 1.29;">
                        Yet animal providence has its own routing protocol. The Citadel’s reputation as an informal animal sanctuary began when an elderly scrap-metal merchant tragically died in a road collision on the sweeping bend nearby; his faithful dog bolted into the compound seeking refuge and was quietly taken in.
                    </p>
                    <p class="p-copy" style="font-size: 9.25pt; line-height: 1.29;">
                        Now, history rhymes: just weeks ago, another stray—a gentle ruddy bitch we named <strong>Daeng</strong>—trotted in from the highway heavily pregnant, almost explicitly asking for refuge on our porch. Soon after settling beneath the coffee tables, she safely delivered a spirited litter of <strong>nine puppies</strong>.
                    </p>
                    <p class="p-copy" style="font-size: 9.25pt; line-height: 1.29;">
                        In Buddhist cosmology, the final five hundred animal lives lighten: they dwell near humans, are fed daily, and are spared the savagery of the jungle. <em>"Let them rest,"</em> Chairman Emeritus Uncle Chaloke remarked. <em>"Their karmic debt is nearly exhausted."</em>
                    </p>
                    <p class="p-copy" style="font-size: 9.25pt; line-height: 1.29;">
                        As the litter reached eight weeks, local veterinarian Dr. Balm (known on Facebook as <em>"balm bitcoin"</em>) from Khlong 6–7 arrived on his own initiative with insulated vaccine coolers to administer their second round of shots. Piriya hailed the house call as <em>"mettā meditation without knowing it."</em>
                    </p>
                    <p class="p-copy" style="font-size: 9.25pt; line-height: 1.29;">
                        Observing the puppies eating around a single stainless bowl in an immaculate radial pinwheel, visiting cypherpunks noted the stark contrast to Silicon Valley memecoins: unlike Dogecoin or Solana, there are no VC token unlocks, no validator collusion, and zero network outages—pure immutable Proof-of-Kibble.
                    </p>
                </div>

                <!-- Familiar Specs & Adoption Box -->
                <div style="border: 1.5px solid #000; padding: 4px 6px; background: #fff; font-family: 'Courier Prime', monospace; font-size: 6.6pt; line-height: 1.25;">
                    <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 2px; display: flex; justify-content: space-between;">
                        <span>■ FAMILIAR ADOPTION SPECIFICATIONS</span>
                        <span>0 SATS ADOPTION FEE</span>
                    </div>
                    <div>• <strong>CONSENSUS:</strong> 100% Proof-of-Sleep (PoS) • <strong>LITTER:</strong> 9 Puppies (Mother: Daeng)</div>
                    <div>• <strong>VACCINES:</strong> Round 2 Complete (Dr. Balm) • <strong>ADOPTION FEE:</strong> 0 Sats (Loving home required)</div>
                    <div>• <strong>ENQUIRIES:</strong> Newsroom Porch, Citadel Coffee, Pathum Thani.</div>
                </div>
            </div>

            <!-- Right Column: 0-Conf Wire (Top) + ENLARGED CITADEL ORANGE CAKE DISPLAY AD (Bottom) -->
            <div style="display: flex; flex-direction: column; justify-content: space-between;">
                <!-- 0-Conf Wire Dispatches -->
                <div style="border: 1.5px solid #000; padding: 5px 6.5px; background: #faf8f5; font-size: 7.6pt; line-height: 1.23; text-align: justify; margin-bottom: 4px;">
                    <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; font-weight: bold; border-bottom: 1.5px solid #000; padding-bottom: 1.5px; margin-bottom: 2.5px; color: var(--ink-accent); display: flex; justify-content: space-between;">
                        <span>■ 0-CONF DISPATCHES • UNCONFIRMED WIRE</span>
                        <span>MEMPOOL DISPATCH</span>
                    </div>

                    <div style="margin-bottom: 2.5px; border-bottom: 0.5px dashed #ccc; padding-bottom: 1.5px;">
                        <strong>THREE MILE ISLAND FOR CHATBOTS:</strong> Microsoft shareholders forced a vote on holding Bitcoin in corporate treasury. The board urged a stern "NO," calling digital bearer assets "too volatile"—while committing $100 billion to restart Three Mile Island to feed power to AI chatbot hallucinations. Nuclear risk is manageable; sound money is terrifying.
                    </div>

                    <div style="margin-bottom: 2.5px; border-bottom: 0.5px dashed #ccc; padding-bottom: 1.5px;">
                        <strong>PEAK CORPORATE PAPER-HANDS:</strong> Reddit dumped the entirety of its corporate BTC and ETH holdings for $6.7 million just weeks before the Q4 liquidity explosion. Executive committees will happily endure millions in server cloud depreciation, but the moment a reserve asset breathes upward, compliance forces a sale.
                    </div>

                    <div style="margin-bottom: 2.5px; border-bottom: 0.5px dashed #ccc; padding-bottom: 1.5px;">
                        <strong>THE GLACIAL GIGA-CHAD:</strong> The Kingdom of Bhutan was revealed to hold over $1.1 billion in sovereign Bitcoin—mined entirely from mountain hydroelectric run-off. At one-third of national GDP, the dragon kingdom has built the purest sovereign balance sheet on Earth.
                    </div>

                    <div style="margin-bottom: 2.5px; border-bottom: 0.5px dashed #ccc; padding-bottom: 1.5px;">
                        <strong>DANISH TAX HALLUCINATIONS:</strong> Copenhagen tax authorities announced plans to levy taxes on <em>unrealised</em> crypto gains by 2026. Citizens must pay liquid cash on theoretical paper valuations they never sold. Nordic taxpayers are advised to keep their daydreams strictly in cold storage.
                    </div>

                    <div style="margin-bottom: 2.5px; border-bottom: 0.5px dashed #ccc; padding-bottom: 1.5px;">
                        <strong>RAYONG SOLAR HASH WARS:</strong> Industrial rooftop solar operators in the Eastern Economic Corridor have begun plugging S21 Pro miners directly into DC bus bars rather than selling surplus power back to the PEA at depressed wholesale feed-in tariffs.
                    </div>

                    <div>
                        <strong>TOKYO NAKAMOTO SANCTUARY:</strong> Japanese cypherpunks in Akihabara have erected a bronze bust dedicated to Satoshi Nakamoto with a mirrored face, reflecting every onlooker: <em>"We are all Satoshi."</em>
                    </div>
                </div>

                <!-- ENLARGED CITADEL ORANGE CAKE DISPLAY AD -->
                <div style="border: 1.5px solid #000; padding: 5px 7px; background: #faf8f5;">
                    <div style="background: var(--ink-accent); color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.8pt; font-weight: bold; padding: 2px; text-transform: uppercase; letter-spacing: 0.05em;">
                        🍊 CITADEL PASTRY KITCHEN • FRESH MANDARIN CAKE (100.-)
                    </div>
                    <img src="issue-05/ads/orange_cake.png" style="height: 84mm; width: auto; max-width: 100%; object-fit: contain; display: block; margin: 3px auto; border: 1px solid #000;">
                    <div style="font-family: 'Playfair Display', serif; font-size: 9.6pt; font-weight: bold; text-align: center; margin-top: 2px; color: var(--ink-accent);">
                        CITADEL FRESH ORANGE CAKE 100.-
                    </div>
                    <div style="font-size: 7.7pt; line-height: 1.22; text-align: justify; margin-top: 2px;">
                        Classic Thai sponge infused with fresh orange zest, coated in bittersweet mandarin reduction glaze, and crowned with candied citrus slices. Baked daily in the Citadel kitchen. Enjoy on the porch while cuddling the puppies!
                    </div>
                    <div style="border-top: 0.5px solid #ccc; padding-top: 2px; margin-top: 2px; font-family: 'Courier Prime', monospace; font-size: 6.2pt; text-align: center; color: #555;">
                        PAY IN SATS OVER LIGHTNING • 100% BEARER PASTRY • SERVED DAILY
                    </div>
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 05</div>
            <div>BLOCK HEIGHT: 974,386 • 1 SAT/vB</div>
            <div>PAGE 7 OF 8 (FAMILIARS &amp; 0-CONF WIRE)</div>
        </div>
    </div>
"""

PAGE_8_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • TUESDAY, 3 NOVEMBER 2026</div>
            <div>THE SOVEREIGN MARKET &amp; NEWSROOM COLOPHON</div>
            <div>PAGE 8 OF 8 (BACK COVER)</div>
        </div>

        <!-- HERO DISPLAY AD: CITADEL COFFEE, CAKES & CROISSANTS (WITH DUAL COLOUR PHOTOS) -->
        <div style="border: 2px solid #000; padding: 6px 8px; background: #faf8f5; margin-bottom: 5px;">
            <div style="text-align: center; border-bottom: 1.5px solid #000; padding-bottom: 3px; margin-bottom: 4px;">
                <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; font-weight: bold; text-transform: uppercase; letter-spacing: 0.12em; color: var(--ink-accent);">
                    ★ THE SOVEREIGN COMPOUND DISPATCH • CITADEL COFFEE &amp; BAKERY ★
                </div>
                <h2 class="font-headline" style="font-size: 1.34rem; font-weight: 900; letter-spacing: 0.02em; margin: 1.5px 0;">
                    AT THE BITCOIN CITADEL, WE DON’T JUST SELL THE BEST COFFEE...
                </h2>
                <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 9.8pt; font-weight: bold; color: var(--ink-accent);">
                    We Also Bake the Best Cakes &amp; Croissants in the Kingdom!
                </div>
            </div>

            <!-- DUAL PHOTO SHOWCASE: BITCOIN CAPPUCCINO (LEFT) + YOUNG COCONUT CAKE (RIGHT) -->
            <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px; align-items: stretch; margin-bottom: 5px;">
                <!-- Photo 1: Bitcoin Cappuccino Poster -->
                <div style="border: 1.5px solid #000; padding: 3.5px; background: #fff;">
                    <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.4pt; font-weight: bold; padding: 1.5px; text-transform: uppercase;">
                        PROOF-OF-ROAST: CHIANG RAI ARABICA CAPPUCCINO (90.-)
                    </div>
                    <img src="issue-05/ads/cappuccino.png" style="width: 100%; height: 65mm; object-fit: cover; display: block; margin: 2.5px auto; border: 0.5px solid #ccc;">
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.2pt; line-height: 1.18; text-align: center; color: var(--ink-secondary);">
                        Single-origin highland beans roasted over seasoned tamarind wood, crowned with silky microfoam and our signature ₿ cinnamon stencil.
                    </div>
                </div>

                <!-- Photo 2: Young Coconut Cake -->
                <div style="border: 1.5px solid #000; padding: 3.5px; background: #fff;">
                    <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.4pt; font-weight: bold; padding: 1.5px; text-transform: uppercase;">
                        FRESH DAILY: CITADEL YOUNG COCONUT CAKE
                    </div>
                    <img src="issue-05/ads/citadel_coconut_cake.jpg" style="width: 100%; height: 65mm; object-fit: cover; display: block; margin: 2.5px auto; border: 0.5px solid #ccc;">
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.2pt; line-height: 1.18; text-align: center; color: var(--ink-secondary);">
                        Clouds of delicate sponge layered with sweet, freshly shredded young coconut cream, alongside flaky French butter croissants.
                    </div>
                </div>
            </div>

            <!-- AD COPY & MENU BOARD -->
            <div style="display: grid; grid-template-columns: 1.35fr 1fr; gap: 10px; align-items: stretch; margin-bottom: 4px;">
                <div style="text-align: justify; font-size: 9.2pt; line-height: 1.30; display: flex; flex-direction: column; justify-content: space-between;">
                    <p style="text-indent: 0; margin-bottom: 3px;">
                        Hand-selected, single-origin Arabica cultivated on the misty mountain slopes of Chiang Rai and roasted slowly at precise, low-latency temperatures. <strong>But coffee is only half the rebellion:</strong> step up to our pastry counter for legendary <strong>Young Coconut Cakes</strong>, flaky warm croissants, and artisanal bakes crafted fresh every morning.
                    </p>
                    <p style="text-indent: 0; font-family: 'Playfair Display', serif; font-style: italic; font-weight: bold; font-size: 9.1pt; color: var(--ink-accent);">
                        “Come and spend your sats, enjoy a cappuccino and a slice of cake, and pick up a freshly inked copy of The Citadel Chronicle while you are here!”
                    </p>
                </div>

                <div style="border: 1px solid #000; background: #fff; padding: 3.5px 6px; font-family: 'Courier Prime', monospace; font-size: 6.6pt; line-height: 1.25;">
                    <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 2px; display: flex; justify-content: space-between;">
                        <span>SOVEREIGN COUNTER BOARD</span>
                        <span>⚡ LIGHTNING ACCEPTED</span>
                    </div>
                    <div style="display: flex; justify-content: space-between;"><span>• Hot Cappuccino / Piccolo Latte:</span><strong>INSTANT SATS</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>• Signature Young Coconut Cake:</span><strong>FRESH SLICE</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>• Warm French Butter Croissant:</span><strong>DAILY BAKE</strong></div>
                    <div style="display: flex; justify-content: space-between;"><span>• The Citadel Chronicle (Print):</span><strong>COMPLIMENTARY</strong></div>
                </div>
            </div>

            <div style="border-top: 1px solid #000; padding-top: 2.5px; display: flex; justify-content: space-between; align-items: center; font-family: 'Courier Prime', monospace; font-size: 7.0pt;">
                <div>SERVED DAILY BY THE CUP, SLICE OR KILO</div>
                <div style="font-weight: bold; color: var(--ink-accent);">KEEP YOUR KEYS COLD. KEEP YOUR COFFEE HOT.</div>
                <div>PATHUM THANI // BANGKOK</div>
            </div>
        </div>

        <!-- LOWER HALF: COLOPHON (LEFT) & NOSTR / LIGHTNING DIRECTORY (RIGHT) -->
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; align-items: stretch; flex-grow: 1;">
            <!-- Left: Newsroom Colophon -->
            <div style="border: 1.5px solid #000; padding: 5px 7px; background: #faf8f5; display: flex; flex-direction: column; justify-content: space-between; font-size: 7.8pt; line-height: 1.28;">
                <div>
                    <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; font-weight: bold; text-transform: uppercase; border-bottom: 1.5px solid #000; padding-bottom: 2px; margin-bottom: 4px; color: var(--ink-accent);">
                        ■ THE NEWSROOM COLOPHON &amp; IMPRINT
                    </div>
                    
                    <div style="margin-bottom: 3.5px;">
                        <strong>EDITOR-IN-CHIEF:</strong> Don Sambandaraksa<br>
                        <span style="font-size: 7.0pt; color: #555;">(Veteran Technology Journalist; formerly Bangkok Post / Post Database &amp; TelecomAsia)</span>
                    </div>
                    <div style="margin-bottom: 3.5px;">
                        <strong>CHAIRMAN EMERITUS:</strong> Uncle Chaloke Sambandaraksa<br>
                        <span style="font-size: 7.0pt; color: #555;">(Founder, ChalokeDotCom — CDC Technical Analysis &amp; Sovereign Philosophy)</span>
                    </div>
                    <div style="margin-bottom: 3.5px;">
                        <strong>CONTRIBUTING MACRO EDITOR:</strong> Ajarn Tum (Piriya Sambandaraksa)<br>
                        <span style="font-size: 7.0pt; color: #555;">(Managing Director, Right Shift &amp; CDC Macro Economics)</span>
                    </div>
                    <div style="margin-bottom: 3.5px;">
                        <strong>NEWSROOM DAEMON:</strong> Antigravity AI<br>
                        <span style="font-size: 7.0pt; color: #555;">(Autonomous Sub-Editor, Hot-Lead Typesetting &amp; Broadsheet Engraving)</span>
                    </div>
                    <div style="margin-bottom: 3.5px;">
                        <strong>NEWSROOM FAMILIAR VET:</strong> Dr. Balm ("balm bitcoin" on FB)<br>
                        <span style="font-size: 7.0pt; color: #555;">(Honorary Chief Medical Officer, Khlong 6–7 Animal Practice)</span>
                    </div>
                    <div style="border: 1px solid #000; background: #fff; padding: 3px 5px; font-family: 'Courier Prime', monospace; font-size: 6.3pt; line-height: 1.20;">
                        <strong>EDITION SPECIFICATIONS:</strong><br>
                        • Imposition: Double-Sided A3 Saddle-Folded to 8-Page A4 Booklet<br>
                        • Master Plates: 600 DPI Archival Raster &amp; Vector PDF<br>
                        • Editorial Policy: Zero Corporate Sponsors • Zero Fiat Debasement
                    </div>
                </div>

                <div style="border-top: 1px solid #000; padding-top: 2px; font-family: 'Courier Prime', monospace; font-size: 6.2pt; color: #666; text-align: center;">
                    "PRINTED AT THE CITADEL • DISTRIBUTED HAND-TO-HAND • ZERO AD TRACKERS"
                </div>
            </div>

            <!-- Right: Nostr Directory & Lightning QR -->
            <div style="border: 1.5px solid #000; padding: 5px 7px; background: #faf8f5; display: flex; flex-direction: column; justify-content: space-between; font-family: 'Courier Prime', monospace; font-size: 7.0pt; line-height: 1.24;">
                <div>
                    <div style="font-weight: bold; text-transform: uppercase; border-bottom: 1.5px solid #000; padding-bottom: 2px; margin-bottom: 4px; color: var(--ink-accent); display: flex; justify-content: space-between;">
                        <span>THE NOSTR &amp; LIGHTNING DIRECTORY</span>
                        <span>⚡🟣</span>
                    </div>

                    <div style="display: flex; gap: 9px; align-items: center; margin-bottom: 4px;">
                        <img src="issue-05/ads/nostr_qr.png" style="width: 24mm; height: 24mm; border: 1px solid #000; display: block;">
                        <div style="font-size: 6.8pt; line-height: 1.24;">
                            <strong>SCAN TO FOLLOW ON NOSTR:</strong><br>
                            Uncensored, cryptographically signed dispatches published directly to independent relays. No algorithms, no shadowbans.
                        </div>
                    </div>

                    <div style="background: #fff; border: 0.5px solid #000; padding: 3px 4px; word-break: break-all; font-size: 6.2pt; margin-bottom: 4px;">
                        <strong>EDITOR'S NPUB:</strong><br>
                        npub1mwpsruysa2nv0ukv9mzssk8grfp7tdhftvcrs3azu9sfrhnasl7qu5uu3w
                    </div>

                    <div style="background: #fdf2e9; border: 1.5px solid var(--ink-accent); padding: 4px 5px; font-size: 6.6pt; margin-bottom: 4px;">
                        <strong>LIGHTNING NEWSROOM TIP JAR (LUD-16):</strong><br>
                        <code style="font-weight: bold; font-size: 7.8pt; color: var(--ink-accent);">don@citadelchronicle.com</code><br>
                        (Every satoshi funds newsprint ink, tamarind roasting wood, coconut cakes &amp; Newsroom Familiar kibble).
                    </div>

                    <div style="background: #fff; border: 1px solid #000; padding: 3px 5px; font-size: 6.1pt; line-height: 1.20;">
                        <strong>WEB ARCHIVE &amp; BACK ISSUES:</strong><br>
                        Read Issues No. 01–05 online at <strong>citadelchronicle.com</strong> or verify block headers against your local Bitcoin Knots / Core node.
                    </div>
                    <div style="background: #fff; border: 1px solid #000; padding: 3px 5px; font-size: 6.1pt; line-height: 1.20; margin-top: 4px;">
                        <strong>CRYPTOGRAPHIC PROOF OF PUBLICATION:</strong><br>
                        Timestamped at Bitcoin Block <strong>974,386</strong> (3 Nov 2026). No article in this publication may be retroactively edited or censored.
                    </div>
                </div>

                <div style="border-top: 1px solid #000; padding-top: 2px; font-size: 6.0pt; text-align: center; color: #555;">
                    ALL RIGHTS RESERVED TO SATOSHI NAKAMOTO • NIP-05 VERIFIED
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 05</div>
            <div>BLOCK HEIGHT: 974,386 • 1 SAT/vB</div>
            <div>PAGE 8 OF 8 (BACK COVER)</div>
        </div>
    </div>
"""

# Build Complete 8-Page Interactive Web Reader Document
WEB_HTML = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>THE CITADEL CHRONICLE — Issue No. 05 (3 November 2026)</title>
    <meta name="description" content="Issue No. 05 of The Citadel Chronicle: The Most Reckless Trade in Asia (Ajarn Tum at BetterTrade 2026), From the Isle of Wight to Somdet (Ajahn Jayasaro), The Accidental Fed (XRPL Overflow), The Kathin Consensus, The Trojan Horse of Sathorn (Pegasus & HackingTeam), and The Proof-of-Kibble Consensus (Citadel Puppies).">
    <!-- Tailwind CSS for structural utilities -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Google Fonts: Classic Broadsheet, Blackletter, Thai & Cypherpunk Monospace -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@700;900&family=Courier+Prime:ital,wght@0,400;0,700;1,400&family=EB+Garamond:ital,wght@0,400;0,600;0,700;0,800;1,400;1,600&family=Playfair+Display:ital,wght@0,700;0,900;1,400;1,700&family=Pridi:wght@400;600;700&family=Sarabun:wght@400;600;700&family=UnifrakturMaguntia&display=swap" rel="stylesheet">

    <style>
{BASE_CSS}

        /* Interactive Web Reader Tweaks */
        :root {{
            --paper-bg: #fcfbf8;
            --paper-bg-alt: #f4eee2;
            --ink-primary: #0d0c0a;
            --ink-secondary: #2c2824;
            --ink-accent: #8b1e1e;
            --rule-color: #1a1815;
        }}

        body.dark-ink {{
            --paper-bg: #141311;
            --paper-bg-alt: #1e1c19;
            --ink-primary: #ded8cb;
            --ink-secondary: #a8a090;
            --ink-accent: #e05d58;
            --rule-color: #4a453d;
        }}

        .a4-page {{
            width: 794px;
            max-width: 100%;
            min-height: 1123px;
            margin: 0 auto 32px auto;
            background-color: var(--paper-bg);
            box-shadow: 
                0 0 0 1px rgba(0,0,0,0.35),
                0 18px 45px rgba(0, 0, 0, 0.65),
                0 4px 12px rgba(0, 0, 0, 0.4);
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            position: relative;
            box-sizing: border-box;
        }}

        .spread-wrapper {{
            display: flex;
            flex-direction: row;
            justify-content: center;
            align-items: stretch;
            gap: 2px;
            max-width: 1600px;
            margin: 0 auto 32px auto;
            background-color: #1a1917;
            padding: 6px;
            border-radius: 4px;
            box-shadow: 0 25px 60px rgba(0,0,0,0.85);
        }}

        .spread-wrapper .a4-page {{
            margin: 0;
            box-shadow: none;
            border-radius: 0;
        }}

        .spread-wrapper .page-left {{
            border-right: 1px dashed rgba(0,0,0,0.3);
        }}
        .spread-wrapper .page-right {{
            border-left: 1px dashed rgba(0,0,0,0.3);
        }}

        .active-mode {{
            background-color: #8b1e1e !important;
            color: #ffffff !important;
            border-color: #8b1e1e !important;
        }}

        /* Mobile Single-Column Flow (SCREEN ONLY, NEVER PRINT) */
        @media screen and (max-width: 768px) {{
            body.mobile-mode {{ padding: 4px 2px; }}
            body.mobile-mode .a4-page {{
                padding: 14px 12px;
                min-height: auto;
                margin-bottom: 20px;
                width: 100%;
            }}
            body.mobile-mode .a4-sheet-inner {{
                width: 100% !important;
                height: auto !important;
                max-height: none !important;
                padding: 0 !important;
            }}
            body.mobile-mode [style*="column-count"] {{
                column-count: 1 !important;
                column-rule: none !important;
            }}
            body.mobile-mode [style*="grid-template-columns"] {{
                grid-template-columns: 1fr !important;
            }}
            body.mobile-mode p.p-copy {{
                font-size: 10.5pt !important;
                line-height: 1.5 !important;
                text-indent: 0 !important;
            }}
        }}
    </style>
</head>
<body class="desktop-force">

    <!-- TOP CONTROL TOOLBAR -->
    <header class="no-print max-w-6xl mx-auto mb-6 bg-stone-900 border border-stone-700 text-stone-200 p-3 rounded-lg shadow-2xl flex flex-wrap items-center justify-between gap-3 text-xs font-mono">
        <div class="flex flex-wrap items-center gap-2">
            <!-- ISSUE SELECTOR -->
            <div class="flex items-center gap-1 bg-black/60 p-1 rounded border border-amber-600/50">
                <span class="font-bold text-amber-500 uppercase tracking-wider text-[11px] px-1">EDITION:</span>
                <a href="index.html" id="navIssue05" class="px-2.5 py-1 rounded text-xs font-bold transition bg-amber-600 text-stone-950 font-extrabold shadow" title="Currently viewing Issue No. 05 (Nov 3, 2026)">🗞️ No. 05 (Nov 3)</a>
                <a href="issue-04.html" id="navIssue04" class="px-2.5 py-1 rounded text-xs font-bold transition bg-stone-800 text-stone-300 hover:bg-stone-700 hover:text-white border border-stone-600" title="Switch to Issue No. 04">🗞️ No. 04</a>
                <a href="issue-03.html" id="navIssue03" class="px-2.5 py-1 rounded text-xs font-bold transition bg-stone-800 text-stone-300 hover:bg-stone-700 hover:text-white border border-stone-600" title="Switch to Issue No. 03">🗞️ No. 03</a>
                <a href="issue-02.html" id="navIssue02" class="px-2.5 py-1 rounded text-xs font-bold transition bg-stone-800 text-stone-300 hover:bg-stone-700 hover:text-white border border-stone-600" title="Switch to Issue No. 02">🏛️ No. 02</a>
                <a href="issue-01.html" id="navIssue01" class="px-2.5 py-1 rounded text-xs font-bold transition bg-stone-800 text-stone-300 hover:bg-stone-700 hover:text-white border border-stone-600" title="Switch to Issue No. 01">🏛️ No. 01</a>
            </div>
            <span class="font-bold tracking-widest text-amber-500 uppercase hidden sm:inline">THE CITADEL CHRONICLE • ISSUE 05</span>
        </div>

        <!-- VIEW SELECTOR BUTTONS -->
        <div class="flex flex-wrap items-center gap-1.5" id="viewControls">
            <button onclick="setViewMode('mobile')" id="btnMobile" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">📱 Mobile</button>
            <button onclick="setViewMode('p1')" id="btnP1" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P1 (Cover)</button>
            <button onclick="setViewMode('p2')" id="btnP2" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P2 (Leader)</button>
            <button onclick="setViewMode('p3')" id="btnP3" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P3 (Forensics)</button>
            <button onclick="setViewMode('centerfold')" id="btnCenterfold" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P4+P5 (Centerfold)</button>
            <button onclick="setViewMode('p6')" id="btnP6" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P6 (Trojan)</button>
            <button onclick="setViewMode('p7')" id="btnP7" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P7 (Puppies)</button>
            <button onclick="setViewMode('p8')" id="btnP8" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P8 (Market)</button>
            <button onclick="setViewMode('all-pages')" id="btnAllPages" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition active-mode">All 8 Pages</button>
        </div>

        <!-- ACTIONS & DOWNLOADS -->
        <div class="flex items-center gap-2">
            <button onclick="toggleDarkInk()" id="btnInkMode" class="px-2.5 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 text-stone-300">🌙 Inky</button>
            <a href="citadel_chronicle_issue05.pdf" download class="px-2.5 py-1 bg-amber-700 hover:bg-amber-600 text-white rounded font-bold shadow">🖨️ Vector PDF</a>
        </div>
    </header>

    <!-- TOAST NOTIFICATION -->
    <div id="toast" class="fixed bottom-6 right-6 bg-stone-900 border border-amber-600 text-amber-200 px-4 py-2 rounded shadow-2xl font-mono text-xs opacity-0 transition-opacity duration-300 pointer-events-none z-50"></div>

    <!-- MAIN 8-PAGE CONTAINER -->
    <main id="chronicleRoot">
        <div class="a4-page" id="page1-wrap"><div class="a4-sheet-inner" style="padding: 7.5mm 13mm 6mm 13mm;">{PAGE_1_HTML}</div></div>
        <div class="a4-page" id="page2-wrap"><div class="a4-sheet-inner">{PAGE_2_HTML}</div></div>
        <div class="a4-page" id="page3-wrap"><div class="a4-sheet-inner">{PAGE_3_HTML}</div></div>
        <div class="a4-page" id="page4-wrap"><div class="a4-sheet-inner">{PAGE_4_HTML}</div></div>
        <div class="a4-page" id="page5-wrap"><div class="a4-sheet-inner">{PAGE_5_HTML}</div></div>
        <div class="a4-page" id="page6-wrap"><div class="a4-sheet-inner">{PAGE_6_HTML}</div></div>
        <div class="a4-page" id="page7-wrap"><div class="a4-sheet-inner">{PAGE_7_HTML}</div></div>
        <div class="a4-page" id="page8-wrap"><div class="a4-sheet-inner">{PAGE_8_HTML}</div></div>
    </main>

    <!-- FOOTER INFO -->
    <footer class="no-print max-w-4xl mx-auto my-8 text-center text-stone-500 font-mono text-xs">
        <div>THE CITADEL CHRONICLE • ISSUE NO. 05 • 3 NOVEMBER 2026</div>
        <div class="mt-1">Double A3 8-Page Booklet Architecture • Strict Legibility Standard (9.7pt - 10.0pt) • All Rights Reserved to Satoshi Nakamoto</div>
    </footer>

    <script>
        function showToast(msg) {{
            const t = document.getElementById('toast');
            t.innerText = msg;
            t.style.opacity = '1';
            setTimeout(() => {{ t.style.opacity = '0'; }}, 2400);
        }}

        function setViewMode(mode) {{
            const root = document.getElementById('chronicleRoot');
            const pages = [
                document.getElementById('page1-wrap'),
                document.getElementById('page2-wrap'),
                document.getElementById('page3-wrap'),
                document.getElementById('page4-wrap'),
                document.getElementById('page5-wrap'),
                document.getElementById('page6-wrap'),
                document.getElementById('page7-wrap'),
                document.getElementById('page8-wrap')
            ];

            document.querySelectorAll('#viewControls button').forEach(b => b.classList.remove('active-mode'));
            root.className = '';
            root.innerHTML = '';
            pages.forEach(p => p.classList.remove('hidden', 'page-left', 'page-right'));

            if (mode === 'mobile') {{
                document.body.classList.add('mobile-mode');
                document.getElementById('btnMobile').classList.add('active-mode');
                pages.forEach(p => root.appendChild(p));
                showToast("📱 MOBILE MODE: 1-COLUMN STREAM");
            }} else if (mode.startsWith('p') && mode.length === 2) {{
                const idx = parseInt(mode[1]) - 1;
                root.appendChild(pages[idx]);
                document.getElementById('btnP' + (idx + 1)).classList.add('active-mode');
                showToast("SHOWING PAGE " + (idx + 1));
            }} else if (mode === 'centerfold') {{
                const spread = document.createElement('div');
                spread.className = 'spread-wrapper';
                pages[3].classList.add('page-left');
                pages[4].classList.add('page-right');
                spread.appendChild(pages[3]);
                spread.appendChild(pages[4]);
                root.appendChild(spread);
                document.getElementById('btnCenterfold').classList.add('active-mode');
                showToast("CENTERFOLD SPREAD: PAGES 4 & 5 (THE KATHIN CONSENSUS)");
            }} else {{
                pages.forEach(p => root.appendChild(p));
                document.getElementById('btnAllPages').classList.add('active-mode');
                showToast("SHOWING ALL 8 PAGES");
            }}
            window.scrollTo({{ top: 0, behavior: 'smooth' }});
        }}

        function toggleDarkInk() {{
            document.body.classList.toggle('dark-ink');
            const isDark = document.body.classList.contains('dark-ink');
            document.getElementById('btnInkMode').innerText = isDark ? "☀️ Paper" : "🌙 Inky";
            showToast(isDark ? "DARK INK MODE ACTIVATED" : "NEWSPRINT PAPER MODE RESTORED");
        }}

        if (window.innerWidth <= 768) {{
            setViewMode('mobile');
        }}
    </script>
</body>
</html>
"""

def add_spine_fold_marks(im):
    """
    Draws the subtle dashed centerline and the top & bottom rounded pill-shaped grey folding notches
    onto the outside of the outside A3 sheet (Sheet 1 Outside: Page 8 + Page 1).
    """
    w, h = im.size
    cx = w // 2
    draw = ImageDraw.Draw(im)
    
    # 1. Subtle dashed vertical spine crease line
    dash_len = 36
    gap_len = 28
    y = 0
    while y < h:
        draw.line([(cx, y), (cx, min(y + dash_len, h))], fill=(195, 190, 182), width=2)
        y += dash_len + gap_len

    # 2. Pill-shaped grey folding notches at top and bottom
    pw = 40
    ph = 140
    pill_color = (175, 170, 162)
    border_color = (120, 115, 108)

    # Top pill (centered at cx, bleeding slightly off top)
    top_box = [cx - pw // 2, -ph // 2, cx + pw // 2, ph // 2]
    draw.rounded_rectangle(top_box, radius=pw // 2, fill=pill_color, outline=border_color, width=3)
    draw.line([(cx, 0), (cx, ph // 2)], fill=(90, 85, 80), width=3)

    # Bottom pill (centered at cx, bleeding slightly off bottom)
    bot_box = [cx - pw // 2, h - ph // 2, cx + pw // 2, h + ph // 2]
    draw.rounded_rectangle(bot_box, radius=pw // 2, fill=pill_color, outline=border_color, width=3)
    draw.line([(cx, h - ph // 2), (cx, h)], fill=(90, 85, 80), width=3)


def main():
    out_html = os.path.join(WORKING_DIR, "issue-05.html")
    with open(out_html, "w", encoding="utf-8") as f:
        f.write(WEB_HTML)
    print(f"Saved {out_html}")

    # Generate 8-Page Vector PDF via Google Chrome Headless
    pdf_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue05.pdf")
    cmd_pdf = [
        "google-chrome",
        "--headless",
        "--no-sandbox",
        "--disable-gpu",
        "--run-all-compositor-stages-before-draw",
        "--virtual-time-budget=9000",
        f"--print-to-pdf={pdf_path}",
        out_html
    ]

    print("Rendering 8-page vector PDF with Google Chrome...")
    res = subprocess.run(cmd_pdf, capture_output=True, text=True)
    if res.returncode == 0 and os.path.exists(pdf_path):
        size_mb = os.path.getsize(pdf_path) / (1024 * 1024)
        print(f"Generated {pdf_path} ({size_mb:.2f} MB)")
    else:
        print("Chrome error:", res.stderr)

    # Verify page count
    try:
        pdfinfo_res = subprocess.run(["pdfinfo", pdf_path], capture_output=True, text=True)
        print("PDF Info:")
        for line in pdfinfo_res.stdout.splitlines():
            if "Pages:" in line or "Page size:" in line:
                print(" ", line)
    except Exception as e:
        print("pdfinfo note:", e)

    # -------------------------------------------------------------
    # 600 DPI MASTER PRINT ASSETS & A3 BOOKLET IMPOSITION
    # -------------------------------------------------------------
    print("\n--- GENERATING 600 DPI PRINT-READY MASTER ASSETS ---")
    img_prefix_600 = os.path.join(WORKING_DIR, "citadel_chronicle_issue05_p")

    cmd_ppm = [
        "pdftoppm", "-r", "600", "-jpeg", "-jpegopt", "quality=96",
        pdf_path, img_prefix_600
    ]
    print("Rasterizing vector PDF to 600 DPI master plates with pdftoppm...")
    subprocess.run(cmd_ppm, check=True)

    # Rename 8 pages to standard naming and generate social cards
    target_w = 1600
    for i in range(1, 9):
        page_img_600 = f"{img_prefix_600}-{i}.jpg"
        page_dst_600 = os.path.join(WORKING_DIR, f"citadel_chronicle_issue05_page{i}_600dpi.jpg")
        page_dst_social = os.path.join(WORKING_DIR, f"citadel_chronicle_issue05_page{i}_social.jpg")
        
        if os.path.exists(page_img_600):
            os.rename(page_img_600, page_dst_600)
            print(f"  • Saved {os.path.basename(page_dst_600)}")
            
            im = Image.open(page_dst_600)
            target_h = int(target_w * im.size[1] / im.size[0])
            social_im = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
            social_im.save(page_dst_social, quality=92)
            print(f"  • Saved {os.path.basename(page_dst_social)} ({target_w}x{target_h})")

    # Load 8 pages for A3 Booklet Imposition
    p = {}
    for i in range(1, 9):
        p[i] = Image.open(os.path.join(WORKING_DIR, f"citadel_chronicle_issue05_page{i}_600dpi.jpg"))

    w, h = p[1].size

    # -------------------------------------------------------------
    # SHEET 1 (OUTSIDE SHEET):
    #   Outside: Page 8 (Left) + Page 1 (Right)  [Outer Cover]
    #   Inside:  Page 2 (Left) + Page 7 (Right)  [Inside Cover]
    # -------------------------------------------------------------
    print("\nAssembling A3 Sheet 1 (Outside Sheet with spine fold marks)...")
    s1_out = Image.new("RGB", (w * 2, h), (255, 255, 255))
    s1_out.paste(p[8], (0, 0))
    s1_out.paste(p[1], (w, 0))
    add_spine_fold_marks(s1_out)
    s1_out_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue05_a3_sheet1_outside_p8_p1_600dpi.jpg")
    s1_out.save(s1_out_path, quality=95)
    print(f"  • Saved A3 Sheet 1 Outside (P8+P1 with fold marks): {s1_out.size}")

    s1_in = Image.new("RGB", (w * 2, h), (255, 255, 255))
    s1_in.paste(p[2], (0, 0))
    s1_in.paste(p[7], (w, 0))
    s1_in_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue05_a3_sheet1_inside_p2_p7_600dpi.jpg")
    s1_in.save(s1_in_path, quality=95)
    print(f"  • Saved A3 Sheet 1 Inside (P2+P7): {s1_in.size}")

    # -------------------------------------------------------------
    # SHEET 2 (INSIDE SHEET):
    #   Outside: Page 6 (Left) + Page 3 (Right)
    #   Inside:  Page 4 (Left) + Page 5 (Right)  [The Centerfold Spread]
    # -------------------------------------------------------------
    print("\nAssembling A3 Sheet 2 (Inside Sheet & Centerfold)...")
    s2_out = Image.new("RGB", (w * 2, h), (255, 255, 255))
    s2_out.paste(p[6], (0, 0))
    s2_out.paste(p[3], (w, 0))
    s2_out_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue05_a3_sheet2_outside_p6_p3_600dpi.jpg")
    s2_out.save(s2_out_path, quality=95)
    print(f"  • Saved A3 Sheet 2 Outside (P6+P3): {s2_out.size}")

    s2_in = Image.new("RGB", (w * 2, h), (255, 255, 255))
    s2_in.paste(p[4], (0, 0))
    s2_in.paste(p[5], (w, 0))
    s2_in_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue05_a3_sheet2_inside_p4_p5_centerfold_600dpi.jpg")
    s2_in.save(s2_in_path, quality=95)
    print(f"  • Saved A3 Sheet 2 Inside Centerfold (P4+P5): {s2_in.size}")

    # Copy all outputs to Downloads
    all_output_names = [
        "citadel_chronicle_issue05.pdf",
        "issue-05.html",
        "citadel_chronicle_issue05_a3_sheet1_outside_p8_p1_600dpi.jpg",
        "citadel_chronicle_issue05_a3_sheet1_inside_p2_p7_600dpi.jpg",
        "citadel_chronicle_issue05_a3_sheet2_outside_p6_p3_600dpi.jpg",
        "citadel_chronicle_issue05_a3_sheet2_inside_p4_p5_centerfold_600dpi.jpg"
    ]
    for i in range(1, 9):
        all_output_names.append(f"citadel_chronicle_issue05_page{i}_600dpi.jpg")
        all_output_names.append(f"citadel_chronicle_issue05_page{i}_social.jpg")

    print("\nSynchronizing outputs to ~/Downloads/ ...")
    for fname in all_output_names:
        src_f = os.path.join(WORKING_DIR, fname)
        if os.path.exists(src_f):
            try:
                shutil.copy2(src_f, os.path.join(DOWNLOADS_DIR, fname))
            except Exception as e:
                print(f"Could not copy {fname} to Downloads: {e}")

    print("\nProduction of Issue 05 complete!")

if __name__ == "__main__":
    main()
