#!/usr/bin/env python3
"""
The Citadel Chronicle — Complete Issue 04 Production Engine
8-Page Double A3 Broadsheet Booklet Specification (Version 2.0)
Strict Legibility Mandate: 9.8pt - 10.2pt Body Font
"""

import os
import subprocess
import shutil
from PIL import Image

WORKING_DIR = "/home/don/citadelchronicle"
DOWNLOADS_DIR = "/home/don/Downloads"
BLOCKCANDCHAIN_DIR = "/home/don/blockcandchain"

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
        font-size: 9.8pt;
        line-height: 1.34;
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

    .running-header {\n        white-space: nowrap;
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

    .footer-line {\n        white-space: nowrap;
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
                    <div><strong>BLOCK:</strong> 974,068</div>
                    <div><strong>FEES:</strong> 1 SAT/vB</div>
                    <div><strong>HASH:</strong> 720 EH/s</div>
                    <div><strong>HALVING:</strong> +531 DAYS</div>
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
                    <div><strong>KIBBLE POOL:</strong> 42,000 SATS</div>
                    <div><strong>FIAT VALUE:</strong> ZERO</div>
                    <div><strong>SETTLEMENT:</strong> INSTANT</div>
                </div>
                <div style="font-size: 5.8pt; text-transform: uppercase; border-top: 0.5px solid #ccc; padding-top: 1px; text-align: right;">100% BEARER ASSET</div>
            </div>
        </header>

        <!-- DATELINE BAR -->
        <div style="display: flex; justify-content: space-between; align-items: center; font-family: 'Courier Prime', monospace; font-size: 6.8pt; padding: 2.5px 0; border-bottom: 2px solid #000; white-space: nowrap;">
            <div><strong>VOL. XXI • NO. 04</strong> • BLOCK: <strong>974,068</strong> • SUNDAY, 1 NOVEMBER 2026</div>
            <div>DOUBLE A3 8-PAGE BOOKLET • BANGKOK // PATHUM THANI</div>
        </div>

        <!-- FRONT PAGE LEAD BANNER -->
        <div style="text-align: center; margin-top: 2px; margin-bottom: 3px;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.4pt; text-transform: uppercase; letter-spacing: 0.12em; color: var(--ink-accent); font-weight: bold;">
                ■ PROTOCOL FORENSICS • THE $6.3bn HEIST IN PERSPECTIVE • SPECIAL INVESTIGATION
            </div>
            <h2 class="font-headline" style="font-size: 1.46rem; font-weight: 900; line-height: 1.06; margin: 1.5px 0; letter-spacing: -0.01em;">
                CALM DOWN: BINANCE CLAWS BACK 90% OF HISTORIC $6.3bn HEIST
            </h2>
            <div style="font-family: 'Courier Prime', monospace; font-size: 8.4pt; font-weight: bold; text-transform: uppercase; color: var(--ink-accent); margin-bottom: 2px;">
                $5.7bn RECOVERED &amp; FROZEN ON-CHAIN • NET LOSS SHRINKS TO 0.6% OF RESERVES
            </div>
            <p style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.8pt; line-height: 1.22; opacity: 0.95; max-width: 98%; margin: 0 auto; border-bottom: 1.5px solid #000; padding-bottom: 3px;">
                As centralized issuers and bridge operators freeze 90% of North Korea's loot within 48 hours, the commentariat breathes a sigh of relief—missing the real lesson: stablecoins are merely CBDCs in smart-contract drag, and an issuer's undo button is the death of bearer sovereignty.
            </p>
        </div>

        <!-- MAIN FRONT SPREAD: LEFT (PLATE 3 FULL WIDTH + 2-COL LEAD STORY) + RIGHT (INDEX + CITADEL COFFEE CUP) -->
        <div style="display: grid; grid-template-columns: 1.92fr 1.08fr; gap: 11px; align-items: stretch; flex-grow: 1;">
            <!-- Left Column: Plate 3 Woodcut (Edge-to-Edge, Zero White Bars) + 2 Columns Lead Copy -->
            <div style="display: flex; flex-direction: column; justify-content: space-between;">
                <!-- Hero Woodcut Plate 3 -->
                <div style="border: 1.5px solid #000; padding: 3.5px; background: #faf8f5; margin-bottom: 4px;">
                    <div style="width: 100%; text-align: center; background: #000; color: #fff; font-family: 'Courier Prime', monospace; font-size: 6.6pt; font-weight: bold; padding: 1.5px; text-transform: uppercase; letter-spacing: 0.06em;">
                        PLATE 3: THE SOVEREIGN ANARCHIST'S DIALECTIC • THE PARABLE OF FREEDOM-LITE
                    </div>
                    <img src="issue-04/ads/sovereign_anarchist_dilemma_woodcut_trimmed.jpg" style="width: 100%; height: auto; display: block; margin: 2px auto; border: 0.5px solid #ccc;">
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.4pt; line-height: 1.18; text-align: justify; color: var(--ink-secondary); padding: 1px 2px 0 2px;">
                        <strong>Plate 3: The Parable of Freedom-Lite.</strong> (Left) The defiant cypherpunk lectures the London cobblestones that his money is unseizable and beyond state control. (Right) The very same man, having suffered an exploit, weeps outside the Ministry of Constabulary, clutching the inspector’s greatcoat: <em>"Officer, please! Tether only froze half of it! Fetch Scotland Yard!"</em>
                    </div>
                </div>

                <!-- 2 Columns Lead Copy -->
                <div style="column-count: 2; column-gap: 10px; column-rule: 1px solid #ccc; text-align: justify;">
                    <p class="p-copy drop-cap" style="font-size: 9.75pt; line-height: 1.36;">
                        On Thursday morning, 29 October 2026, the financial press and the cryptocurrency commentariat erupted into coordinated hysteria. Across an agonising twenty-minute window, an elite unit of North Korean cyber-operatives—tracked by forensic auditors as the TraderTraitor apparatus—infiltrated an internal DevOps container at Binance, siphoning an eye-watering <strong>$6.3 billion</strong> out of hot wallets across multiple blockchains.
                    </p>
                    <p class="p-copy" style="font-size: 9.75pt; line-height: 1.36;">
                        Mainstream news desks rushed out pre-written obituaries. Pundits proclaimed the definitive death of digital assets, and the timeline surrendered to wholesale panic. To which the only sensible editorial response is: <em>calm down</em>.
                    </p>
                    <p class="p-copy" style="font-size: 9.75pt; line-height: 1.36;">
                        Examine the arithmetic that the hysterics conveniently overlooked. First, Binance holds well in excess of $100 billion in customer assets. Second, the hackers never made off with that bounty. Within hours, a round of phone calls to centralized issuers locked down the exits. Tether flipped its master-switch to freeze <strong>$1.5 billion</strong> in USDT; Circle blacklisted <strong>$800 million</strong> in USDC; and cross-chain bridge validators intercepted further outflows. Within forty-eight hours, centralized platforms clawed back and froze over <strong>90% of the stolen funds ($5.7 billion)</strong>.
                    </p>
                    <p class="p-copy" style="font-size: 9.75pt; line-height: 1.36;">
                        The actual net loss stands at roughly <strong>$600 million</strong>—barely 0.6% of client deposits, which Binance absorbs effortlessly out of retained earnings and its SAFU reserve. In November 2023, the US Department of Justice slapped Binance with a <strong>$4.3 billion corporate penalty</strong>, which it paid in cash without breaking a sweat. A $600m loss is not an existential crisis; it is operational spare change.
                    </p>
                </div>

                <div style="background: #faf8f5; border: 1.5px solid #000; padding: 3px 6px; font-family: 'Courier Prime', monospace; font-size: 7.0pt; display: flex; justify-content: space-between; align-items: center; margin-top: 2px;">
                    <span>■ SPECIAL INVESTIGATION CLIMAX &amp; LEDGER</span>
                    <span style="font-weight: bold; color: var(--ink-accent);">TURN TO PAGE 3 →</span>
                </div>
            </div>

            <!-- Right Column: Broadsheet Index + Citadel Coffee Bitcoin Cappuccino Feature -->
            <div style="border: 1.5px solid #000; padding: 4.5px 6px; background: #faf8f5; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="font-family: 'Courier Prime', monospace; font-size: 7.5pt; font-weight: bold; border-bottom: 1.5px solid #000; padding-bottom: 2px; text-transform: uppercase; color: var(--ink-accent); display: flex; justify-content: space-between;">
                        <span>IN THIS 8-PAGE BOOKLET</span>
                        <span>ISSUE 04</span>
                    </div>
                    
                    <div style="margin-top: 4px; font-size: 8.0pt; line-height: 1.32;">
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong style="color: var(--ink-accent);">PAGE 2 • EDITORIAL &amp; MORGUE</strong><br>
                            <em>Sir Patrick Stewart In Memoriam</em>, Picard vs. Offenhouse, &amp; Sysop Ward Christensen.
                        </div>
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong style="color: var(--ink-accent);">PAGE 3 • PROTOCOL FORENSICS</strong><br>
                            <em>The Freedom-Lite Paradox</em>, Yi He vs. Elon Musk, &amp; The $5.7bn Clawback Ledger.
                        </div>
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px; background: #fdf2e9; padding: 2.5px; border-left: 2px solid var(--ink-accent);">
                            <strong style="color: var(--ink-accent);">PAGES 4–5 • THE CENTERFOLD</strong><br>
                            <strong>NOTHING TO DECLARE:</strong> <em>From Wings to Sats.</em> Lady Liquidation at CDC 2026 (Plate 5).
                        </div>
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong style="color: var(--ink-accent);">PAGE 6 • THE SEGREGATED WITNESS</strong><br>
                            <em>The Buffalo Carousel of Saphan Khwai</em> &amp; Uncle Chaloke in the Flooded Paddy (Plate 6).
                        </div>
                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong style="color: var(--ink-accent);">PAGE 7 • REGIONAL &amp; CLASSIFIEDS</strong><br>
                            <em>Who Guards the Skyway?</em> (Plate 4), Free Dogesats Puppy &amp; 0-Conf Dispatches.
                        </div>
                        <div style="padding-bottom: 2px; border-bottom: 1px solid #000;">
                            <strong style="color: var(--ink-accent);">PAGE 8 • THE SOVEREIGN MARKET</strong><br>
                            Citadel Coffee, Coconut Cakes &amp; Croissants, Newsroom Colophon &amp; Nostr Directory.
                        </div>
                    </div>
                </div>

                <!-- Citadel Coffee Bitcoin Cappuccino Photo Box -->
                <div style="border: 1px solid #000; padding: 3.5px; background: #fff; margin: 3px 0;">
                    <div style="background: var(--ink-accent); color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.4pt; font-weight: bold; padding: 1.5px; text-transform: uppercase; letter-spacing: 0.05em;">
                        ☕ CITADEL COFFEE ROASTERS • MORNING BLOCK
                    </div>
                    <img src="issue-04/ads/citadel_bitcoin_cappuccino.jpg" style="width: 100%; height: 48mm; object-fit: cover; display: block; margin: 3px auto; border: 0.5px solid #ccc;">
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.3pt; line-height: 1.18; text-align: center; color: var(--ink-secondary); padding: 1px 2px;">
                        <strong>Proof-of-Roast:</strong> Single-origin Chiang Rai Arabica cappuccino dusted with the sovereign ₿ standard. Served daily alongside warm butter croissants and Young Coconut Cake at the Bitcoin Citadel (See Page 8).
                    </div>
                </div>

                <div style="border-top: 1px solid #000; padding-top: 2px; font-family: 'Courier Prime', monospace; font-size: 6.2pt; text-transform: uppercase; color: #555; text-align: center;">
                    PRINTED ON DOUBLE-SIDED A3 • FOLDED INTO A4 BOOKLET
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 04</div>
            <div>BLOCK HEIGHT: 974,068 • 1 SAT/vB</div>
            <div>PAGE 1 OF 8 (FRONT COVER)</div>
        </div>
    </div>
"""

PAGE_2_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • SUNDAY, 1 NOVEMBER 2026</div>
            <div>OPINION, IN MEMORIAM &amp; THE NEWSROOM MORGUE</div>
            <div>PAGE 2 OF 8</div>
        </div>

        <!-- TOP SECTION: THE LEAD EDITORIAL / SIR PATRICK STEWART TRIBUTE -->
        <div style="border-bottom: 2px solid #000; padding-bottom: 4px; margin-bottom: 4px;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.08em;">
                ■ IN MEMORIAM • THE CAPTAIN’S FINAL LOG • SIR PATRICK STEWART (1940–2026)
            </div>
            <h2 class="font-headline" style="font-size: 1.36rem; font-weight: 900; line-height: 1.08; margin: 1.5px 0;">
                "THAT KIND OF CONTROL IS AN ILLUSION"
            </h2>
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.9pt; line-height: 1.22; margin-bottom: 4px; color: var(--ink-secondary);">
                From the Yorkshire coal valleys to the bridge of the Enterprise, Patrick Stewart taught three generations that the frantic accumulation of things is merely childhood—and that true sovereignty begins when money ceases to be our master.
            </div>

            <div style="column-count: 3; column-gap: 11px; column-rule: 1px solid #ccc; text-align: justify;">
                <p class="p-copy drop-cap" style="font-size: 10.0pt; line-height: 1.36;">
                    On Wednesday, 28 October 2026, the captain’s chair fell silent. Sir Patrick Stewart passed away at the age of eighty-six, bringing down the curtain on an extraordinary life that bridged the classical stages of Stratford-upon-Avon, the Royal Shakespeare Company, and the command deck of the <em>USS Enterprise-D</em>. 
                </p>
                <p class="p-copy" style="font-size: 10.0pt; line-height: 1.36;">
                    Born the son of a textile weaver in the industrial Yorkshire valleys of Mirfield, Stewart brought an uncompromising working-class grit and classical Shakespearean gravitas to television science fiction. In an era dominated by Hollywood cynicism, his Jean-Luc Picard was an astonishing anomaly: an intellectual, a moral philosopher, a diplomat, and a man who believed with fierce conviction in the boundless potential of the human spirit.
                </p>
                <p class="p-copy" style="font-size: 10.0pt; line-height: 1.36;">
                    Yet for all his interstellar exploits, Stewart’s most enduring contribution to the philosophical canon arrived not in a clash with the Borg or the Romulans, but in a quiet conference room in the season finale of <em>The Next Generation</em> ("The Neutral Zone", 1988). 
                </p>
                <p class="p-copy" style="font-size: 10.0pt; line-height: 1.36;">
                    The crew revive three twentieth-century humans from cryogenic suspension. Among them is Ralph Offenhouse, an investment banker who, upon discovering he has survived three centuries, cares nothing for cosmic wonder. Instead, he panics: <em>"Where are my stocks? What’s happening to my investments? The corporation, the banks, the liquidity? Who's looking after my portfolio?"</em>
                </p>
                <p class="p-copy" style="font-size: 10.0pt; line-height: 1.36;">
                    Stewart, fixing him with that piercing, theatrical gaze, delivers a diagnosis that rings truer today than it did thirty-eight years ago: <em>"A lot has changed in the past three hundred years. People are no longer obsessed with the accumulation of things. We've eliminated hunger, want, the need for possessions. We've grown out of our infancy."</em>
                </p>
                <p class="p-copy" style="font-size: 10.0pt; line-height: 1.36;">
                    When Offenhouse retorts that money was never about possessions, but about <em>"the power to control your life, your destiny,"</em> Picard cuts through the delusion with five quiet words: <strong>"That kind of control is an illusion."</strong> Stewart reprised the thesis in <em>First Contact</em> (1996), observing that <em>"the acquisition of wealth is no longer the driving force in our lives; we work to better ourselves and the rest of humanity."</em>
                </p>
                <p class="p-copy" style="font-size: 10.0pt; line-height: 1.36;">
                    In our modern financial madhouse—where corporate exchanges absorb multi-billion-dollar heists as routine overhead, centralised issuers freeze digital balances with a keystroke, and fiat debasement forces billions of souls onto a relentless hamster wheel—Stewart’s words read like a sacred prophecy. 
                </p>
                <p class="p-copy" style="font-size: 10.0pt; line-height: 1.36;">
                    Custodial control of wealth has always been an illusion. True sound money was never an idolatrous scoreboard of greed; it was meant to be the unshakeable foundation that frees humanity from the debasement rat-race, so that we might finally direct our own destinies. Captain Stewart has dropped out of warp. May his voyage into the final frontier be peaceful, honourable, and forever unburdened by the illusions of the ledger. Engage.
                </p>
            </div>
        </div>

        <!-- LOWER SPREAD: SPLIT BETWEEN WARD CHRISTENSEN TRIBUTE (LEFT) & BITCOIN CONFERENCE AD (RIGHT) -->
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 12px; align-items: stretch; flex-grow: 1;">
            <!-- Left Column: The Newsroom Morgue (Ward Christensen) -->
            <div style="border: 1.5px solid #000; padding: 5px 7px; background: #faf8f5; display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; border-bottom: 1.5px solid #000; padding-bottom: 1.5px; margin-bottom: 3px; display: flex; justify-content: space-between;">
                        <span>■ THE NEWSROOM MORGUE • SYSOP'S LOGOFF</span>
                        <span>1945–2024</span>
                    </div>
                    <h3 class="font-headline" style="font-size: 1.08rem; font-weight: 900; line-height: 1.1; margin-bottom: 2px;">
                        WARD CHRISTENSEN: ARCHITECT OF THE SOVEREIGN NODE
                    </h3>
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.2pt; line-height: 1.2; margin-bottom: 4px; color: var(--ink-secondary);">
                        Thirty-one years before Satoshi Nakamoto and forty-two years before Nostr, the co-creator of CBBS and inventor of XMODEM proved that electronic community requires neither corporate clouds nor venture capital.
                    </div>
                    <p class="p-copy drop-cap" style="font-size: 9.3pt; line-height: 1.32;">
                        On 11 October 2024, the computing underground lost one of its truest sovereign architects. During the historic Great Blizzard of Chicago in January 1978, as snowdrifts buried automobiles and paralysed the city, Ward Christensen and fellow hobbyist Randy Suess set to work with an S-100 bus microcomputer, a Hayes 300-baud modem, and a single copper telephone line. Within four weeks, on 16 February 1978, they brought online <strong>CBBS</strong>—the world’s very first computerized Bulletin Board System.
                    </p>
                    <p class="p-copy" style="font-size: 9.3pt; line-height: 1.32;">
                        A year earlier, in 1977, Christensen wrote <strong>MODEM.ASM</strong> and gave birth to the <strong>XMODEM</strong> file-transfer protocol. By breaking binary files into 128-byte packets guarded by an 8-bit checksum and explicit <code>ACK/NAK</code> handshakes, he allowed software to cross noisy analogue phone circuits without corruption. He placed the specification directly into the public domain—unpatented, unmonetized, and given freely to humanity.
                    </p>
                    <p class="p-copy" style="font-size: 9.3pt; line-height: 1.32;">
                        Decades before Nostr returned us to the wisdom of independent relays, Ward Christensen proved that the purest networks are open, asynchronous, and built in snowstorms by sovereign hobbyists who refuse to wait for institutional permission.
                    </p>
                </div>

                <!-- Terminal Log Box -->
                <div style="border: 1px solid #000; background: #fff; padding: 3.5px 5px; font-family: 'Courier Prime', monospace; font-size: 6.4pt; line-height: 1.24; margin-top: 3px;">
                    <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 0.5px solid #ccc; padding-bottom: 1px; margin-bottom: 1.5px;">
                        &gt; ATDT 312-545-8086 • CONNECT 300 BAUD (8-N-1)
                    </div>
                    <div>WELCOME TO WARD &amp; RANDY'S CBBS/CHICAGO (EST. FEB 16, 1978)</div>
                    <div>PACKET STRUCTURE: [SOH 0x01][BLK#][~BLK#][128B PAYLOAD][CSUM]</div>
                    <div style="color: #555;">STATUS: ACK (0x06) • NO CARRIER • PARITY BITS IMMORTAL</div>
                </div>
            </div>

            <!-- Right Column: Fake Bitcoin Conference 2026 Display Ad -->
            <div style="border: 1.5px solid #000; padding: 5px 7px; background: #faf8f5; display: flex; flex-direction: column; justify-content: space-between; font-family: 'Courier Prime', monospace; font-size: 6.9pt; line-height: 1.25;">
                <div>
                    <div style="background: #000; color: #fff; text-align: center; font-weight: bold; padding: 2px; font-size: 7.2pt; letter-spacing: 0.05em;">
                        ★ THE OFFICIAL SOVEREIGN GATHERING ★
                    </div>
                    <div style="text-align: center; font-family: 'Playfair Display', serif; font-size: 10.2pt; font-weight: 900; margin: 2px 0;">
                        THE ANNUAL BITCOIN WHALE JUBILEE
                    </div>
                    <div style="text-align: center; font-size: 6.4pt; border-bottom: 1.5px solid #000; padding-bottom: 2px; margin-bottom: 3.5px;">
                        SAMYAN MITRTOWN HALL • 5TH FL, BANGKOK • NOV 28–29, 2026
                    </div>
                    
                    <div style="margin-bottom: 3.5px;">
                        <strong style="color: var(--ink-accent);">1. PLEB GENERAL PASS (฿2,190 / $68):</strong><br>
                        • Standing room behind bronze bust of Michael Saylor.<br>
                        • Free tap water from municipal toilet cooler &amp; 1 lanyard crafted from recycled 2017 ICO whitepapers.
                    </div>
                    <div style="margin-bottom: 3.5px;">
                        <strong style="color: var(--ink-accent);">2. SUPPORTER PASS (฿5,190 / $162):</strong><br>
                        • Plastic chair within 40m of main stage.<br>
                        • Front-row view of influencers shouting into Røde lapels while charging 6 hardware wallets on a Thai extension lead.
                    </div>
                    <div style="margin-bottom: 3.5px;">
                        <strong style="color: var(--ink-accent);">3. THE WHALE PASS™ / DEEP CABANA (฿160,000 / $4,999):</strong><br>
                        • Velvet rope access to "THE DEEP" VIP Bunker.<br>
                        • All-inclusive lukewarm Chang lager &amp; wagyu beef jerky cured in Antminer S21 hydro exhaust heat.<br>
                        • Private 3-min audience with a Singapore VC who bought at the 2021 top and desperately needs emotional validation.
                    </div>
                    <div style="margin-bottom: 3.5px;">
                        <strong style="color: var(--ink-accent);">4. CITADEL SOVEREIGN VVIP BUNGALOW (1.0 BTC FIRM):</strong><br>
                        • Guaranteed exemption from all "Web3 Gaming" panel discussions.<br>
                        • Faraday-shielded nap pod &amp; unlimited tamarind-roasted espresso delivered by an air-gapped courier.
                    </div>

                    <!-- Mini Conference Agenda -->
                    <div style="border: 1px solid #000; background: #fff; padding: 3px 5px; font-size: 6.3pt; line-height: 1.22;">
                        <div style="font-weight: bold; border-bottom: 0.5px solid #000; margin-bottom: 1.5px; text-transform: uppercase;">
                            HIGHLIGHTS FROM THE MAIN STAGE AGENDA:
                        </div>
                        <div>• <strong>09:30:</strong> Fireside Chat: <em>"Why Losing Your Keys in a Klong Builds Character"</em></div>
                        <div>• <strong>13:15:</strong> Panel: <em>"Layer-2 Scaling vs. Writing Seed Phrases on Bamboo"</em></div>
                        <div>• <strong>16:45:</strong> Closing Keynote: <em>"14 Days to Flatten the Mempool"</em></div>
                    </div>
                </div>

                <div style="border-top: 1.5px solid #000; padding-top: 2px; font-size: 6.0pt; text-align: center;">
                    FIAT ACCEPTED RELUCTANTLY (+25% SURCHARGE). ALL SALES IMMUTABLE.<br>
                    <strong>BOOK PASSES: BITCOINTHAILAND.CO • NOSTR DM</strong>
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 04</div>
            <div>BLOCK HEIGHT: 974,068 • 1 SAT/vB</div>
            <div>PAGE 2 OF 8 (EDITORIAL &amp; MORGUE)</div>
        </div>
    </div>
"""

PAGE_3_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • SUNDAY, 1 NOVEMBER 2026</div>
            <div>PROTOCOL FORENSICS &amp; SPECIAL INVESTIGATION</div>
            <div>PAGE 3 OF 8</div>
        </div>

        <!-- ARTICLE HEADER & CONTINUATION -->
        <div style="border-bottom: 1.5px solid #000; padding-bottom: 2.5px; margin-bottom: 4px;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.08em;">
                ■ PROTOCOL FORENSICS • CONTINUED FROM PAGE 1 • SPECIAL INVESTIGATION
            </div>
            <h2 class="font-headline" style="font-size: 1.36rem; font-weight: 900; line-height: 1.08; margin: 1.5px 0;">
                THE FREEDOM-LITE PARADOX: THE ILLUSION OF THE ISSUER'S UNDO BUTTON
            </h2>
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.9pt; line-height: 1.22; color: var(--ink-secondary);">
                Binance claws back 90% of its loot, Yi He schools Elon Musk on cash flow, and sovereigns confront an unsettling truth: if a centralized company can freeze your wallet to stop a thief, they can freeze it on the whim of a magistrate.
            </div>
        </div>

        <!-- UPPER TEXT: 3 COLUMNS -->
        <div style="column-count: 3; column-gap: 11px; column-rule: 1px solid #ccc; text-align: justify; margin-bottom: 4px; flex-grow: 1;">
            <p class="p-copy drop-cap" style="font-size: 10.2pt; line-height: 1.40;">
                Nothing illustrated Binance's corporate nonchalance more deliciously than the public spat on X between Elon Musk, Changpeng Zhao, and Binance co-founder Yi He. 
            </p>
            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                As sirens wailed across the cryptosphere, Mr. Musk could not resist trolling CZ with mocking quips: <em>"Everyday is Zeroday."</em> CZ replied with dignified restraint: <em>"Elon, have a lot of respect for you, but bad time to troll. Please stop."</em> He gently reminded Musk of the <strong>$500 million</strong> Binance had injected into Musk's 2022 Twitter buyout—equity now rolled into a SpaceX holding valued north of <strong>$1 billion</strong>. <em>"Would appreciate a little support. Thanks!"</em> CZ added.
            </p>
            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                Then came the coup de grâce. Yi He dropped a tweet that deserves framing in the National Portrait Gallery of corporate clapbacks:
            </p>
            <p class="p-copy" style="font-family: 'Courier Prime', monospace; font-size: 8.5pt; line-height: 1.28; background: #faf8f5; border-left: 2.5px solid var(--ink-accent); padding: 4px 6px; text-indent: 0; margin: 3px 0;">
                "Reporting to the major shareholder: Our company's revenue for the year is sufficient to cover the losses, so we do not yet need to sell the SpaceX shares you are bullish on."
            </p>
            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                In one sentence, Yi He reminded the richest man on Earth that Binance generates enough fee revenue in a single twelve-month cycle to absorb a historic exploit, cover its customers, and still retain a billionaire’s stake in his private rocket company. And now, with 90% of the <strong>$6.3bn</strong> recovered, the net damage barely amounts to loose change from the cafeteria till. Musk abruptly ceased his commentary.
            </p>
            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                Yet beneath this spectacle of corporate swagger lies a far deeper, more unsettling philosophical dilemma—a brainworm that ought to keep every thoughtful sovereign up at night.
            </p>
            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                The timeline cheered wildly as Tether, Circle, and bridge operators blacklisted addresses and clawed back <strong>$5.7 billion</strong>. In doing so, they revealed the grand delusion of modern "crypto."
            </p>

            <!-- Pull Quote Box inside Column 2 -->
            <div style="border-top: 1.5px solid #000; border-bottom: 1.5px solid #000; padding: 4px 3px; margin: 4px 0; background: #faf8f5; text-align: center;">
                <div style="font-family: 'Playfair Display', serif; font-style: italic; font-weight: bold; font-size: 8.8pt; line-height: 1.24; color: var(--ink-accent);">
                    “Is sovereign money bad because it cannot be frozen? Or is it good because it cannot be frozen?”
                </div>
            </div>

            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                If corporate officers in Tortola or Boston can execute a keystroke that flips a boolean variable—<code style="white-space: nowrap; font-size: 8.6pt;">isBlacklisted[addr] = true</code>—and instantly recovers 90% of a blockchain transaction, then those tokens are not sovereign bearer money. They are simply bank deposits wrapped in smart-contract drag. They are Central Bank Digital Currencies with private-sector branding.
            </p>
            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                Consider the history: in 2016, reversing the <strong>$60 million</strong> DAO exploit required the Ethereum community to coordinate a traumatic, network-splitting hard fork. In 2026, reversing a <strong>$5.7 billion</strong> heist takes zero consensus, zero debate, and zero hard forks—merely an administrative keystroke by corporate compliance officers.
            </p>
            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                This is what one might term <strong>Freedom-Lite</strong>: an allowed veneer of liberty that exists only so long as nobody misbehaves, nobody gets hacked, and nobody falls foul of a compliance algorithm. 
            </p>
            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                True sovereign money—Bitcoin, physical gold, bearer bank notes—cannot be frozen. If an adversary drains your keys, the settlement is final, ruthless, and irreversible. That immutability is terrifying. It demands relentless personal responsibility. 
            </p>
            <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                If you want a world where bad transactions can be undone by benevolent administrators, you do not want cryptocurrency; you want Visa, Barclays, and the Federal Reserve. Binance survived its haircut without batting an eye. But the <strong>$5.7 billion</strong> frozen on-chain ought to disabuse everyone of their comfortable illusions. If your money can be rescued by an issuer's blacklist, it was never truly yours to begin with.
            </p>
        </div>

        <!-- LOWER SECTION: PROTOCOL FORENSICS DOSSIER (THE CLAWBACK LEDGER & BLACKLIST CODE) -->
        <div style="border: 1.5px solid #000; padding: 5px 7px; background: #faf8f5; margin-top: 2px;">
            <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 7.0pt; font-weight: bold; padding: 2px; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 4px;">
                ■ PROTOCOL FORENSICS DOSSIER • THE $5.7bn CLAWBACK LEDGER &amp; ANATOMY OF THE BLACKLIST SWITCH
            </div>
            
            <div style="display: grid; grid-template-columns: 1.05fr 1.35fr; gap: 10px; align-items: stretch;">
                <!-- Left: The Clawback Ledger Table -->
                <div style="border: 1px solid #000; padding: 4px 6px; background: #fff; font-family: 'Courier Prime', monospace; font-size: 6.9pt; line-height: 1.30; display: flex; flex-direction: column; justify-content: space-between;">
                    <div>
                        <div style="font-weight: bold; border-bottom: 1.5px solid #000; padding-bottom: 1.5px; margin-bottom: 2.5px; color: var(--ink-accent); display: flex; justify-content: space-between;">
                            <span>THE RECOVERY ARITHMETIC</span>
                            <span>29–31 OCT 2026</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; border-bottom: 0.5px dashed #ccc; padding: 1.5px 0;">
                            <span>GROSS HOT-WALLET DRAIN:</span>
                            <strong>$6,300,000,000</strong>
                        </div>
                        <div style="display: flex; justify-content: space-between; padding: 1.5px 0;">
                            <span>• Tether USDT Frozen:</span>
                            <span>$1,500,000,000</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; padding: 1.5px 0;">
                            <span>• Circle USDC Blacklisted:</span>
                            <span>$800,000,000</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; padding: 1.5px 0;">
                            <span>• Bridge Validator Halts:</span>
                            <span>$3,400,000,000</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; border-top: 1px solid #000; border-bottom: 1px solid #000; padding: 2px 0; margin-top: 1.5px; font-weight: bold; color: var(--ink-accent);">
                            <span>TOTAL RECOVERED / FROZEN:</span>
                            <span>$5,700,000,000 (90.5%)</span>
                        </div>
                        <div style="display: flex; justify-content: space-between; padding: 2px 0; font-weight: bold;">
                            <span>NET RESIDUAL LOSS:</span>
                            <span>$600,000,000 (9.5%)</span>
                        </div>
                    </div>
                    <div style="font-size: 6.0pt; color: #555; border-top: 0.5px solid #ccc; padding-top: 2px; text-align: center;">
                        NET LOSS VS. BINANCE RESERVES ($100bn+): <strong>0.6%</strong> • DOJ 2023 FINE: <strong>$4.3bn</strong>
                    </div>
                </div>

                <!-- Right: The Smart Contract Blacklist Analysis -->
                <div style="border: 1px solid #000; padding: 4px 6px; background: #fff; font-family: 'Courier Prime', monospace; font-size: 6.8pt; line-height: 1.26; display: flex; flex-direction: column; justify-content: space-between;">
                    <div>
                        <div style="font-weight: bold; border-bottom: 1.5px solid #000; padding-bottom: 1.5px; margin-bottom: 2.5px; color: var(--ink-accent); display: flex; justify-content: space-between;">
                            <span>THE BOOLEAN UNDO BUTTON (USDT / USDC)</span>
                            <span>EVM ACCESS CONTROL</span>
                        </div>
                        <div style="background: #faf8f5; border: 0.5px solid #000; padding: 3px 5px; font-size: 6.2pt; line-height: 1.25; margin-bottom: 3px;">
                            <code>mapping(address =&gt; bool) public isBlacklisted;</code><br>
                            <code>function addBlackList(address _evilUser) public onlyOwner &#123;</code><br>
                            <code>&nbsp;&nbsp;&nbsp;&nbsp;isBlacklisted[_evilUser] = true; emit AddedBlackList(_evilUser);</code><br>
                            <code>&#125;</code><br>
                            <code>function destroyBlackFunds(address _blackListedUser) public onlyOwner &#123; ... &#125;</code>
                        </div>
                        <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.4pt; line-height: 1.20; color: var(--ink-secondary); text-align: justify;">
                            Every dollar of centralised stablecoin rests upon an unadorned <code>onlyOwner</code> modifier. When corporate compliance officers invoke <code>addBlackList()</code>, the blockchain functions not as an uncensorable bearer ledger, but as a remote-controlled court bailiff. In Bitcoin’s UTXO set, no such function exists—and that is the entire point.
                        </div>
                    </div>
                    <div style="font-size: 6.0pt; color: #555; border-top: 0.5px solid #ccc; padding-top: 2px; text-align: right;">
                        VERIFICATION: BITCOIN CORE SCRIPT HAS ZERO ADMIN KEYS
                    </div>
                </div>
            </div>

            <!-- Bottom Historical Comparison Strip inside Dossier -->
            <div style="border: 1px solid #000; background: #fff; padding: 3.5px 6px; margin-top: 5px; font-family: 'Courier Prime', monospace; font-size: 6.5pt; line-height: 1.24;">
                <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 2px; display: flex; justify-content: space-between;">
                    <span>TEN YEARS OF CUSTODIAL &amp; SMART-CONTRACT REVERSALS (2016–2026)</span>
                    <span>IMMUTABILITY AUDIT</span>
                </div>
                <div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 8px;">
                    <div>• <strong>2016 THE DAO ($60M):</strong> Reversed via contentious Ethereum L1 hard fork; birthed ETC.</div>
                    <div>• <strong>2022 RONIN BRIDGE ($620M):</strong> Lazarus drained validator keys; bailout via VC balance sheets.</div>
                    <div>• <strong>2026 BINANCE ($6.3B):</strong> 90.5% ($5.7B) frozen in 48h via centralised stablecoin admin keys.</div>
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 04</div>
            <div>BLOCK HEIGHT: 974,068 • 1 SAT/vB</div>
            <div>PAGE 3 OF 8 (PROTOCOL FORENSICS)</div>
        </div>
    </div>
"""

PAGE_4_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • SUNDAY, 1 NOVEMBER 2026</div>
            <div>THE SOVEREIGN CENTERFOLD • NOTHING TO DECLARE • PART I</div>
            <div>PAGE 4 OF 8</div>
        </div>

        <!-- CONTINUOUS CENTERFOLD SPREAD BANNER -->
        <div style="border-bottom: 2px solid #000; padding-bottom: 3px; margin-bottom: 4px; text-align: center;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.4pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.12em;">
                ■ THE SOVEREIGN CENTERFOLD • INAUGURAL PROFILE • NOTHING TO DECLARE
            </div>
            <h2 class="font-headline" style="font-size: 1.42rem; font-weight: 900; line-height: 1.08; margin: 2px 0;">
                FROM WINGS TO SATS: HOW LADY LIQUIDATION FOUND SOVEREIGNTY IN THE RUINS OF FIAT
            </h2>
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.8pt; line-height: 1.22; color: var(--ink-secondary);">
                From the high-altitude corporate prestige of a Thai Airways purser to the hard discipline of Bitcoin self-custody: the story of how state enterprise bankruptcy, fractional-reserve illusions, and Luna’s smoking crater forged one of Bangkok’s fiercest sound-money maximalists.
            </div>
        </div>

        <!-- MAIN SPREAD: 2 COLUMNS (LEFT: TEXT PART 1 + TG BOX // RIGHT: CLARA FULL-WIDTH PORTRAIT ON TOP + TEXT PART 2 BELOW) -->
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 13px; align-items: stretch; flex-grow: 1;">
            <!-- Column 1: Story Opening + TG Anatomy Box -->
            <div style="display: flex; flex-direction: column; justify-content: space-between; text-align: justify;">
                <div>
                    <p class="p-copy drop-cap" style="font-size: 10.2pt; line-height: 1.40;">
                        To the regulars at Citadel Coffee and Bangkok’s sovereign underground, she is known simply as NN, or Clara. To digital asset derivatives traders, she commands a far more formidable moniker: <strong>Lady Liquidation</strong>. Beneath her trademark serenity and radiant smile lies a battle-hardened veteran of modern economic warfare. Her journey from the polite salons of corporate aviation to the uncompromising trenches of Bitcoin maximalism is a masterclass in how catastrophic institutional failure can awaken the sovereign spirit.
                    </p>
                    <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                        From childhood, Clara harboured a single ambition: to become an "angel" (<em>Nang Fah</em>), as commercial cabin crew are affectionately known in the Kingdom. She pursued the dream with relentless discipline, joining the national flag carrier, Thai Airways International (TG). Over years of service across global routes, she steadily ascended the corporate hierarchy to the coveted rank of <strong>Purser</strong>—the supreme commanding officer of in-flight cabin service on widebody international aircraft. 
                    </p>
                    <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                        She was flying high, literally and figuratively: gold-braided uniform, international layovers, and state-sanctioned prestige offering what seemed an unshakeable fortress of career security.
                    </p>
                    <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                        Then came March 2020. As the COVID-19 pandemic swept the globe, international borders slammed shut with terrifying finality. Entire fleets of Boeing 777s and Airbus A350s were mothballed on the tarmac at Suvarnabhumi, their engines wrapped in protective foil. Clara’s wings were clipped overnight. Airside crew were abruptly rotated into dreary administrative office cubicles, shuffling spreadsheets while watching the national airline bleed hundreds of millions of baht every day.
                    </p>
                    <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                        While foreign carriers across Europe and North America lined up for multi-billion-dollar government bailouts, Thai Airways embarked upon a peculiar, legally convoluted bankruptcy that revealed the dark underbelly of state capitalism. The public was fiercely opposed to bailing out an airline crippled by decades of mismanagement and corruption. 
                    </p>
                    <p class="p-copy" style="font-size: 10.2pt; line-height: 1.40;">
                        The true obstacle, however, was structural: the <strong>State Enterprise Trap</strong>. Under the State Enterprise Labour Relations Act, the government was legally barred from restructuring the workforce, adjusting benefits, or cutting archaic tenure-based captain pay that outstripped the CEO's compensation.
                    </p>
                </div>

                <!-- Framed Dossier Box at Bottom of Column 1 -->
                <div style="border: 1.5px solid #000; padding: 4.5px 6px; background: #faf8f5; font-family: 'Courier Prime', monospace; font-size: 6.8pt; line-height: 1.25; margin-top: 3px;">
                    <div style="background: #000; color: #fff; text-align: center; font-weight: bold; padding: 1.5px; font-size: 6.8pt; text-transform: uppercase; margin-bottom: 3px;">
                        ■ CASE FILE: THE MAY 2020 THAI AIRWAYS MANOEUVRE
                    </div>
                    <div style="display: flex; justify-content: space-between; border-bottom: 0.5px dashed #ccc; padding: 1px 0;">
                        <span>PRE-CRISIS MOF STAKE:</span>
                        <strong>51.03% (State Enterprise)</strong>
                    </div>
                    <div style="display: flex; justify-content: space-between; border-bottom: 0.5px dashed #ccc; padding: 1px 0;">
                        <span>DIVESTMENT TO VAYUPAK 1:</span>
                        <strong>-3.17% (22 May 2020)</strong>
                    </div>
                    <div style="display: flex; justify-content: space-between; border-bottom: 0.5px dashed #ccc; padding: 1.5px 0; color: var(--ink-accent); font-weight: bold;">
                        <span>POST-SALE MOF STAKE:</span>
                        <span>47.86% (Private Status)</span>
                    </div>
                    <div style="display: flex; justify-content: space-between; border-bottom: 0.5px dashed #ccc; padding: 1.5px 0;">
                        <span>TOTAL LIABILITIES IN COURT:</span>
                        <strong>THB 332.2 Billion</strong>
                    </div>
                    <div style="display: flex; justify-content: space-between; border-bottom: 1px solid #000; padding: 1.5px 0;">
                        <span>WORKFORCE HEADCOUNT REDUCTION:</span>
                        <strong>29,000 → 14,500 Staff</strong>
                    </div>
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.2pt; line-height: 1.18; color: var(--ink-secondary); margin-top: 2px; text-align: justify;">
                        By shedding 3.17% of equity overnight, the state stripped away statutory labour protections, dissolved the union, and sent THB 332 billion in liabilities into Central Bankruptcy Court—proving that institutional guarantees evaporate the moment the sovereign ledger turns red.
                    </div>
                </div>
            </div>

            <!-- Column 2: Clara Full-Width Portrait (Top) + Story Continuation (Bottom) -->
            <div style="display: flex; flex-direction: column; justify-content: space-between; text-align: justify;">
                <!-- Clara Centered Portrait Box (Full Column Width, Zero Sidebars) -->
                <div style="border: 1.5px solid #000; padding: 4px; background: #faf8f5; margin-bottom: 4px;">
                    <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.8pt; font-weight: bold; padding: 1.5px; text-transform: uppercase; letter-spacing: 0.06em;">
                        PLATE 5: LADY LIQUIDATION AT CDC 2026 • FROM WINGS TO SATS
                    </div>
                    <img src="issue-04/ads/clara_cdc_conference.jpg" style="width: 100%; height: auto; display: block; margin: 2.5px auto; border: 0.5px solid #ccc;">
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.4pt; line-height: 1.18; text-align: justify; color: var(--ink-secondary); padding: 1px 2px 0 2px;">
                        <strong>Plate 5: Lady Liquidation at the Dispatch.</strong> Former Thai Airways purser Clara (NN) addressing the CDC 2026 end-of-class conference in Bangkok. Having escaped the structural collapse of state enterprise aviation and the illusions of fractional-reserve banking, she now navigates the markets using algorithmic discipline and sovereign Bitcoin.
                    </div>
                </div>

                <!-- Story Continuation in Column 2 -->
                <div>
                    <p class="p-copy no-indent" style="font-size: 10.15pt; line-height: 1.39;">
                        To break this institutional paralysis, the Ministry of Finance executed a calculated masterstroke: in May 2020, days before filing for rehabilitation, the state quietly sold a 3.17 per cent stake to the Vayupak 1 Fund. By slipping state ownership to 47.86 per cent—just below the statutory 50% threshold—Thai Airways legally ceased to be a State Enterprise. 
                    </p>
                    <p class="p-copy" style="font-size: 10.15pt; line-height: 1.39;">
                        In a single stroke of a bureaucrat’s pen, the powerful labour union was dissolved, protective civil service shields were vapourised, and court-supervised corporate restructuring commenced. Retail shareholders and bondholders were summarily wiped out through brutal debt-to-equity conversions and capital reductions.
                    </p>
                    <p class="p-copy" style="font-size: 10.15pt; line-height: 1.39;">
                        Watching the drama unfold from her grounded desk, Clara had an epiphany: the corporate state cared nothing for institutional loyalty. When the balance sheet fractured, the rules were rewritten overnight, and ordinary people were fed into the meat grinder. Her gilded cage was unlocked. She resolved never to let an institution control her destiny again.
                    </p>
                </div>

                <div style="background: #faf8f5; border: 1px solid #000; padding: 2.5px 6px; font-family: 'Courier Prime', monospace; font-size: 6.8pt; display: flex; justify-content: space-between; align-items: center;">
                    <span>■ PROFILE CONTINUES ACROSS THE GUTTER</span>
                    <span style="font-weight: bold; color: var(--ink-accent);">SEE PAGE 5 →</span>
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 04</div>
            <div>BLOCK HEIGHT: 974,068 • 1 SAT/vB</div>
            <div>PAGE 4 OF 8 (CENTERFOLD SPREAD • LEFT)</div>
        </div>
    </div>
"""

PAGE_5_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • SUNDAY, 1 NOVEMBER 2026</div>
            <div>THE SOVEREIGN CENTERFOLD • NOTHING TO DECLARE • PART II</div>
            <div>PAGE 5 OF 8</div>
        </div>

        <!-- UPPER BANNER -->
        <div style="border-bottom: 1.5px solid #000; padding-bottom: 2.5px; margin-bottom: 4px; display: flex; justify-content: space-between; align-items: flex-end;">
            <div>
                <span style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold;">
                    ■ NOTHING TO DECLARE • PROFILE CONTINUATION
                </span>
                <h3 class="font-headline" style="font-size: 1.22rem; font-weight: 900; line-height: 1.08; margin: 1px 0;">
                    THE CRUCIBLE OF LADY LIQUIDATION: WHY CRASHES ARE NOW CELEBRATED
                </h3>
            </div>
            <div style="font-family: 'Courier Prime', monospace; font-size: 6.8pt; text-transform: uppercase; color: #555;">
                CDC ARCHITECTURE • DUAL FREQUENCY
            </div>
        </div>

        <!-- MAIN 3-COLUMN BODY TEXT WITH PULL-QUOTES -->
        <div style="column-count: 3; column-gap: 11px; column-rule: 1px solid #ccc; text-align: justify; margin-bottom: 4px;">
            <p class="p-copy drop-cap" style="font-size: 9.7pt; line-height: 1.32;">
                Walking away from the national carrier, Clara set out in search of economic reality. Her intellectual journey began where many of Thailand’s sound-money journeys begin: listening to the sharp, Austrian-economics podcasts of <strong>Ajarn Tam (Piriya Sambandaraksa)</strong> and enrolling in the legendary technical and philosophical curricula of <strong>Uncle Chaloke Sambandaraksa’s CDC community</strong>. 
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                Crucially, her transition into unapologetic monetary maximalism was cemented in an intensive Bitcoin masterclass taught by a certain veteran technology journalist and Editor-in-Chief of this very <em>Chronicle</em>.
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                For Clara, the study of monetary history felt like having cataracts removed from her eyes.
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                "For the first time in my life, I learned what Fiat money actually was," Clara reflects over a steaming cup of Chiang Rai roast. "I learned about base money—M1—and how commercial fractional-reserve banking multiplies it out of thin air into M2 and M3. I saw how paper currency, which is already an unbacked claim on future labour, is continuously diluted until the purchasing power of an ordinary worker is reduced to an invisible speck. The entire apparatus is a collective hallucination."
            </p>

            <!-- PULL-QUOTE BOX 1 -->
            <div style="border-top: 1.5px solid #000; border-bottom: 1.5px solid #000; padding: 3.5px 2px; margin: 3.5px 0; background: #faf8f5;">
                <p style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.6pt; line-height: 1.22; text-align: center; font-weight: bold; color: var(--ink-accent);">
                    “I saw M1 multiply into M2, and how real money—already diluted—was diluted even further to a tiny fraction. It was all a grand, fragile illusion.”
                </p>
            </div>

            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                The fragility of the custodial banking apparatus soon struck even closer to home. A close friend of Clara’s had their personal commercial bank accounts summarily frozen by anti-money-laundering compliance algorithms. 
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                The friend’s only "crime"? They had innocently received a routine commercial transfer from an acquaintance who was subsequently flagged in a third-party financial probe. Without charges, without a hearing, and without recourse, an ordinary citizen was instantaneously debanked on an automated whim.
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                "That terrified me," Clara admits. "You look at your mobile banking application and you think those numbers belong to you. They do not. They belong to the compliance officer, the central bank, and the state. If you cannot hold the keys, you are merely a guest in someone else’s database."
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                Yet reaching true sovereign mastery requires passing through the fires of the market. Clara’s baptism arrived during the catastrophic market crashes of 2022. Like many eager newcomers, she attempted to catch falling knives during the implosion of the Terra/LUNA algorithmic stablecoin and the ensuing FTX fraud, watching a significant portion of her accumulated capital evaporate into the digital ether. 
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                Lesser mortals would have fled back to the comforting familiarity of high-street bank deposits. Clara did the opposite: she embraced the lesson.
            </p>

            <!-- PULL-QUOTE BOX 2 -->
            <div style="border-top: 1.5px solid #000; border-bottom: 1.5px solid #000; padding: 3.5px 2px; margin: 3.5px 0; background: #faf8f5;">
                <p style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.6pt; line-height: 1.22; text-align: center; font-weight: bold; color: var(--ink-accent);">
                    “When the market crashes and leveraged tourists get wiped out, it is no longer a time of dread. In our system, liquidations are a celebration.”
                </p>
            </div>

            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                Working closely with fellow quantitative analysts in the CDC community, she abandoned speculative emotional trading and developed a sophisticated, dual-frequency algorithmic execution strategy—a "system within a system." Designed to exploit the mechanical over-leverage of retail speculators, the architecture operates across complementary time horizons: if the high-frequency breakout routine stumbles, the low-frequency macro accumulator effortlessly harvests the volatility. 
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                Under this ruthless discipline, market-wide cascades ceased to be disasters. Instead of dreading the liquidation of over-leveraged traders, Clara’s desks began to view mass margin calls as predictable liquidity events. 
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                Thus, <strong>Lady Liquidation</strong> was christened. When red candles cascade across the exchange terminals and tourists panic, Clara merely smiles, executes her execution parameters, and scoops up discounted Satoshis to stack into deep cold storage. 
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32; font-style: italic; color: #555;">
                (How does this proprietary multi-frequency engine function in mathematical detail? Well... that is an investigation for another edition).
            </p>
            <p class="p-copy" style="font-size: 9.7pt; line-height: 1.32;">
                Today, Clara stands as a radiant pillar of Bangkok’s Bitcoin renaissance. She manages her own private keys, validates her own blocks, and spends her afternoons mentoring curious newcomers on the porch of Citadel Coffee. She has survived the collapse of corporate aviation, outsmarted the state enterprise liquidators, and mastered the arithmetic of sound money.
            </p>
            <p class="p-copy no-indent" style="font-size: 9.7pt; line-height: 1.32; font-weight: bold; color: var(--ink-accent); margin-top: 3px;">
                She looks the world in the eye, checks her hardware wallet, and smiles. She has Nothing to Declare. <span style="font-family: 'Courier Prime', monospace; font-size: 8.6pt; color: #000; font-weight: bold;">(contact Wibulrak M. Clara on FB)</span>
            </p>
        </div>

        <!-- LOWER CENTERFOLD DOSSIER & CITADEL COFFEE PORCH DISPATCH -->
        <div style="border: 1.5px solid #000; padding: 5px 7px; background: #faf8f5; margin-top: 2px;">
            <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.8pt; font-weight: bold; padding: 1.5px; text-transform: uppercase; letter-spacing: 0.08em; margin-bottom: 4px;">
                ■ FIELD NOTES FROM THE CITADEL PORCH • THE DUAL-FREQUENCY ENGINE &amp; FLAT WHITE DISPATCH
            </div>

            <div style="display: grid; grid-template-columns: 1.15fr 1fr; gap: 10px; align-items: stretch;">
                <!-- Left: Dual-Frequency System Architecture -->
                <div style="border: 1px solid #000; background: #fff; padding: 4px 6px; font-family: 'Courier Prime', monospace; font-size: 6.7pt; line-height: 1.26; display: flex; flex-direction: column; justify-content: space-between;">
                    <div>
                        <div style="font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1.5px; margin-bottom: 3px; display: flex; justify-content: space-between;">
                            <span>ANATOMY OF "A SYSTEM WITHIN A SYSTEM"</span>
                            <span>CDC QUANT LABS</span>
                        </div>
                        <div style="margin-bottom: 2.5px;">
                            <strong>1. THE MACRO BASELINE (LOW-FREQUENCY):</strong> Trend-following structural accumulation engine patterned on CDC Action Zone principles. Captures multi-month cyclical expansions while filtering daily noise.
                        </div>
                        <div style="margin-bottom: 2.5px;">
                            <strong>2. THE VOLATILITY HARVESTER (HIGH-FREQUENCY):</strong> Counter-cascade liquidity traps placed at major leveraged liquidation clusters. When over-leveraged retail longs or shorts are forcibly closed by exchange engines, the harvester absorbs the wick and sweeps net profits directly into cold-storage UTXOs.
                        </div>
                        <div>
                            <strong>3. THE GOLDEN RULE:</strong> Never pledge core cold-storage Bitcoin as derivatives collateral. Fiat and stablecoins are merely ammunition; Satoshi’s ledger is the final settlement vault.
                        </div>
                    </div>
                    <div style="border-top: 0.5px solid #ccc; padding-top: 2px; font-size: 6.2pt; color: var(--ink-accent); font-weight: bold; text-align: center;">
                        ENQUIRIES &amp; MENTORSHIP: CONTACT WIBULRAK M. CLARA ON FB
                    </div>
                </div>

                <!-- Right: Citadel Coffee Piccolo Latte Photo & Porch Invitation -->
                <div style="border: 1px solid #000; background: #fff; padding: 4px 6px; display: grid; grid-template-columns: 1.05fr 1fr; gap: 7px; align-items: center;">
                    <div>
                        <img src="issue-04/ads/citadel_piccolo_latte.jpg" style="width: 100%; height: 42mm; object-fit: cover; display: block; border: 1px solid #000;">
                        <div style="font-family: 'Courier Prime', monospace; font-size: 5.8pt; text-align: center; color: #555; margin-top: 1.5px;">
                            PICCOLO LATTE • CITADEL PORCH
                        </div>
                    </div>
                    <div style="font-size: 8.0pt; line-height: 1.22; text-align: justify;">
                        <div style="font-family: 'Courier Prime', monospace; font-size: 6.6pt; font-weight: bold; color: var(--ink-accent); border-bottom: 1px solid #000; padding-bottom: 1px; margin-bottom: 2.5px;">
                            ☕ THE PORCH TABLE
                        </div>
                        <p style="text-indent: 0; margin-bottom: 3px;">
                            Most afternoons, you will find Clara at the wooden tables of <strong>Citadel Coffee</strong> with a freshly poured Piccolo Latte, discussing chart geometry, UTXO hygiene, and sound money with fellow sovereigns.
                        </p>
                        <div style="font-family: 'Courier Prime', monospace; font-size: 6.2pt; background: #fdf2e9; border: 0.5px solid var(--ink-accent); padding: 2px 3px; text-align: center;">
                            <strong>FB: Wibulrak M. Clara</strong>
                        </div>
                    </div>
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 04</div>
            <div>BLOCK HEIGHT: 974,068 • 1 SAT/vB</div>
            <div>PAGE 5 OF 8 (CENTERFOLD SPREAD • RIGHT)</div>
        </div>
    </div>
"""

PAGE_6_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • SUNDAY, 1 NOVEMBER 2026</div>
            <div>THE SEGREGATED WITNESS • BY DON SAMBANDARAKSA</div>
            <div>PAGE 6 OF 8</div>
        </div>

        <!-- HEADER BANNER -->
        <div style="border-bottom: 1.5px solid #000; padding-bottom: 2px; margin-bottom: 3.5px;">
            <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.08em;">
                ■ THE SEGREGATED WITNESS • FAMILY DINNERS, UNUSED LAND TAXES &amp; BANGKOK LORE
            </div>
            <h2 class="font-headline" style="font-size: 1.36rem; font-weight: 900; line-height: 1.08; margin: 1.5px 0;">
                THE BUFFALO CAROUSEL OF SAPHAN KHWAI
            </h2>
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.8pt; line-height: 1.2; color: var(--ink-secondary);">
                In which my father’s dinner-table childhood myth of railway-crossing herders collides with municipal tax loopholes, Britain’s foot-and-mouth subsidy racket, and an unsparing AI fact-check.
            </div>
        </div>

        <!-- HERO FULL-WIDTH PHOTO: UNCLE CHALOKE IN THE PADDY -->
        <div style="border: 1.5px solid #000; padding: 4.5px; background: #faf8f5; margin-bottom: 4px;">
            <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.8pt; font-weight: bold; padding: 1.5px; text-transform: uppercase; letter-spacing: 0.08em;">
                PLATE 6: THE AGRARIAN SOVEREIGN • UNCLE CHALOKE IN THE FLOODED PADDY
            </div>
            <img src="issue-04/ads/chaloke_rice_paddy_hero.jpg" style="width: 100%; height: 65mm; object-fit: cover; display: block; margin: 3px auto; border: 0.5px solid #ccc;">
            <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.6pt; line-height: 1.20; text-align: center; color: var(--ink-secondary); padding: 2px 6px 0 6px;">
                <strong>Plate 6: The Agrarian Sovereign.</strong> Uncle Chaloke Sambandaraksa wading knee-deep into the flooded mud in traditional indigo <em>Mor Hom</em> to plant green rice seedlings with his own two hands. Now that his knees have officially retired from manual paddy labour, his son’s helpful proposal to substitute rice planting with a small herd of tax-deductible water buffaloes failed to win matriarchal approval.
            </div>
        </div>

        <!-- 3-COLUMN STORY TEXT BELOW HERO PHOTO -->
        <div style="column-count: 3; column-gap: 11px; column-rule: 1px solid #ccc; text-align: justify; flex-grow: 1;">
            <p class="p-copy drop-cap" style="font-size: 9.8pt; line-height: 1.34;">
                Around our family dining table, history is a rolling oral epic presided over by my father, Uncle Chaloke. His memories of post-war Bangkok possess a pastoral romance that sounds fantastical amidst Phahonyothin's modern concrete canyons. Chief among these parables is the legend of Saphan Khwai—the "Buffalo Bridge."
            </p>
            <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                In Dad’s childhood recollection, northern Bangkok was an emerald sea of paddy. At its heart stood a wooden bridge across the railway, built because splayed hooves slipped helplessly on iron tracks. And who herded these beasts? Dad insisted with absolute conviction they were driven by an immigrant clan called the <em>Khaek Kratip</em>—<em>Khaek</em> meaning South Asian, and <em>Kratip</em> the woven sticky-rice basket. For decades, this was undisputed Bangkok gospel.
            </p>
            <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                The legend resurfaced recently thanks to Thailand’s Land and Building Tax Act. To dodge escalating taxes on "vacant land," tycoons famously plant sad banana trees on prime Rama IX plots. Surveying our own acreage, Dad lamented that planting hundreds of bananas was a dreadful nuisance. In years past, Dad would happily don his indigo <em>Mor Hom</em> farmer shirt, wade knee-deep into flooded paddy mud, and plant rice seedlings with his own hands (Plate 6). But with his knees now retired from manual labour, I reviewed the tax code and helpfully suggested purchasing a small herd of water buffaloes instead.
            </p>
            <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                Dad was immediately intrigued. My mother, sitting across the table, was decidedly not amused.
            </p>
            <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                The Royal Gazette is accommodating: the Ministry of Finance mandates merely <strong>one buffalo per five rai</strong>. On ten rai, two beasts chewing cud transform prime real estate into a tax-exempt farm. Better yet, why keep them permanently? Why not buy two cooperative calves and operate a mobile rotation in a pickup truck? When the district officer audits Plot A on Tuesday, the buffaloes graze peacefully. On Wednesday, they are driven across town to inspect Plot B.
            </p>
            <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                This scheme has venerable precedent. In 1990s Britain, the EU tied farm subsidies to headage payments per live beast on census days. Livestock dealers promptly invented the "livestock carousel," trucking animals between fields just ahead of inspectors. When Foot-and-Mouth struck in 2001, this regulatory carousel became a biological super-spreader, culling six million beasts. In Bangkok, our carousel wouldn't trigger a plague; at worst, an epic tailback on the Don Mueang Tollway as two calves cross three lanes of traffic to beat the revenue assessor.
            </p>
            <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                As Dad recounted the tale once more, I pulled out my phone and asked Gemini to cross-reference his memory of the <em>Khaek Kratip</em>. What the AI returned sent a roar of laughter through the room:
            </p>
            <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                Over eighty years, Dad’s memory had blended three separate histories: First, it was never <em>Kratip</em>; it was <strong>Nai Hang E.M. Katib</strong> (Fazal Ali Katib), an Indian merchant who imported French perfumes and Bohemian crystal for King Chulalongkorn's court, later subdividing his hundred-rai estate into <strong>Soi Ari</strong>. Second, the immigrants leasing his land were Pashtun beef traders and Uttar Pradesh Hindus running urban dairy pastures, delivering fresh milk in glass bottles. Third, the buffaloes were driven from Isan by legendary drovers, <strong>Nai Hoi</strong>, resting their herds before selling to Central Plains farmers. Dad had combined a crystal merchant, sticky rice, Pashtun dairy cows, and Isan drovers into fabled buffalo cowboys!
            </p>
            <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                While the table dissolved into laughter, my mother nodded with serene vindication. "Of course it was Katib," Mom said calmly. As a schoolgirl in the 1950s, she accompanied her mother—my grandmother—to that very department store by Saphan Chang Rong Si. More remarkably, my grandmother had worked as an estate agent—or "realtor"—brokering land sales for Nai Hang Katib himself as he turned pastures into Soi Ari. While Dad mythologised buffaloes from a distance, Mom and Grandma had actually done business with the man who built the suburb.
            </p>
            <p class="p-copy" style="font-size: 9.8pt; line-height: 1.34;">
                Dad chuckled, unbothered by algorithmic correction. Human memory is much like an unconfirmed mempool: it aggregates inputs, strips inconvenient signatures, and settles into whatever narrative best warms the soul. Besides, if City Hall ever audits our livestock exemption, we can simply explain our rotating calves are direct descendants of Nai Hang Katib’s herd—and invite the assessor to walk across the bridge to count them himself.
            </p>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 04</div>
            <div>BLOCK HEIGHT: 974,068 • 1 SAT/vB</div>
            <div>PAGE 6 OF 8 (THE SEGREGATED WITNESS)</div>
        </div>
    </div>
"""

PAGE_7_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • SUNDAY, 1 NOVEMBER 2026</div>
            <div>REGIONAL INTELLIGENCE, 0-CONF DISPATCHES &amp; CLASSIFIEDS</div>
            <div>PAGE 7 OF 8</div>
        </div>

        <!-- MAIN SPREAD: 2 COLS LEAD DISPATCH (LEFT) + 1 COL CLASSIFIEDS & 0-CONF BRIEFS (RIGHT) -->
        <div style="display: grid; grid-template-columns: 1.85fr 1.15fr; gap: 11px; align-items: stretch; flex-grow: 1;">
            <!-- Left: Regional Lead Feature (Who Guards the Skyway?) -->
            <div style="display: flex; flex-direction: column; justify-content: space-between;">
                <div>
                    <div style="border-bottom: 1.5px solid #000; padding-bottom: 2px; margin-bottom: 3.5px;">
                        <div style="font-family: 'Courier Prime', monospace; font-size: 7.2pt; text-transform: uppercase; color: var(--ink-accent); font-weight: bold; letter-spacing: 0.08em;">
                            ■ GEOPOLITICAL TELECOM • THE ORBITAL SOVEREIGNTY PARADOX • SPECIAL DISPATCH
                        </div>
                        <h2 class="font-headline" style="font-size: 1.25rem; font-weight: 900; line-height: 1.1; margin: 1.5px 0;">
                            WHO GUARDS THE SKYWAY? THE STRANGE DIALECTIC OF ELON’S CONSTELLATION
                        </h2>
                        <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 8.4pt; line-height: 1.2; color: var(--ink-secondary);">
                            To Brazil, low-Earth orbit satellites are an intolerable assault on judicial supremacy; to the UAE, an uncuttable insurance policy against maritime sabotage; and to Bangkok, an outrage that nobody has offered Chaichanok a seat on the board.
                        </div>
                    </div>

                    <div style="column-count: 2; column-gap: 10px; column-rule: 1px solid #ccc; text-align: justify; margin-bottom: 3px;">
                        <p class="p-copy drop-cap" style="font-size: 9.45pt; line-height: 1.33;">
                            On the exact morning President Lula completed his consolidation of power in Brasília—unleashing the state against Elon Musk’s digital empire—the Brazilian Supreme Court declared war on the sky.
                        </p>
                        <p class="p-copy" style="font-size: 9.45pt; line-height: 1.33;">
                            Having banned X and frozen Starlink's bank accounts, the court threatened to revoke its commercial licence. Musk’s counter-move was swift: Starlink activated <strong>Direct-to-Cell</strong> across Brazil. Ordinary citizens with standard smartphones exchanged data with low-orbit transponders 550 kilometres overhead, bypassing terrestrial telecom cartels and judicial edicts. To Brasília, Starlink was a rogue destroyer of sovereignty.
                        </p>
                        <p class="p-copy" style="font-size: 9.45pt; line-height: 1.33;">
                            Yet that same afternoon, eight thousand miles east, the United Arab Emirates deployed Starlink as a sovereign backup across all government ministries and financial clearing networks. With Iranian gunboats in the Strait of Hormuz and Houthi sea-drones periodically severing Red Sea submarine fibre cables, Abu Dhabi recognised that subsea cables are vulnerable chokepoints. To the Emirates, orbital constellations are sovereignty's celestial guarantor.
                        </p>
                        <p class="p-copy" style="font-size: 9.45pt; line-height: 1.33;">
                            Consider Southeast Asia’s recent war of words. When Singapore smugly reminded Jakarta that Indonesia’s internet routes through Lion City hubs, Indonesian Digital Minister Meutya Hafid fired back: Singapore's cables pass directly through <strong>Indonesian territorial waters</strong>. Were those cables cut, eighty per cent of Singapore’s international bandwidth would vanish into the Java Sea. Jakarta is now laying direct bypass cables to Australia and building server farms in Batam to avoid foreign switchboards.
                        </p>
                        <p class="p-copy" style="font-size: 9.45pt; line-height: 1.33;">
                            Could low-orbit satellites rescue Thailand? Hah. No way. In Bangkok, digital innovation drowns in concession politics. Since the 1990s, when TOT and CAT invented the Build-Transfer-Operate concession racket—minting telecom tycoons and lifetime board seats—every network has paid tribute to local barons. Today, as powerbroker Chaichanok Chidchob and the Buriram machine tighten their grip over transport and digital economy ministries, foreign satellites beaming untaxed internet straight to Thai phones is an unspeakable heresy. Where is the 51% nominee shareholding? Where is the gateway concession? And where is the directorship for the minister's cousin?
                        </p>
                        <p class="p-copy" style="font-size: 9.45pt; line-height: 1.33;">
                            To an autocrat, Starlink is piracy. To a besieged nation, an uncuttable lifeline. To a Thai politician, it is something far worse: a tollbooth they cannot rob.
                        </p>
                    </div>
                </div>

                <!-- Plate 4 Woodcut: The Battle for the Ether (FULL WIDTH, ZERO WHITE SIDEBARS) -->
                <div style="border: 1.5px solid #000; padding: 4px; background: #faf8f5;">
                    <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.6pt; font-weight: bold; padding: 1.5px; text-transform: uppercase;">
                        PLATE 4: THE BATTLE FOR THE ETHER • SATELLITES VS. SEABEDS
                    </div>
                    <img src="issue-04/ads/starlink_sovereignty_woodcut_trimmed.jpg" style="width: 100%; height: auto; display: block; margin: 2.5px auto; border: 0.5px solid #ccc;">
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.3pt; line-height: 1.18; text-align: center; color: var(--ink-secondary); padding: 1px 3px 0 3px;">
                        <strong>Plate 4: The Battle for the Ether.</strong> Low-Earth orbit satellites care nothing for admiralty law, ministerial decrees, severed subsea telegraph cables, or the sacred Thai tradition of the boardroom sinecure.
                    </div>
                </div>
            </div>

            <!-- Right Column: Adopt a Familiar & 0-Conf Dispatches -->
            <div style="display: flex; flex-direction: column; justify-content: space-between; gap: 5px;">
                <!-- Adopt a Familiar (Free Dogesats) with Photo (PROMINENT SIZING) -->
                <div style="border: 1.5px solid #000; padding: 4.5px; background: #faf8f5; font-family: 'Courier Prime', monospace; font-size: 6.8pt; line-height: 1.22;">
                    <div style="background: var(--ink-accent); color: #fff; text-align: center; font-weight: bold; padding: 1.5px; font-size: 7.0pt;">
                        ■ ADOPT A FAMILIAR • PROOF-OF-SLEEP
                    </div>
                    <img src="issue-04/ads/free_dogesats_puppy_tight.jpg" style="width: 100%; height: 56mm; object-fit: cover; display: block; margin: 3px auto; border: 0.5px solid #ccc;">
                    <div style="font-weight: bold; margin-top: 2px; color: var(--ink-accent); text-align: center; font-size: 7.3pt;">
                        FREE DOGESATS: EXHAUSTED BY THE BEAR MARKET
                    </div>
                    <p style="text-indent: 0; font-family: 'EB Garamond', serif; font-size: 8.2pt; line-height: 1.20; margin: 2px 0; text-align: justify;">
                        Candidate No. 4 demonstrating our patented Proof-of-Sleep (PoS) consensus mechanism. Having consumed his morning kibble, this canine collapsed directly across the porcelain rim.
                    </p>
                    <div style="font-size: 6.3pt; border-top: 0.5px solid #ccc; padding-top: 2px;">
                        • <strong>SPECIFICATIONS:</strong> 100% cold-storage resting state; zero-KYC required.<br>
                        • <strong>ADOPTION FEE:</strong> 0 Sats. (Adopter must supply blanket &amp; low bowl).<br>
                        <strong>ENQUIRIES:</strong> Newsroom Porch, Citadel Coffee.
                    </div>
                </div>

                <!-- 0-Conf Dispatches Box -->
                <div style="border: 1.5px solid #000; padding: 4.5px 6px; background: #faf8f5; flex-grow: 1; display: flex; flex-direction: column; justify-content: space-between; font-size: 7.85pt; line-height: 1.26; text-align: justify;">
                    <div>
                        <div style="font-family: 'Courier Prime', monospace; font-size: 7.1pt; font-weight: bold; border-bottom: 1.5px solid #000; padding-bottom: 1.5px; margin-bottom: 3px; color: var(--ink-accent);">
                            ■ 0-CONF DISPATCHES • UNCONFIRMED WIRE
                        </div>

                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong>THE ACCIDENTAL PROPHET:</strong> HBO's Cullen Hoback declared Peter Todd Satoshi because he finished Nakamoto’s sentence in 2010. Todd sighed: <em>"I was 23 and learning C++."</em> The only probe where conviction earns a $100bn bounty and 20,000 LinkedIn requests.
                        </div>

                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong>THE FALLEN CROCODILE:</strong> Razzlekhan &amp; Lichtenstein face sentencing for laundering 119,754 Bitfinex BTC. Despite burying gold coins, unencrypted private keys sat in a plaintext iCloud file. A $10bn heist undone by the OPSEC of a dentist.
                        </div>

                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong>DANISH IMAGINARY TAXES:</strong> Denmark proposes taxing <em>unrealised</em> crypto gains in 2026. Citizens must pay cash taxes on paper profits from Bitcoin they haven't sold, with no refunds if prices dump. Nordic ingenuity taxing non-existent wealth.
                        </div>

                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong>SATYA’S NUCLEAR GAMBLE:</strong> Microsoft shareholders forced a vote on Bitcoin treasury holdings. The board urged "NO," calling Bitcoin "too volatile," while pouring $100bn into Three Mile Island to power chatbot hallucinations.
                        </div>

                        <div style="margin-bottom: 3px; border-bottom: 0.5px dashed #ccc; padding-bottom: 2px;">
                            <strong>THE TAMARIND ROAST STANDARD:</strong> While central banks debate 25-basis-point rate cuts, the Citadel Roastery maintains a strict 205°C first-crack consensus on all Chiang Rai Arabica batches—settling exclusively over Lightning with zero counterparty risk.
                        </div>

                        <div>
                            <strong>NODE HYGIENE REMINDER:</strong> Running a pruning node on a studio apartment router is admirable; verifying your own UTXOs over Tor while sipping a Piccolo Latte at the Citadel is civilisation.
                        </div>
                    </div>

                    <div style="font-family: 'Courier Prime', monospace; font-size: 5.8pt; color: #555; text-align: right; border-top: 0.5px solid #ccc; padding-top: 1.5px;">
                        MEMPOOL STATUS: UNCONFIRMED • NO SIGNATURES STRIPPED
                    </div>
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 04</div>
            <div>BLOCK HEIGHT: 974,068 • 1 SAT/vB</div>
            <div>PAGE 7 OF 8 (REGIONAL &amp; CLASSIFIEDS)</div>
        </div>
    </div>
"""

PAGE_8_HTML = """
    <div style="display: flex; flex-direction: column; justify-content: space-between; flex-grow: 1;">
        <!-- RUNNING HEADER -->
        <div class="running-header">
            <div>THE CITADEL CHRONICLE • SUNDAY, 1 NOVEMBER 2026</div>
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
                <!-- Photo 1: Bitcoin Cappuccino -->
                <div style="border: 1.5px solid #000; padding: 3.5px; background: #fff;">
                    <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.4pt; font-weight: bold; padding: 1.5px; text-transform: uppercase;">
                        PROOF-OF-ROAST: CHIANG RAI ARABICA CAPPUCCINO
                    </div>
                    <img src="issue-04/ads/citadel_bitcoin_cappuccino.jpg" style="width: 100%; height: 65mm; object-fit: cover; display: block; margin: 2.5px auto; border: 0.5px solid #ccc;">
                    <div style="font-family: 'Playfair Display', serif; font-style: italic; font-size: 7.2pt; line-height: 1.18; text-align: center; color: var(--ink-secondary);">
                        Single-origin highland beans roasted over seasoned tamarind wood, crowned with silky microfoam and our signature ₿ cinnamon stencil.
                    </div>
                </div>

                <!-- Photo 2: Young Coconut Cake -->
                <div style="border: 1.5px solid #000; padding: 3.5px; background: #fff;">
                    <div style="background: #000; color: #fff; text-align: center; font-family: 'Courier Prime', monospace; font-size: 6.4pt; font-weight: bold; padding: 1.5px; text-transform: uppercase;">
                        FRESH DAILY: CITADEL YOUNG COCONUT CAKE
                    </div>
                    <img src="issue-04/ads/citadel_coconut_cake.jpg" style="width: 100%; height: 65mm; object-fit: cover; display: block; margin: 2.5px auto; border: 0.5px solid #ccc;">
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
                        <strong>NEWSROOM DAEMON:</strong> Antigravity AI<br>
                        <span style="font-size: 7.0pt; color: #555;">(Autonomous Sub-Editor, Hot-Lead Typesetting &amp; Broadsheet Engraving)</span>
                    </div>
                    <div style="margin-bottom: 3.5px;">
                        <strong>PRINTED &amp; DISTRIBUTED AT:</strong><br>
                        Citadel Coffee Roasters &amp; Bakery, The Bitcoin Citadel, Pathum Thani, Thailand.
                    </div>
                    <div style="border: 1px solid #000; background: #fff; padding: 3.5px 5px; font-family: 'Courier Prime', monospace; font-size: 6.4pt; line-height: 1.22; margin-top: 3px;">
                        <strong>EDITION SPECIFICATIONS:</strong><br>
                        • Imposition: Double-Sided A3 Saddle-Folded to 8-Page A4 Booklet<br>
                        • Master Plates: 600 DPI Archival Raster &amp; Vector PDF<br>
                        • Editorial Policy: Zero Corporate Sponsors • Zero Fiat Debasement
                    </div>
                    <div style="border: 1px solid #000; background: #fdf2e9; padding: 3.5px 5px; font-family: 'Courier Prime', monospace; font-size: 6.4pt; line-height: 1.22; margin-top: 4px;">
                        <strong style="color: var(--ink-accent);">CITADEL COMPOUND &amp; ROASTERY HOURS:</strong><br>
                        • Open Daily: Espresso Bar, Bakery &amp; Hardware Wallet Clinic<br>
                        • Location: The Bitcoin Citadel, Pathum Thani (Greater Bangkok)<br>
                        • Payment Protocol: Bitcoin On-Chain &amp; Lightning Network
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
                        <img src="issue-04/ads/nostr_qr.png" style="width: 24mm; height: 24mm; border: 1px solid #000; display: block;" onerror="this.src='issue-03/ads/nostr_qr.png'">
                        <div style="font-size: 6.8pt; line-height: 1.24;">
                            <strong>SCAN TO FOLLOW ON NOSTR:</strong><br>
                            Uncensored, cryptographically signed dispatches published directly to independent relays. No shadowbans, no algorithms, no corporate masters.
                        </div>
                    </div>

                    <div style="background: #fff; border: 0.5px solid #000; padding: 3px 4px; word-break: break-all; font-size: 6.2pt; margin-bottom: 4px;">
                        <strong>EDITOR'S NPUB:</strong><br>
                        npub1mwpsruysa2nv0ukv9mzssk8grfp7tdhftvcrs3azu9sfrhnasl7qu5uu3w
                    </div>

                    <div style="background: #fdf2e9; border: 1.5px solid var(--ink-accent); padding: 4px 5px; font-size: 6.6pt; margin-bottom: 4px;">
                        <strong>LIGHTNING NEWSROOM TIP JAR (LUD-16):</strong><br>
                        <code style="font-weight: bold; font-size: 7.8pt; color: var(--ink-accent);">don@citadelchronicle.com</code><br>
                        (Every satoshi funds newsprint ink, tamarind roasting wood, young coconut cakes &amp; Newsroom Familiar kibble).
                    </div>

                    <div style="background: #fff; border: 1px solid #000; padding: 3px 5px; font-size: 6.1pt; line-height: 1.20;">
                        <strong>WEB ARCHIVE &amp; BACK ISSUES:</strong><br>
                        Read Issues No. 01–04 online at <strong>citadelchronicle.com</strong> or verify block headers against your local Bitcoin Knots / Core node.
                    </div>
                    <div style="background: #fff; border: 1px solid #000; padding: 3px 5px; font-size: 6.1pt; line-height: 1.20; margin-top: 4px;">
                        <strong>CRYPTOGRAPHIC PROOF OF PUBLICATION:</strong><br>
                        Timestamped at Bitcoin Block <strong>974,068</strong> (1 Nov 2026). No article in this publication may be retroactively edited, frozen, or blacklisted by any central authority.
                    </div>
                </div>

                <div style="border-top: 1px solid #000; padding-top: 2px; font-size: 6.0pt; text-align: center; color: #555;">
                    ALL RIGHTS RESERVED TO SATOSHI NAKAMOTO • NIP-05 VERIFIED
                </div>
            </div>
        </div>

        <!-- FOOTER LINE -->
        <div class="footer-line">
            <div>THE CITADEL CHRONICLE • ISSUE NO. 04</div>
            <div>BLOCK HEIGHT: 974,068 • 1 SAT/vB</div>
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
    <title>THE CITADEL CHRONICLE — Issue No. 04 (1 November 2026)</title>
    <meta name="description" content="Issue No. 04 of The Citadel Chronicle: The $6.3bn Binance Exploit, 'That Kind of Control is an Illusion' (Sir Patrick Stewart In Memoriam), Nothing to Declare (Lady Liquidation), The Buffalo Carousel of Saphan Khwai, and Who Guards the Skyway?">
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
                <span class="px-2.5 py-1 rounded text-xs font-bold bg-amber-600 text-stone-950 font-extrabold shadow" title="Currently viewing Issue No. 04 (Editorial Proof)">🗞️ No. 04 (PROOF)</span>
                <a href="index.html" class="px-2.5 py-1 rounded text-xs font-bold transition bg-stone-800 text-stone-300 hover:bg-stone-700 hover:text-white border border-stone-600" title="Issue No. 03 (Latest Printed)">🗞️ No. 03</a>
                <a href="issue-02.html" class="px-2.5 py-1 rounded text-xs font-bold transition bg-stone-800 text-stone-300 hover:bg-stone-700 hover:text-white border border-stone-600" title="Issue No. 02">🏛️ No. 02</a>
                <a href="issue-01.html" class="px-2.5 py-1 rounded text-xs font-bold transition bg-stone-800 text-stone-300 hover:bg-stone-700 hover:text-white border border-stone-600" title="Issue No. 01">🏛️ No. 01</a>
            </div>
            <span class="font-bold tracking-widest text-amber-500 uppercase hidden sm:inline">THE CITADEL CHRONICLE • ISSUE 04</span>
        </div>

        <!-- VIEW SELECTOR BUTTONS -->
        <div class="flex flex-wrap items-center gap-1.5" id="viewControls">
            <button onclick="setViewMode('mobile')" id="btnMobile" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">📱 Mobile</button>
            <button onclick="setViewMode('p1')" id="btnP1" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P1 (Cover)</button>
            <button onclick="setViewMode('p2')" id="btnP2" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P2 (Leader)</button>
            <button onclick="setViewMode('p3')" id="btnP3" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P3 (Heist)</button>
            <button onclick="setViewMode('centerfold')" id="btnCenterfold" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P4+P5 (Centerfold)</button>
            <button onclick="setViewMode('p6')" id="btnP6" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P6 (Buffalo)</button>
            <button onclick="setViewMode('p7')" id="btnP7" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P7 (Skyway)</button>
            <button onclick="setViewMode('p8')" id="btnP8" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition">P8 (Market)</button>
            <button onclick="setViewMode('all-pages')" id="btnAllPages" class="px-2 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 transition active-mode">All 8 Pages</button>
        </div>

        <!-- ACTIONS & DOWNLOADS -->
        <div class="flex items-center gap-2">
            <button onclick="toggleDarkInk()" id="btnInkMode" class="px-2.5 py-1 bg-stone-800 hover:bg-stone-700 rounded border border-stone-600 text-stone-300">🌙 Inky</button>
            <a href="citadel_chronicle_issue04.pdf" download class="px-2.5 py-1 bg-amber-700 hover:bg-amber-600 text-white rounded font-bold shadow">🖨️ Vector PDF</a>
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
        <div>THE CITADEL CHRONICLE • ISSUE NO. 04 • EDITORIAL REVIEW DRAFT • 1 NOVEMBER 2026</div>
        <div class="mt-1">Double A3 8-Page Booklet Architecture • Strict Legibility Standard (9.8pt - 10.2pt) • All Rights Reserved to Satoshi Nakamoto</div>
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
                showToast("CENTERFOLD SPREAD: PAGES 4 & 5 (NOTHING TO DECLARE)");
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

# Save issue-04.html
out_html = os.path.join(WORKING_DIR, "issue-04.html")
with open(out_html, "w", encoding="utf-8") as f:
    f.write(WEB_HTML)
print(f"Saved {out_html}")

# Generate 8-Page Vector PDF via Google Chrome Headless
pdf_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue04.pdf")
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

# -------------------------------------------------------------
# 600 DPI MASTER PRINT ASSETS & A3 BOOKLET IMPOSITION
# -------------------------------------------------------------
print("\n--- GENERATING 600 DPI PRINT-READY MASTER ASSETS ---")
img_prefix_600 = os.path.join(WORKING_DIR, "citadel_chronicle_issue04_p")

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
    page_dst_600 = os.path.join(WORKING_DIR, f"citadel_chronicle_issue04_page{i}_600dpi.jpg")
    page_dst_social = os.path.join(WORKING_DIR, f"citadel_chronicle_issue04_page{i}_social.jpg")
    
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
    p[i] = Image.open(os.path.join(WORKING_DIR, f"citadel_chronicle_issue04_page{i}_600dpi.jpg"))

w, h = p[1].size

# -------------------------------------------------------------
# SHEET 1 (OUTSIDE SHEET):
#   Outside: Page 8 (Left) + Page 1 (Right)  [Outer Cover]
#   Inside:  Page 2 (Left) + Page 7 (Right)  [Inside Cover]
# -------------------------------------------------------------
print("\nAssembling A3 Sheet 1 (Outside Sheet)...")
s1_out = Image.new("RGB", (w * 2, h), (255, 255, 255))
s1_out.paste(p[8], (0, 0))
s1_out.paste(p[1], (w, 0))
s1_out_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue04_a3_sheet1_outside_p8_p1_600dpi.jpg")
s1_out.save(s1_out_path, quality=95)
print(f"  • Saved A3 Sheet 1 Outside (P8+P1): {s1_out.size}")

s1_in = Image.new("RGB", (w * 2, h), (255, 255, 255))
s1_in.paste(p[2], (0, 0))
s1_in.paste(p[7], (w, 0))
s1_in_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue04_a3_sheet1_inside_p2_p7_600dpi.jpg")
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
s2_out_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue04_a3_sheet2_outside_p6_p3_600dpi.jpg")
s2_out.save(s2_out_path, quality=95)
print(f"  • Saved A3 Sheet 2 Outside (P6+P3): {s2_out.size}")

s2_in = Image.new("RGB", (w * 2, h), (255, 255, 255))
s2_in.paste(p[4], (0, 0))
s2_in.paste(p[5], (w, 0))
s2_in_path = os.path.join(WORKING_DIR, "citadel_chronicle_issue04_a3_sheet2_inside_p4_p5_centerfold_600dpi.jpg")
s2_in.save(s2_in_path, quality=95)
print(f"  • Saved A3 Sheet 2 Inside Centerfold (P4+P5): {s2_in.size}")

# Copy all outputs to Downloads and blockcandchain
all_output_names = [
    "citadel_chronicle_issue04.pdf",
    "issue-04.html",
    "citadel_chronicle_issue04_a3_sheet1_outside_p8_p1_600dpi.jpg",
    "citadel_chronicle_issue04_a3_sheet1_inside_p2_p7_600dpi.jpg",
    "citadel_chronicle_issue04_a3_sheet2_outside_p6_p3_600dpi.jpg",
    "citadel_chronicle_issue04_a3_sheet2_inside_p4_p5_centerfold_600dpi.jpg"
]
for i in range(1, 9):
    all_output_names.append(f"citadel_chronicle_issue04_page{i}_600dpi.jpg")
    all_output_names.append(f"citadel_chronicle_issue04_page{i}_social.jpg")

print("\nSynchronizing all assets to ~/Downloads/ and ~/blockcandchain/...")
for fname in all_output_names:
    src_f = os.path.join(WORKING_DIR, fname)
    if os.path.exists(src_f):
        shutil.copy2(src_f, os.path.join(DOWNLOADS_DIR, fname))
        shutil.copy2(src_f, os.path.join(BLOCKCANDCHAIN_DIR, fname))

print("All 600 DPI pages, A3 imposition sheets, and PDFs synchronized!")
print("Issue 04 Production Complete!")
