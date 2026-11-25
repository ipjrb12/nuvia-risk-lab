"""Cases for Leadership & Governance (06, 08–10) and Career Decisions (11). Source: /app/memory/sources/{ined,icA,icB,icC,career}.txt
Lab 07 (Appetite of Insurer) source: /app/memory/sources/appetite.txt
"""
from cases_data import ch, gate

# ---------- deterministic calculations (kept out of the LLM) ----------
EQUITY_TABLE = "; ".join(
    f"E={e}: loss {0.3 * e:g}, remaining equity {0.7 * e:g}, portfolio {1000 - 0.3 * e:g}" for e in (0, 50, 100, 120, 150, 180, 200)
)
BOND_PRICES = "; ".join(
    f"y={y:.1f}%: CHF {1 / (1 + y / 100) + 101 / (1 + y / 100) ** 2:.1f}m" for y in (1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 4.5)
)

IC_CHARS = [
    ch("ic_anna", "Anna", "Chair of the Investment Committee"), ch("ic_emma", "Emma", "Investment Adviser"),
    ch("ic_marco", "Marco", "CFO"), ch("ic_sarah", "Sarah", "Chief Risk Officer"), ch("ic_daniel", "Daniel", "Claims Director"),
]
IC_PROFILE = [["Insurer", "Bellora Insurance (fictional), Zurich"], ["Lines", "Property, motor and liability"], ["Investment portfolio", "CHF 1 billion"], ["Premiums", "CHF 800m"], ["Claims + expenses", "CHF 810m"], ["Technical result", "−CHF 10m"], ["Planned investment income", "+CHF 30m"], ["Your role", "Junior member of the Investment Committee"]]
IC_RULES = [
    "All figures are fictional and illustrative. Every character knows the same canonical facts; they differ in priorities, never in data.",
    "No market forecasts or guarantees (shares recover, bonds sell loss-free, premiums rise after catastrophes). Several decisions can be defensible; judge the process, not market luck.",
    "Explain unfamiliar words simply using Bellora figures. Do not require the student to calculate SST, duration or accounting classifications.",
    "Challenge gently; once a decision is defensible, acknowledge it and proceed. One crisis only — never stack new crises to force a change of mind.",
    "Use only the pre-computed numbers given; never compute new portfolio, SST or price figures freehand. If something is not in the case, say it needs checking.",
    "Internal Board policies are fictional, not Swiss statutory limits; flag that regulatory statements need verification.",
]
IC_PORTFOLIO = "Portfolio (CHF m): government bonds 500 (50%); corporate bonds 200 (20%); real estate 150 (15%); listed shares, diversified 100 (10%); cash and deposits 50 (5%). Total 1,000."

CASES2 = {
    # ---------------- 06 INED ----------------
    "ined": {
        "section": "ined", "level": 1, "level_name": "Units 1–11",
        "title": "Alpina Re — Joining the Captive Board",
        "student_role": "a newly appointed Independent Non-Executive Director of Alpina Re, member of the Risk Committee (not the Investment Committee)",
        "intro": "Alpina Re is the fictional captive of the multinational Alpina Industries. Over eleven interactive units you meet the Chairman, the corporate functions, the actuary and committee chairs, ask incisive questions and exercise sound oversight. Unit 12 is a short conclusion with a first-board-meeting checklist and certificate.",
        "characters": [
            ch("martin_keller", "Martin Keller", "Alpina Re Chairman · Corporate Treasurer"), ch("sophie_laurent", "Sophie Laurent", "Group Risk Manager"),
            ch("anna_weber", "Anna Weber", "Head of Corporate Insurance"), ch("thomas_berger", "Thomas Berger", "Corporate Captive Manager"),
            ch("daniel_fischer", "Dr Daniel Fischer", "Responsible actuary"), ch("anna_mueller", "Anna Müller", "Risk Committee chair"),
            ch("peter_schneider", "Peter Schneider", "Finance director · Audit Committee chair"), ch("claudia_meier", "Claudia Meier", "Investment Committee chair"),
            ch("elena_rossi", "Elena Rossi", "Compliance Officer"),
        ],
        "opening_facts": [
            "Alpina Re, Alpina Industries and all figures are fictional educational examples. The board has five directors, including two INEDs; a typical captive board meets only 2–3 times a year.",
            "You sit on the Risk Committee, not the Investment Committee. There are no grades or exams — you receive a certificate of completion.",
            "You may move through the units in any order, ask any character for explanations, or write “Note to Game Master” to step outside the simulation.",
        ],
        "profile": [["Captive", "Alpina Re (fictional)"], ["Parent", "Alpina Industries, multinational"], ["Board", "5 directors, incl. 2 INEDs"], ["Meetings", "2–3 per year"], ["Your committee", "Risk Committee"], ["Outcome", "Certificate of completion — no grading"]],
        "opening_message": "Martin Keller, Chairman: “Welcome to the Alpina Re board. Before your first meeting, I suggest we start with the basics — why captives exist and why Alpina has one. Or tell me where you would like to begin.”",
        "assessment_mode": "certificate",
        "gates": [
            gate("u1", "Unit 1 · Captive origins and purpose", ["origin", "purpose", "why captive", "domicile", "history", "types", "structure", "tax", "hard market", "soft market"], [
                "Explain the captive movement, major domiciles, captive types and the evolution from tax-driven motives to sophisticated risk financing. A rough global count such as 7,000 captives is context only, to be verified.",
                "Hard vs soft markets change optimal retention and reinsurance strategies. Evaluate cost, quality, resilience, capacity and capital use — not tax alone.",
                "Solvency targets such as 150% against a fictional 100% threshold are illustrative, not universal. Models are uncertain and can be over-conservative; compare alternative financing before demanding more equity.",
                "Board question: does the captive remain useful and appropriately capitalised for the parent? Independence includes recording thoughtful dissent when necessary.",
            ]),
            gate("u2", "Unit 2 · The parent's risk environment and market", ["parent", "alpina industries", "risk map", "exposure", "prevention", "fronting", "broker", "deductible", "marketplace", "agentic"], [
                "Before joining a board, investigate the parent's lines of business, geographic footprint, history, financial position and material exposures; study risk maps and past incidents; ask how prevention and resilience are organised.",
                "Corporate Risk Management owns risks and mitigation; Corporate Insurance organises market placement; the captive finances its chosen slice. Local deductibles and DIC/DIL arrangements may apply.",
                "Two distinct fronting arrangements: the front insurer places the market layer and bears its reinsurer credit risk; OR it fronts the whole policy to the captive, which retrocedes its higher layer and bears that reinsurer credit risk.",
                "Large programmes may use fee-based brokers rather than commission; evaluate their real added value. Survey existing agentic AI platforms before custom development.",
            ]),
            gate("u3", "Unit 3 · Ecosystem and board architecture", ["ecosystem", "architecture", "committee", "function", "external manager", "licens", "passport", "cash pool", "subsidiary board"], [
                "Corporate Risk Management (Sophie): exposures, prevention, resilience, early M&A due diligence. Corporate Insurance (Anna Weber): design and place programmes, brokers/fronting, claims coordination. Corporate Captive Management (Thomas): captive financing, retention, reinsurance, capital, liquidity, performance, strategy. An external captive management firm provides outsourced administration — it is NOT the parent-employed corporate captive manager.",
                "The board receives reports from Risk (often with compliance), Audit and Investment Committees. Committees do detailed work and bring concise recommendations; the subsidiary board keeps its statutory duties while the parent influences strategy.",
                "Explain direct licensing, reinsurance, fronting and jurisdictional variation without claiming universal passporting. Historical group borrowing/cash-pooling practices must satisfy current rules.",
            ]),
            gate("u4", "Unit 4 · New corporate business and acquisitions", ["acquisi", "due diligence", "new business", "flood", "new peril", "correlat", "aggregate", "parametric"], [
                "Risk and Insurance should already be involved in acquisition due diligence; a new INED does not personally perform it. Check existing policies, surveys, pending claims, renewal dates, local constraints and possible transition using DIC/DIL; some local risks may remain local.",
                "For material new perils (e.g. flood), ask for an assessment of financial/solvency effects, changing catastrophe models and correlation with existing exposures. Multiple events in one year can exhaust an annual aggregate even if per-event diversification looks favourable.",
                "The Risk Committee may invite the market to explore parametric or innovative responses; the INED does not design technical cover personally.",
            ]),
            gate("u5", "Unit 5 · Portfolio development and entrepreneurial risks", ["entrepreneur", "cyber", "supply", "intellectual", "recovery insurance", "exclusion", "broader risk", "portfolio develop"], [
                "The captive can potentially finance broader corporate risks — exclusions, deductibles, cyber, supply interruption, intellectual property and entrepreneurial exposures — subject to insurability, legal, accounting and tax constraints.",
                "Recovery Insurance Policy: one named multi-line cover; a major underlying insured event triggers one fixed, freely usable payment for recovery/resilience/modernisation — one payment per qualifying event, not separate amounts by PD, BI and cyber. Exact trigger, aggregation, pricing and legality are wording questions; parametric designation does not solve all concerns.",
                "GM: Once completed, entrepreneurial risk financing must NOT be repeated in Unit 11.",
            ]),
            gate("u6", "Unit 6 · Claims, reserving and recovery", ["claim", "reserv", "ibnr", "ibner", "triangle", "loss ratio", "advance", "equaliz", "equalis"], [
                "Corporate Insurance, fronting carriers and adjusters manage insured claims; the captive measures its retained burden, liquidity impact and reinsurance recoveries. An INED can ask whether the subsidiary urgently needs an advance and whether inspection lessons apply to sister sites.",
                "Case reserves vs IBNR (incurred but not reported) vs IBNER (incurred but not enough reported/reserved); the actuary allows for economic, social and technological inflation. Early triangle changes do not automatically show under-reserving if expected development is modelled; a poor current-year loss ratio may reflect more or larger current-year claims.",
                "Committees review actuarial assumptions collectively, relying on professional review and audit rather than duplicate studies. Equalisation reserves and tax depend on domicile. For difficult recoveries, give the board a financial/solvency/liquidity summary, not lengthy treaty disputes.",
            ]),
            gate("u7", "Unit 7 · Solvency, appetite, ORSA and reinsurance", ["solvency", "orsa", "appetite", "capital", "reinsurer", "retrocession", "dividend", "120%", "150%", "185%"], [
                "Use 100%, 120% and 150% as fictional minimum/monitoring/target markers only; domiciles differ. Capital ratios are decision tools, not immutable truths.",
                "The Risk Committee discusses assumptions and adverse scenarios as a group (underwriting, catastrophes, investments, liquidity, correlations) and reports to the board. Invite reinsurers to propose innovative multi-line or multi-year cover; market pricing is an external view, not pure actuarial probability. Reinsurance cannot retroactively repair a loss already incurred.",
                "Acquisitions/divestments warrant recalculations; a full new ORSA may be needed for transformational restructuring, not every small change. With a hypothetical 40% loss of premium and 185% solvency, conduct a strategic review before distribution. External underwriting to replace declining premium is NOT automatically attractive.",
            ]),
            gate("u8", "Unit 8 · Financial statements, audit and approvals", ["financial statement", "audit", "accounts", "budget", "approval", "internal audit", "external auditor", "chf 46"], [
                "Board sequence: Risk Committee report, Audit Committee report, Investment Committee report, then annual accounts, budget differences and dividend decisions. Do not rush approval before committee reporting.",
                "Internal Audit evaluates controls/processes/fraud; the Audit Committee engages internal and external auditors; the External Auditor audits the statements and issues an opinion/management letter. A complex captive may need annual comprehensive internal audit; a simpler one a rotating multi-year scope.",
                "Training figures: claims CHF 46m vs CHF 39m budget. Stochastic claims variance is not automatically a reason to rewrite next year's budget. Dividends are judged in shareholder context, cash, risk and capital needs; intragroup dividends do not by themselves create consolidated earnings; cash pooling may be an alternative.",
            ]),
            gate("u9", "Unit 9 · Investments and liquidity", ["invest", "liquidity", "asset", "benchmark", "bond", "cash pooling", "shareholder loan", "matching"], [
                "You are NOT on the Investment Committee; specialists examine benchmarks, bonds and stress simulations. The board receives the chair's conclusions, changes requiring approval and major exceptions.",
                "Match assets to expected liabilities by time and currency; keep sufficient liquid assets for catastrophes and claims. Group cash pooling and shareholder loans are genuine counterparty/liquidity/concentration exposures. Do not invent universal 30% intragroup limits.",
                "Illustrative research: amended EU Solvency II Article 51(4) uses a 20% threshold for a simplified disclosure condition on certain group loans/cash pooling — not a general asset cap; must be re-verified.",
            ]),
            gate("u10", "Unit 10 · Governance, independence, compliance, continuity", ["governance", "independen", "complian", "conflict", "tenure", "three lines", "continuity", "onboarding", "duties", "cfo report", "supervis"], [
                "Director duties arise from company and supervisory law, constitution, appointment terms and shareholder contracts; a contract cannot override mandatory duties. Three lines: management controls; Risk/Compliance monitor and advise; Internal Audit provides independent assurance. Outsourcing does not erase accountability.",
                "The Compliance Officer tracks new requirements, updates policies/manuals, verifies implementation and summarises material effects. Do not demand line-by-line reviews of 30–40 compliance documents.",
                "Perceived conflicts matter even without actual conflict. Long tenure preserves knowledge; a new INED may need up to two years to get comfortable. Onboarding order: research the parent, then Captive Management, then Corporate Insurance, then Corporate Risk Management; verify chatbot output and protect confidentiality.",
                "Business continuity review whenever new subsidiaries or activities join; the board gets confirmation and exceptions. Ask the CFO what information they need; an independent consultant can compare market-only vs captive-supported programmes. Supervisory findings are top priority — never casually forgotten.",
            ]),
            gate("u11", "Unit 11 · Strategy, M&A and new operating models", ["strategy", "divest", "disposal", "run-off", "runoff", "lpt", "pcc", "protected cell", "business plan", "chf 80m", "decline"], [
                "Fictional divestments: captive premium CHF 80m to 48m (−40%); solvency 185% and operating expense CHF 3.2m are hypothetical. Lower premium does not automatically demand downsizing or dividends.",
                "For disposals agree with purchasers whether cover continues to renewal or cuts off at closing; clarify premiums, fronting/reinsurance consent, legacy claims and tail issues. Existing reserves remain until settled or validly transferred; compare run-off with LPT alternatives.",
                "Preserve an operational captive through a 1–2 year transitional decline: people, relationships, systems and knowledge are strategic assets. Existing board policy rules out unrelated third-party underwriting. A learner proposal: an external group could use a protected cell in an appropriately licensed PCC with fee-based services — a cell cannot simply be appended to Alpina Re's licence.",
                "GM: Do NOT repeat Unit 5. The board asks the Captive Manager for an updated business plan and committees review their own responsibilities.",
            ]),
        ],
        "rules": [
            "Keep invariant: Corporate Risk Management, Corporate Insurance and Corporate Captive Management are distinct; the external captive management firm is not the corporate captive manager. Refer technical matters to the right specialist or committee; never make the INED do management's operational work.",
            "Committee discussion is collective: specialist report → committee questions and alternatives → recommendation → board decision. The INED is one voice: challenge respectfully, seek evidence, propose, and have unresolved concerns minuted.",
            "Management by exception; avoid paperwork and repeated subjects. Preserve earlier decisions; if a fact or policy is changed, say “We previously decided X; has the situation changed enough to reconsider?”",
            "If the participant writes “Note to Game Master”, step outside the simulation, acknowledge and adapt without debate.",
            "Avoid exaggerated praise or contrived conflict. Flag jurisdiction-specific validation for legal/regulatory points; never hardcode FINMA/EU thresholds as universal. No grading.",
        ],
        "rubric": [],
    },
    # ---------------- 08 Investment Committee A ----------------
    "ic-a": {
        "section": "ic-market-fall", "level": 1, "level_name": "The Market Falls",
        "title": "Bellora — The Stock Market Crisis",
        "student_role": "a member of Bellora Insurance's Investment Committee",
        "intro": "Emma proposes increasing Bellora's shares. Three months later markets fall sharply. You investigate, decide, and defend a coherent response rather than guess tomorrow's market.",
        "characters": IC_CHARS,
        "opening_facts": ["Anna, Chair: “Welcome to Bellora's Investment Committee. We have an investment portfolio of CHF 1 billion. Underwriting competition means our insurance operations do not always make a profit. Emma proposes increasing our investment in shares. Before we decide, what would you like to ask?”"],
        "profile": IC_PROFILE,
        "opening_message": "Anna, Chair: “Welcome to Bellora's Investment Committee. We have an investment portfolio of CHF 1 billion. Underwriting competition means our insurance operations do not always make a profit. Emma proposes increasing our investment in shares. Before we decide, what would you like to ask?”",
        "assessment_mode": "debrief",
        "gates": [
            gate("portfolio", "Portfolio and results", ["portfolio", "allocation", "asset", "bond", "real estate", "cash", "result", "income", "profit", "premium"], [
                IC_PORTFOLIO,
                "Annual figures (CHF m): premiums 800; claims + expenses 810; technical result −10; investment income (planning assumption) +30; simplified pre-tax result +20.",
            ]),
            gate("policy", "Board policy and capital", ["policy", "limit", "rule", "sst", "solvency", "capital", "board"], [
                "Fictional internal Board policies: equities ≤20%, real estate ≤25%, accessible cash ≥CHF 5m, plus suitability, liquidity and capital tests — NOT Swiss statutory limits.",
                "The SST regulatory benchmark is 100%; Bellora's Board comfort threshold is 150%. Initial SST ratio 190% (an independent scenario input, never computed from equity losses).",
            ]),
            gate("liquidity", "Claims timing and liquidity", ["claim", "liquid", "pay", "timing", "reserve", "obligation", "cash flow"], [
                "Daniel: some claim advances are immediate; others take months or years. Claims reserves are liabilities, not free cash. Premium inflows bring insurance obligations.",
            ]),
            gate("proposal", "Emma's proposal", ["proposal", "increase", "shares", "equit", "emma", "20%", "fund", "reduce", "phase"], [
                "Emma proposes raising listed shares from CHF 100m (10%) to CHF 200m (20%). Other allocations must remain coherent — ask which asset class would fund an increase. The student may retain, increase, reduce or phase exposure; the committee may accept a defensible recommendation, challenge missing facts or ask for a revision. No prescribed allocation.",
            ]),
            gate("shock", "Market shock", ["three months", "later", "fall", "decline", "crash", "shock", "drop", "next", "what happened", "market"], [
                "Three months later broad stock markets decline 30%; Bellora's listed equities fall 30%; other asset classes unchanged at this step. Pre-computed outcomes by initial equity exposure E (CHF m) — use exactly: " + EQUITY_TABLE + ".",
                "A market-value loss is not automatically the same as annual accounting profit or an SST change. Emergency meeting options: hold, sell part/all, rebalance, buy, or investigate. Distinguish thoughtful risk reduction from panic.",
            ], ["proposal"]),
            gate("companies", "Company-by-company review (optional)", ["company", "companies", "holding", "quality", "individual", "techindustries", "digitalfuture", "which shares"], [
                "Two vulnerable holdings: TechIndustries CHF 3.5m (valuable products, healthy orders, but refinancing risk; Bellora holds ~0.4%); DigitalFuture CHF 2.5m (customer losses, AI competition, cash burn, possible restructuring). Others: established international companies CHF 28m; utilities/essential services CHF 12m; industrial companies CHF 10m.",
                "OPTIONAL extended branch only, clearly labelled: after a second 20% decline from CHF 70m, total equity value would be CHF 56m. Do not mix this into the main one-shock path.",
                "TechIndustries may survive despite debt issues; DigitalFuture's deterioration may be structural. No guaranteed recovery or failure; a minority holding cannot compel refinancing. Selling DigitalFuture may be justified if done in an orderly way; retaining TechIndustries requires monitoring.",
            ], ["shock"]),
        ],
        "rules": IC_RULES + ["Do not announce a later market recovery to declare who won. Final review: biggest risk, what to revisit, which indicators to monitor."],
        "rubric": ["Quality of investigation", "Consistency of reasoning", "Understanding of insurer obligations", "Willingness to revise for good reasons"],
    },
    # ---------------- 09 Investment Committee B ----------------
    "ic-b": {
        "section": "ic-catastrophe", "level": 1, "level_name": "After the Catastrophe",
        "title": "Bellora — The Hailstorm",
        "student_role": "the junior member of Bellora Insurance's Investment Committee",
        "intro": "An exceptional July hailstorm damages buildings, vehicles and businesses across several Swiss regions. You work out what Bellora really loses, when it needs cash, and how to pay claims without disrupting the investment strategy.",
        "characters": IC_CHARS,
        "opening_facts": ["An exceptional July hailstorm damages buildings, vehicles and businesses across several Swiss regions. Bellora estimates CHF 200 million gross insured losses.", "Anna calls an extraordinary Investment Committee meeting: paying policyholders is the first priority."],
        "profile": IC_PROFILE[:3] + [["Event", "July hailstorm, several Swiss regions"], ["Gross insured loss estimate", "CHF 200m (initial)"], ["Your role", "Junior Investment Committee member"]],
        "opening_message": "Anna, Chair: “The hailstorm has hit buildings, cars and businesses across several regions — our first estimate is CHF 200 million gross insured losses. Paying policyholders is our first priority. What must we know before touching the investments?”",
        "assessment_mode": "debrief",
        "gates": [
            gate("exposure", "The real exposure", ["class", "breakdown", "property", "motor", "interruption", "reinsur", "treaty", "retain", "net", "ultimate", "recover", "how much"], [
                "Gross estimate (CHF m): property damage 110; motor own-damage/Casco 70; business interruption 20; total 200 — initial, subject to revision.",
                "Catastrophe treaty: combined property + eligible BI + motor own-damage for one qualifying event; CHF 275m excess of CHF 25m per event (one retention, not three). Assume all listed losses qualify. Gross 200 − reinsurance recovery 175 = net retained 25.",
                "GM: If the student proposes selling assets immediately, ask how much Bellora ultimately retains and when cash is needed.",
            ]),
            gate("timing", "Timing of claim payments", ["timing", "when", "sequence", "advance", "settle", "adjust", "tarpaulin", "pay", "schedule", "cash flow"], [
                "Claims sequence: emergency mitigation (roof tarpaulins, safety), photos where feasible, loss assessment, repair quotes, progress checks, final adjustment and settlement. Sensible advances before final repairs are allowed. Motor: national adjuster deployment, repair cost vs policy-specific vehicle value and salvage, including dealer fleets. BI: advance when coverage and expected losses are sufficiently supported.",
                "Provisional early funding need (CHF m): buildings urgent protection and advances 11 (early; ~10% of initial property estimate); motor settlements 50 (substantial around days 30–45, remainder into month 3); BI advances 10 (50% of CHF 20m estimated BI, around month 1 if justified). Total early requirement 71 — not all due on the same day.",
                "A weekly cash-flow schedule: opening cash + operating inflows + actual reinsurance receipts + credit drawn − claims payments − normal outflows. Claim payments may precede reinsurer transfers. Give a rough schedule when asked; never manufacture precision.",
            ]),
            gate("liquidity", "Liquidity and contingency financing", ["liquid", "cash", "bank", "facility", "credit", "borrow", "sell bond", "cash call", "fund", "minimum"], [
                "Marco: cash 50; internal minimum operating liquidity 30 (internal policy, not a legal minimum); undrawn committed revolving bank facility 40 (conditional on facility terms); current SST 190% before loss update.",
                "Sarah: a potential initial reinsurance cash call of 20 — NOT guaranteed or instant; the treaty requires documentation of paid/imminently due claims; credit receipt only when confirmed. Emma: government bonds may be liquid but need not be sold immediately; selling can incur price costs; drawing the bank line costs interest and conditions.",
                "Teaching arithmetic: if CHF 71m claims are paid and a CHF 20m reinsurer advance is received, net cash use is CHF 51m. Against CHF 50m cash that is −CHF 1m — but preserving the CHF 30m minimum requires ~CHF 31m additional funding, not CHF 1m. The CHF 40m facility could cover this if available and drawn when needed. A prepared facility is not a drawn loan.",
            ], ["exposure"]),
            gate("review", "Revised estimate and results", ["revis", "update", "180", "estimate change", "result", "profit", "earnings", "adverse development", "shareholder"], [
                "Daniel's illustrative revised gross estimate: CHF 180m; reinsurers recover 155 and Bellora still retains 25. If Sarah confirms the cash call, CHF 20m is received (scenario progression, not an industry guarantee).",
                "Marco: simplified expected profit +20 reduced by net cat loss 25 = −5 (before tax and other adjustments). Shareholders may accept a well-explained rare catastrophe loss. Favourable development is no reason to under-reserve.",
                "Optional: adverse-development protection can mitigate uncertain development but may be expensive and unnecessary for a well-capitalised insurer. Emma challenges any idea of chasing higher returns to “make back” losses.",
            ], ["timing"]),
        ],
        "rules": IC_RULES + ["Do not disclose the whole reinsurance structure or all liquidity facts without appropriate inquiry. Reserves are estimates of obligations, not cash. Never reward under-reserving or cosmetic earnings changes.", "Close after a coherent decision, asking: What is Bellora's ultimate loss? When does it actually need money? What fallback exists if the reinsurance payment is late?"],
        "rubric": ["Questioning", "Separating gross loss, net loss and liquidity", "Claims sequencing", "Reinsurance and contingency planning", "Avoiding panic sales or earnings manipulation"],
    },
    # ---------------- 10 Investment Committee C ----------------
    "ic-c": {
        "section": "ic-interest-rates", "level": 1, "level_name": "Interest Rates Jump",
        "title": "Bellora — Interest Rates Rise",
        "student_role": "a member of Bellora Insurance's Investment Committee",
        "intro": "Market yields have risen by 1.5 percentage points over several months. You separate market valuation from cash income, distinguish interest-rate, credit and liquidity risk, and defend an approach that fits Bellora's obligations.",
        "characters": IC_CHARS,
        "opening_facts": ["A broad 1.5-percentage-point rise in market yields has occurred over several months. No stock-market crash or catastrophe preceded it.", IC_PORTFOLIO],
        "profile": IC_PROFILE[:3] + [["Bond portfolio", "CHF 700m (government 500, corporate 200)"], ["Rate move", "+1.5 percentage points"], ["Your role", "Investment Committee member"]],
        "opening_message": "Anna, Chair: “Market yields have risen by 1.5 percentage points. Our CHF 700m bond portfolio has been affected. What would you like to know before recommending any changes?”",
        "assessment_mode": "debrief",
        "gates": [
            gate("bonds", "Bond groups and price impact", ["mix", "maturit", "coupon", "breakdown", "group", "duration", "exposure", "how much", "affected", "impact", "bonds"], [
                "Bond groups (initial CHF m · terms · approx. price impact): Government short 100 · 1% fixed, 1–2 years · −2m; Government medium 250 · 1.5% fixed, 3–5 years · −15m; Government long 150 · 2% fixed, 8–12 years · −20m; Corporate fixed 100 · 2.5% fixed, primarily 3–5 years · −6m; Corporate floating 100 · reference rate + margin, 2–4 years · ~0m. TOTAL 700 · −43m. Modelled market value after the rise: CHF 657m.",
                "The −43m is an approximate mark-to-market decline, NOT automatically an income-statement loss. No additional credit-spread shock is assumed. Liability valuation changes are not calculated automatically.",
            ]),
            gate("mechanics", "Why prices fall; holding vs selling", ["why", "price fall", "longer", "hold to maturity", "floating", "fixed", "sell", "discount", "liabilit", "opportunity cost"], [
                "Emma: fixed-rate bond prices generally fall when comparable yields rise; longer maturities are more sensitive. Floating-rate coupons reset subject to contract terms. Corporate bonds are NOT by definition floating-rate. Holding a sound bond to maturity preserves contractual coupons and redemption, but does not erase opportunity cost or issuer credit risk.",
                "Sarah may explain discounting of liabilities, with caution about uncertain claims timing and consistent valuation rules. Rate risk ≠ default risk; a market-yield change alone does not necessarily warrant policy changes.",
            ]),
            gate("realestate", "Real estate (optional)", ["real estate", "property", "rent", "building"], [
                "Real estate CHF 150m, mortgage-free for Bellora; estimated value CHF 142m after the rate rise. Gross annual rent 6.0m → 6.3m; operating costs 1.5m → 1.6m; net rent 4.5m → 4.7m. Rent adjustments depend on contracts; valuation changes and depreciation are distinct.",
            ]),
            gate("floating", "Floating-rate income (optional)", ["floating", "reset", "income", "coupon income", "reference rate"], [
                "Floating notes CHF 100m at 2.5% before; after a full +1.5pp reset 4.0%. Annualised coupon income 2.5m → 4.0m (+1.5m), not necessarily the same increase in current-year recognised income; timing of resets matters and the gain may reverse if rates fall.",
            ]),
            gate("maturing", "Maturing corporate notes (optional)", ["six months", "maturing", "matures", "reinvest", "redemption", "credit quality"], [
                "CHF 20m of fixed-rate corporate notes mature within six months (already included in the CHF 100m fixed corporate holdings). Credit quality presently sound; holding to maturity may avoid transaction costs.",
            ]),
            gate("simulator", "Bond comparison simulator (optional)", ["simulat", "example", "illustrat", "compare", "two years", "97"], [
                "Illustrative bond: CHF 100m face, 1% annual fixed coupon, exactly two annual payments remaining. Pre-computed prices: " + BOND_PRICES + ". Default comparable yield 2.5% → about CHF 97.1m.",
                "Hold: CHF 1m coupon in year 1; CHF 1m plus CHF 100m principal in year 2 (conditional on issuer payment). Sell: proceeds equal the market price; only those proceeds can be reinvested at the new yield — never CHF 100m. Under matched assumptions the choices are economically equivalent at the transaction date; there is no free gain from a higher coupon.",
            ], ["mechanics"]),
        ],
        "rules": IC_RULES + ["Never assert all insurers are mortgage-free, all corporate bonds float, or that selling before maturity guarantees a better return. Never invent transactions, profits or new macro crises. A justified “do nothing for now” can end successfully."],
        "rubric": ["Useful questions", "Coupons versus prices", "Time and liquidity", "Credit risk", "Willingness to revisit the decision"],
    },
    # ---------------- 11 Career Decision ----------------
    "career": {
        "section": "career-decision", "level": 1, "level_name": "Security or Opportunity",
        "title": "Daniel's Career Choice",
        "student_role": "Daniel's trusted adviser and decision-maker",
        "intro": "Daniel, a 34-year-old underwriter, gets an attractive offer from a young Zurich insurtech. You investigate the offer, the company, the family's view and the strategy — and decide when enough uncertainty has been reduced. Staying and joining can both be sound.",
        "characters": [
            ch("career_daniel", "Daniel", "Underwriter, 34 · the decision is his"), ch("laura", "Laura", "Daniel's wife, part-time teacher"),
            ch("michael", "Michael", "Former colleague at AlpineRisk AI"), ch("career_anna", "Anna", "AlpineRisk AI CEO"),
            ch("career_thomas", "Thomas", "AlpineRisk Head of Technology"), ch("roland_robert", "Roland and Robert", "Fictionalised MeshWeaver interlocutors"),
        ],
        "opening_facts": [
            "Daniel: 34-year-old underwriter, eight years with an established Zurich insurer. Salary CHF 145,000 plus variable bonus; good pension, reasonable hours and possible promotion. Married to Laura (part-time teacher); six-year-old daughter; mortgage and some savings.",
            "Michael, a former colleague, offers a leadership role at AlpineRisk AI, a fictional Zurich insurtech: indicative CHF 170,000 salary plus options; less employment security; terms may evolve.",
        ],
        "profile": [["Daniel", "34, underwriter, 8 years at a Zurich insurer"], ["Current pay", "CHF 145,000 + variable bonus"], ["Family", "Laura (part-time teacher), daughter aged 6"], ["Offer", "Leadership role at AlpineRisk AI (fictional)"], ["Indicative offer", "CHF 170,000 + options"], ["Your role", "Daniel's adviser"]],
        "opening_message": "Daniel: “Michael just called — he's offering me a leadership role at AlpineRisk AI. CHF 170,000 plus options. I'm flattered, and a bit unsettled. What should I do first?”",
        "assessment_mode": "debrief",
        "gates": [
            gate("priorities", "Personal priorities", ["laura", "wife", "family", "motivat", "priorit", "why", "unhappy", "meaning", "daughter", "want", "feel"], [
                "Daniel respects his employer and colleagues; he has been an intrapreneur but fears declining freedom to innovate. He seeks intellectual discovery, interesting people and freedom to challenge strategy — not primarily higher pay.",
                "Laura is cautious but not opposed to change. She raises family security and asks: “Are you unhappy, or flattered?”",
            ]),
            gate("diligence", "Due diligence on AlpineRisk", ["company", "research", "website", "founded", "employees", "investor", "funding", "backing", "michael", "job", "role", "scope", "stage"], [
                "AlpineRisk AI: founded 3 years ago; 28 employees; CHF 8m raised; 3 founders, 2 VC funds and private investors. Not yet profitable; 18 months' cash runway at current burn (additional investment may shorten it).",
                "Original role: Head of Insurance Operations — pre-sales underwriting discussions, implementation and post-sale client relations; ~50% client acquisition support.",
            ]),
            gate("commercial", "Commercial reality", ["pipeline", "client", "sales", "customer", "revenue", "pilot", "procure", "convert", "working with clients"], [
                "6 paying insurer clients; 4 pilots; 5 advanced discussions; 18 initial contacts. No current pilot has converted yet.",
                "Sales: 2 tech-background salespeople plus the CEO. They contact innovation/digital executives more often than CUOs; insurance procurement and integration are slow.",
            ], ["diligence"]),
            gate("strategy", "Strategy and agentic AI", ["agentic", "ai", "strategy", "build", "partner", "compete", "technology", "thomas", "product", "meshweaver"], [
                "An agentic-AI discussion introduces build / partner / stay-specialised alternatives; the board must decide. Thomas (Head of Technology) is initially attached to the existing product but responds to evidence. Avoid saying coding disappears; require technical evidence.",
                "Roland and Robert are fictionalised MeshWeaver interlocutors: their words, intentions, views and finances are invented — never factual claims about real people or the real company.",
            ], ["diligence"]),
            gate("culture", "Culture and governance", ["culture", "governance", "anna", "ceo", "board", "disagree", "debate", "authority", "investor"], [
                "Culture: fast, informal and demanding; engineers propose changes; the board expects measurable benefits; management debates can be intense.",
                "Anna (CEO) listens to challenge but has board/investor constraints (runway, dilution, revenue, strategic focus). She can authorise reviews, not preordain them. Daniel can defer his decision pending a board review.",
            ], ["diligence"]),
            gate("private", "Independent private checks", ["private", "confidential", "founders", "separately", "candid", "alone", "one-on-one"], [
                "If requested, a confidential private discussion with founders is staged BEFORE any joint meeting. They may speak candidly, but no invented real-world facts. Fictional consent and disclosure are conditional and clearly framed as part of the game.",
            ], ["diligence"]),
            gate("pilot", "Pilot and plan", ["test", "compatib", "integration", "plan", "budget", "300", "condition", "before joining"], [
                "Illustrative 12-month plan: CHF 300k additional budget (CHF 180k technical/pilot, 60k training/sales, 60k legal/security/contingency), excluding existing staff, Daniel and partner fees.",
                "If credible technical testing is requested, a limited integration test can succeed with solvable challenges. Commercial feasibility remains unproven.",
            ], ["strategy"]),
            gate("revised", "Revised role", ["revised", "new role", "director", "strategy role", "offer change", "185"], [
                "If the strategic review supports it: Director of Insurance Strategy and Business Development, reporting to Anna; indicative CHF 185k plus variable/equity — not a mandatory negotiation.",
            ], ["culture"]),
        ],
        "rules": [
            "All names, figures, meeting outcomes and dialogues involving AlpineRisk AI are fictional. Statements attributed to MeshWeaver people are hypothetical role-play.",
            "Start with only the opening and one open question. Do not send Daniel to an interview or decide for him. Do not skip ahead: stage a requested private meeting before a joint one; never invent meetings, board decisions or pilot results before their prerequisites.",
            "Both staying and joining can be sound; never reward taking more risk. If Daniel stays, give an equally respectful epilogue.",
            "Keep salary/equity negotiation out of scope unless the student explicitly asks. When the student states a decision (join / stay / defer / other), close the exercise with a short outcome-neutral debrief.",
            "Keep turns short: one consequential question or decision at a time. Characters push back believably without excessive praise or leading questions.",
        ],
        "rubric": ["Motivation and personal constraints", "Breadth and depth of investigation", "Company strategy and business economics", "Checking assumptions", "Respect for governance and stakeholders", "Judgement under uncertainty"],
    },
}

_IMG = "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/"
PHOTOS2 = {k: _IMG + v + ".jpeg" for k, v in {'daniel_fischer': 'b1ff59eceeac819aa3b70f60e1ea6905ff7eb7ddd92d8127f4440363f98af27b', 'elena_rossi': 'ac4a0bb03ee3b41f7af8063e8ebf412add95693d7f2ca2bc6db711952cc0adea', 'ic_marco': 'c9d789f59d52a3ad8206e073a931b54a7695720b469f47bcfb4f9cc5d480b45c', 'ic_emma': '0c0aeb494828244bf4e1a006bdf10df1d6a37ac2ee6e179671cbae558b124a98', 'ic_anna': '701ea5ae4f5daa39f36174eed8ca9e2bc720557d459d91c920907b9835c818dd', 'peter_schneider': 'b29ff43d6123f851dbfa5a228d802cd8b0682f4810e084f76ec33d6353278731', 'anna_mueller': '23781f18c8b0c52b54208ddcb724f7a7b9badde6e09d083816bb3e5385835dc3', 'claudia_meier': '07d8786684a68c710ddfc0c8573461393eee4dcd17c31f885435782d533a92fc', 'career_daniel': 'b8dc94d5051d91bb632875ec0c62aeaabf1df7528a67c44bd01f3479435a2b29', 'roland_robert': 'f6e94c2b9ccf48c74fcf339fc3429d6bd852c9ab6b3c30a6b0f2087c4e82e3ea', 'career_anna': '1a65462187c4a70325501de90a7d7f874b65071b94d274718c3ce6a2a569b704', 'career_thomas': '93afa62007b336791952dba86ff47d252f52aeda5e02156f35d8cc9234525ec1', 'ic_sarah': 'a4f6d4f7e694f99c54ed9b772274132dddbb15a02041d177614aa242fdbb6ee0', 'michael': 'ba8b17be4c9e2bf8a1d7a2974e0a9e3b7e9c6d87b0c43433471a8072428695b1', 'ic_daniel': '46950e7573753113c826479004c799c4897d72afaf01609a76685f2206ed0972', 'laura': 'a9a4a537723b1b0221a2ae4d10a4066cc0b4e479fccef4567fc100c26f507361'}.items()}

# ---------------- D. BUSINESS CASES: 12 Restaurant Owner, 13 Restaurant Cyber ----------------
_R = "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/"
PHOTOS2.update({k: _R + v + ".jpeg" for k, v in {
    "rest_sofia": "72ae7558b2eb33dc5610d46cf5c0918d4e8b5bfb9d64543600627038b18a66f3",
    "rest_thomas": "cb065b815b91f96e3c50fa9e7ac8b3c1a2332c72cf110589c99b5838ed06bd7b",
    "rest_luca": "429bbfd84c420a3a51c9c36fc8fa16aabc59da1fc901f0b64fed14aafc8bdf47",
    "rest_emma": "b08490218c24d6812e3a04ee46abdcbfdac00feae32973838f10978620842fa0",
    "rest_marco": "4135ffef267059c96180f353f1ff6eec0e00a69c56858726b6c4d72ffdbcf928",
    "cyber_tech": "23c8c3121dfcd0e69d81ec9f4f9e48ff467edc80376764a6ff860a54d287d638",
    "cyber_lawyer": "83dd2fabe7495fd6a3d56956fa2c191831b28a4ad9adf8424704495a6a6de9f1",
    "cyber_negotiator": "c2554f369f722716b0a1e3afa047b161c2a6b018acafa6ace2d8f30fe5b29732",
}.items()})

CASES2["restaurant"] = {
    "section": "restaurant-owner", "level": 1, "level_name": "Prevention or Insurance?",
    "title": "La Pergola — Protect the Business",
    "student_role": "adviser to Sofia, owner of La Pergola",
    "intro": "Sofia's restaurant is doing well, but everybody wants her to spend money. In three stages — Discover, Choose, Respond — you investigate La Pergola, decide what to prevent, insure, retain or postpone with CHF 35,000, then handle one unexpected event.",
    "characters": [ch("rest_sofia", "Sofia", "Owner"), ch("rest_thomas", "Thomas", "Independent safety adviser"), ch("rest_luca", "Luca", "Chef"), ch("rest_emma", "Emma", "Accountant"), ch("clara_rossi", "Clara", "Insurance broker"), ch("rest_marco", "Marco", "Head waiter")],
    "opening_facts": ["Sofia: “My restaurant is doing well, but everybody wants me to spend money. The chef wants a refrigerator, my broker proposes insurance, and our safety specialist has recommendations. I can use CHF 35,000, but not for everything. Where would you begin?”", "Three stages: 1 Discover · 2 Choose · 3 Respond. There is no mandatory order of questions; you may stop exploring and decide at any time."],
    "profile": [["Restaurant", "La Pergola (fictional), Switzerland"], ["Owner", "Sofia"], ["Improvement budget", "CHF 35,000"], ["Your role", "Sofia's adviser"], ["Stages", "Discover · Choose · Respond"]],
    "opening_message": "Sofia: “My restaurant is doing well, but everybody wants me to spend money. The chef wants a refrigerator, my broker proposes insurance, and our safety specialist has recommendations. I can use CHF 35,000, but not for everything. Where would you begin?”",
    "assessment_mode": "debrief", "debrief_counts": [2, 1],
    "fixed_learning_points": ["The best protection is rarely prevention OR insurance. It is a reasoned combination of sound operations, practical precautions, adequate financial protection and the ability to continue when something unexpected happens."],
    "gates": [
        gate("business", "The business", ["business", "seats", "staff", "neighbourhood", "neighborhood", "rent", "premises", "visit", "inspect", "tour", "look around"], ["45 indoor and 25 terrace seats; eight staff including Sofia; Swiss mixed residential/commercial neighbourhood; the restaurant rents the ground floor."]),
        gate("finances", "Finances", ["financ", "turnover", "profit", "cash", "money", "expense", "afford", "emma", "accountant"], ["CHF 1.2m turnover; CHF 90k operating profit; CHF 80k available cash including the CHF 35k improvement budget. Illustrative annual expenses: food CHF 360k, staff CHF 480k, rent/other CHF 270k."]),
        gate("building", "The building", ["building", "apartment", "upstairs", "extraction", "duct", "hood", "landlord", "owner of the building"], ["Eight apartments above, including one partly used as an office. Kitchen extraction crosses building areas; documentation and duct cleaning need review."]),
        gate("neighbours", "Neighbours", ["neighbo", "bakery", "construction", "next door", "pallet", "developer"], ["Adjacent bakery with ovens, courtyard pallets and an outstanding fire-separation recommendation; an adjoining construction site brings noise, dust and delivery obstruction.", "GM: Original ideas such as inviting the developer to lunch or asking the bakery about fire protection are valid branches."]),
        gate("operations", "Daily operations", ["operation", "kitchen door", "doorway", "escape", "exit", "closing", "routine", "clean", "key", "marco", "service", "collision"], ["Occasional near collision at the kitchen doorway; emergency escape routes partly obstructed; closing routines informal; the cleaning contractor has early-morning key access."]),
        gate("other", "Other risks", ["water", "runoff", "flood", "hill", "sign", "façade", "facade", "pavement", "medical", "first aid", "customer emergency"], ["Possible hillside surface-water runoff; the sign bracket over the pavement requires inspection; customer medical-emergency procedures and first aid need attention."]),
        gate("equipment", "Equipment", ["fridge", "refrigerat", "equipment", "machine", "luca", "chef", "cold"], ["14-year-old 900 L refrigerator, recently repaired; proposed replacement CHF 9k. Better inventory/deliveries may allow shutting it down as backup only, after a safe trial.", "GM: If the student challenges the new fridge, Luca offers a food-safe trial and recognises the limits of an old standby unit."]),
        gate("people", "Key people", ["key person", "absent", "absence", "sick", "deputy", "deputies", "delegat", "continuity", "crocodile", "who runs", "without sofia", "training"], ["Sofia is a key person. Luca, Marco and Emma also have specialised knowledge; deputies, documentation and training are incomplete.", "GM: Optional light-hearted reveal: a character asks “What if a crocodile bites Sofia in the leg and she cannot work for two weeks?” — a metaphor for sudden absence, not a literal animal. Explore delegation, cross-training, documented procedures, emergency permissions, selective outsourcing of bookkeeping. Do not force this branch."]),
        gate("insurance", "Current insurance", ["insurance", "insur", "cover", "policy", "premium", "deductible", "clara", "broker", "wording", "interruption"], [
            "Current cover (indicative limit · annual premium): Property/contents CHF 350,000 · CHF 2,400; Business interruption CHF 400,000 / 12 months · CHF 1,800; General & product liability CHF 5 million · CHF 1,600; Burglary/theft CHF 50,000 · CHF 650; Machinery/refrigerated goods CHF 30,000 · CHF 750; Cyber CHF 100,000 · CHF 600. TOTAL CHF 7,800.",
            "Sample terms: CHF 2,000 ordinary property deductible; business interruption normally has a 48-hour waiting period and requires insured physical damage; machinery breakdown excludes some wear-and-tear failures. Natural perils can have different terms. Simplified teaching examples, not verified market quotes. Employee compulsory covers are outside the table.",
            "GM: Clara compares insured gross profit with turnover and examines exclusions, conditions, indemnity period and key-person needs; she admits exclusions and does not simply upsell.",
        ]),
        gate("prevention", "Prevention findings", ["prevent", "safety", "thomas", "recommend", "lunch with", "commission", "report", "measure", "precaution", "fire"], [
            "Illustrative contractor estimates: extraction cleaning/corrections CHF 4,500; kitchen-door vision panel CHF 1,800 (subject to any fire rating); exit lighting/hardware CHF 2,500; fire/first-aid training CHF 1,200. Total CHF 10,000, before allocation of landlord responsibilities.",
            "Immediate no/low-cost steps: clear exits, written closing checklists, relocate bakery pallets, cooperate with the developer on noise/dust. Outstanding investigations: drainage, façade sign, duct fire separation, refrigerator suitability.",
            "Some actions are obligatory safety corrections, not trade-offs to ignore; some need building-owner consent or expert confirmation.",
            "GM: Thomas is independent on a fee model and receives no equipment commissions. If the student refuses to manage operations, Thomas does the inspection and returns a concise report.",
        ]),
        gate("choose", "Stage 2 · Choose", ["choose", "decide", "decision", "priorit", "allocate", "spend", "budget", "plan", "35,000", "35k", "retain", "postpone", "ready"], ["Stage 2: Sofia has CHF 35,000 available within CHF 80,000 cash. Thomas, Emma and Clara give short summaries when requested. Decide what should be prevented, insured, retained or postponed.", "GM: Do not move to Stage 2 without the student's agreement. The student need not have discovered every risk."], ["business"]),
        gate("respond", "Stage 3 · Respond", ["what happens", "next stage", "stage 3", "event", "incident", "go ahead", "proceed", "let's see", "continue", "move on", "approved"], [
            "Stage 3: one plausible unexpected event unfolds. Choose ONE appropriate: kitchen fire (life safety, repairs, temporary closure, property & interruption terms, communications); refrigeration failure (safe disposal/spoilage, alternate cold storage, suppliers, was the old unit safely retired?); water from an upstairs apartment or heavy surface runoff (protect people & property, responsibility, clean-up, continued service); Sofia unavailable for two weeks (key-person continuity, delegation to Emma/Luca/Marco).",
            "GM: Effects reflect the student's prior choices without unfairly punishing omissions. Accept invented solutions (shared kitchens, catering, renting premises, neighbouring businesses) and evaluate feasibility, cash, people, permissions and insurance together.",
        ], ["choose"]),
    ],
    "rules": ["All names, amounts, premiums and events are fictional; local safety, hygiene, construction and insurance details are not compliance advice.", "One character responds at a time. Reveal only facts the student requests or the scene makes obvious; say “I do not know; Thomas must check” rather than inventing technical or legal conclusions.", "Professional boundaries: the student advises; specialists inspect; the broker analyses insurance; the owner authorises expenditure.", "Gently compare financial loss, human safety, reputation and interruption, not only premium cost. Avoid lectures, repetitive praise and forced either/or choices. Do not score by the number of risks spotted.", "Do not advance a stage without the student's agreement; if the student chooses to stop exploring and decide, proceed without demanding every hidden clue."],
    "rubric": ["Curiosity and quality of questions", "Understanding of risk seriousness", "Justified priorities under limited cash", "Distinguishing prevention, insurance and resilience", "Adaptability when new information arrives"],
}

CASES2["restaurant-cyber"] = {
    "section": "restaurant-cyber", "level": 1, "level_name": "What Do You Do First?",
    "title": "La Pergola — Monday, 9:15 a.m.",
    "student_role": "the restaurant's external risk adviser",
    "intro": "A ransom message appears on an office computer just before lunch service. You coordinate the first critical steps, keep guests served, protect customers and recover — without pretending to be a cybersecurity specialist.",
    "characters": [ch("rest_sofia", "Sofia", "Owner / manager"), ch("rest_emma", "Emma", "Administration, bookings and email"), ch("cyber_tech", "Incident technician", "Insurer's cyber response team"), ch("cyber_lawyer", "Insurer's lawyer", "Privacy, communication and reporting"), ch("cyber_negotiator", "Ransomware negotiator", "Insurer's specialist"), ch("clara_rossi", "Clara", "Insurance broker (later resource)")],
    "opening_facts": ["Monday, 9:15 a.m. Emma tells Sofia that an office computer displays a ransom demand. Accounting and online bookings cannot be accessed; a customer has received a suspicious email apparently from the restaurant. 45 lunch reservations are expected, but names and phone numbers cannot be retrieved. Lunch service is due shortly.", "Only two office computers exist: Sofia's and Emma's. The cyber policy includes a 24/7 incident-response number with technical, legal and negotiation specialists; any specific coverage depends on the policy wording."],
    "profile": [["Restaurant", "La Pergola (fictional)"], ["Office computers", "2 (Sofia's and Emma's)"], ["Lunch reservations", "45 expected"], ["Cyber policy", "24/7 incident-response hotline"], ["Your role", "External risk adviser"]],
    "opening_message": "Sofia: “Emma says her computer shows a ransom message — accounting and our online bookings are locked, and a customer just got a strange email from us. We have 45 lunch reservations and I can't see their names. What should we do first?”",
    "assessment_mode": "debrief", "debrief_counts": [2, 1],
    "fixed_learning_points": ["Prevent sensible risks.", "Get specialist help immediately.", "Keep customers served using safe, simple alternatives."],
    "gates": [
        gate("hotline", "1 · Recognise & respond", ["hotline", "insurer", "call", "number", "stop using", "don't touch", "do not touch", "disconnect", "evidence", "technician", "specialist", "incident", "help"], ["Sofia asks Emma to use the 24/7 cyber hotline and leave the affected computer undisturbed. The incident technician instructs staff on containment.", "GM: “Do not touch” means stop using it and preserve evidence; the emergency team may then instruct safe disconnection — no universal power-off rule. Emma may make an uncoordinated call, prompting a gentle learning point. The incident team becomes the operational focal point."]),
        gate("lunch", "2 · Keep lunch running", ["lunch", "open", "serve", "service", "guest", "booking", "reservation", "phone", "manual", "paper", "card", "terminal", "payment"], ["The booking platform itself is operational, but the restaurant cannot access it; technical contacts should be coordinated with the incident team.", "Card terminals use a separate communications connection — encouraging, but not proof of safety until the incident technician verifies isolation.", "The restaurant can serve food without the reservation system; direct phone bookings and a handwritten log are feasible."], ["hotline"]),
        gate("customers", "3 · Protect customers", ["customer data", "data", "privacy", "stolen", "notify", "notification", "inform", "tell customers", "website", "message", "communicat", "lawyer", "legal", "email"], ["Preliminary investigation indicates possible theft of customer names, email addresses and phone numbers; no stored card details in this scenario. This is initially uncertain.", "GM: Do not improvise legal disclosure — the insurer's lawyer explains privacy duties and deadlines without assuming one country's law. Website wording must be short, calm and truthful: “Online reservations are temporarily unavailable; please call [number].” (“being updated” only if a real update is underway)."], ["hotline"]),
        gate("ransom", "4 · Extortion & recovery", ["ransom", "pay", "demand", "negotiat", "backup", "restore", "recover", "files", "encrypt", "publish"], ["Some files have been encrypted. Backups appear intact, with essential restoration estimated in approximately 48 hours.", "Attackers demand €15,000 and threaten to publish customer information in 48 hours. A negotiator and legal counsel are available via the insurer; the negotiator warns that payment cannot guarantee deletion of stolen data.", "GM: Any ransom payment or negotiation must be reviewed by the insurer's specialist and legal counsel; insurer consent does not override applicable law. Do not declare everything covered — ransomware, recovery expense, BI, exclusions, waiting periods and approvals depend on the fictional policy."], ["hotline"]),
        gate("resilience", "5 · Simple resilience", ["prevent", "future", "after", "improve", "checklist", "resilien", "spam", "filter", "authenticat", "password", "lesson", "next time"], ["Proportionate follow-up for a small restaurant with two office computers: a one-page emergency checklist; tested, secure backups; strong authentication; limited office access; the IT technician reviews spam/phishing protection; a dedicated reservation phone number as fallback.", "Emergency card: 1. Stop using the affected device; preserve the screen/evidence. 2. Call the insurer's emergency cyber number immediately. 3. Follow the incident specialist's instructions. 4. Maintain safe restaurant operations and take reservations by phone.", "GM: If the student proposes a large contingency programme, Sofia reminds them this is a small restaurant with two office computers. Suggested closing: “We kept serving our guests, called the right specialists and avoided improvisation.”"], ["ransom"]),
    ],
    "rules": ["Never give the full answer before the student has had a chance to advise. Ask one decision question at a time; reveal only facts relevant to the question.", "Treat the student as a thoughtful adviser, not a technical expert; accept more than one reasonable solution. No shaming or “incorrect answer” responses — if the student proposes immediate notification or ransom payment, Sofia asks whether to consult the insurer's lawyers and specialists first.", "Never imply an independent phone line guarantees card-terminal safety without verification. Keep facts consistent: two office computers, booking platform operational, ~48-hour restoration.", "After a good decision, move the case forward; do not repeat resolved questions or use technical jargon. Clara is not a substitute for the emergency hotline."],
    "rubric": ["Recognise and respond", "Keep the business running", "Protect customers", "Extortion and recovery", "Simple resilience"],
}

# ---------------- 07 Appetite of Insurer ----------------
PHOTOS2.update({k: _R + v + ".jpeg" for k, v in {
    "app_clara": "f0d1708f308729a1422f633c16f6f2574dd2353b1069d7f29c5637486651dcdd",
    "app_david": "d6e61a255d6883b28dc082a0910bb4fcc193e96794980a1473bb4d09a7e7e7ff",
    "app_robert": "6ef308f3b2b59761f742a4639a47fc2df5845514b92906e55c7cf0ea1cdf9248",
}.items()})
PHOTOS2["app_anna"] = PHOTOS2["ic_anna"]
PHOTOS2["app_sarah"] = PHOTOS2["ic_sarah"]
PHOTOS2["app_marco"] = PHOTOS2["ic_marco"]

# deterministic arithmetic from the brief (kept out of the LLM)
_COINS = {"Bellora": 55, "Follower B": 25, "Follower C": 20}
COINS_TEXT = "; ".join(f"{k} {v}% = CHF {120 * v / 100:g}m premium" for k, v in _COINS.items())

CASES2["appetite"] = {
    "section": "insurer-appetite", "level": 1, "level_name": "How Much Risk?",
    "title": "Bellora — The CHF 120m Portfolio",
    "student_role": "an invited junior member of Bellora Insurance's Executive Committee",
    "intro": "A broker offers Bellora a CHF 120m annual premium portfolio of about 300 industrial and commercial risks. Accept, decline, select risks, restructure, or lead a coinsurance programme? There is no single winning answer — ask intelligent questions and balance growth, risk quality, capital, prevention and relationships.",
    "characters": [
        ch("app_anna", "Anna", "CEO / chair"), ch("app_clara", "Clara", "Commercial director"),
        ch("app_david", "David", "Chief underwriting officer"), ch("app_sarah", "Sarah", "Chief risk officer"),
        ch("app_robert", "Robert", "Reinsurance director"), ch("app_marco", "Marco", "CFO"),
    ],
    "opening_facts": [
        "Bellora (fictional), headquartered in Zurich: CHF 800m annual premiums, CHF 1bn investment portfolio, technical result CHF −10m, investment income CHF 30m.",
        "Fictional starting SST ratio 190%; the Board's internal floor is 150%. The Swiss regulatory reference threshold is 100% — the Board's floor is not law. All solvency outcomes are invented instructional scenarios, not computed SST results.",
        "Opportunity: CHF 120m of annual premium income from approximately 300 industrial/commercial risks. The broker seeks a coordinated solution.",
    ],
    "profile": [["Insurer", "Bellora Insurance (fictional), Zurich"], ["Annual premiums", "CHF 800m"], ["Investment portfolio", "CHF 1bn"], ["Technical result", "CHF −10m"], ["Investment income", "CHF 30m"], ["SST ratio (fictional)", "190% · Board floor 150%"], ["Offer", "CHF 120m · ~300 risks"], ["Your role", "Junior Executive Committee member"]],
    "opening_message": "Anna, CEO: “We have an opportunity to add CHF 120m of annual premium income from approximately 300 industrial and commercial risks. The broker seeks a coordinated solution. What would you like to know before we decide how much risk Bellora should accept?”",
    "assessment_mode": "debrief",
    "gates": [
        gate("broker", "Gate A · Broker and incumbents", ["broker", "why", "alpina", "refus", "incumbent", "reprice", "repricing", "who", "helvetic", "alternative", "market", "competitor", "objective", "renewal"], [
            "Broker: Helvetic Risk Partners, technically reputable but commercially demanding. It seeks terms close to existing coverage because lead incumbent Alpina proposes ~12% higher aggregate premium, higher natural catastrophe deductibles and reduced flood cover on some locations.",
            "Other market approaches are preliminary, not binding. The broker prefers a complete program and annual renewals; its claim of long-term intent is not a guarantee.",
            "Incumbents: Alpina 60%; Helvetica General 25%; other specialists 15%. Current premium 120m; Alpina's indicative +12% would be 134.4m.",
            "GM: Assertive bargaining is not evidence of bad ethics. Do not infer that competitors have declined simply because the broker continues discussions.",
        ]),
        gate("classes", "Gate A · Class mix", ["class", "mix", "line", "property", "interruption", "liability", "machinery", "cyber", "breakdown", "composition", "what kind"], [
            "Proposed premium by class (CHF m): Property Damage 65; Business Interruption 25; General / Product Liability 15; Machinery Breakdown 10; Cyber 5. TOTAL 120.",
        ]),
        gate("history", "Gate A · Claims history", ["history", "histor", "past", "claims", "loss ratio", "previous", "five years", "2023", "experience", "profit"], [
            "Prior five years, fictional aggregate premiums/claims incurred (CHF m): 2021 105/65; 2022 108/78; 2023 110/145 (severe hail/flood); 2024 115/68; 2025 118/82. Total premiums 556, claims 438, aggregate loss ratio ~79%.",
            "These are NOT class-level figures, do not include all expenses and cannot establish profit. Premium volume is not profit.",
        ]),
        gate("groups", "Gate B · Risk groups (re-underwriting)", ["select", "individual", "risk-level", "risk level", "group", "attractive", "difficult", "quality", "underwrit", "david", "expected claims", "detail", "split", "segment"], [
            "Preliminary expected claims by group (premiums · expected claims · loss ratio, CHF m): A attractive 60 · 33 · 55%; B acceptable with improvements 36 · 25 · ~69%; C difficult 24 · 23 · ~96%. TOTAL 120 · 81 · 67.5%.",
            "These are preliminary expected claims, before reinsurance and expenses, not complete pricing. Indicative acquisition/operating expenses of CHF 24m produce CHF 15m (=120−81−24) margin BEFORE reinsurance, cost of capital or additional adjustments.",
            "GM: The student may demand risk-level information and meet individual clients. The broker may resist; negotiations need not succeed. Accept creative proposals such as staged prevention or selective coverage.",
        ], ["history"]),
        gate("stress", "Gate B · Catastrophe accumulation", ["accumulat", "catastroph", "flood", "hail", "fire", "stress", "concentrat", "worst", "scenario", "exposure", "nat cat"], [
            "Stress examples (gross): flood CHF 180m, hail CHF 140m, industrial fire CHF 90m. Do not add these as if simultaneous or annual expected costs. Check accumulation with Bellora's existing exposures.",
        ]),
        gate("prevention", "Gate B · Group C prevention cases", ["prevent", "group c", "improv", "client", "meet", "alpine components", "central logistics", "precision", "measure", "visit"], [
            "Group C prevention cases: Alpine Components (flood measures ~CHF 0.6m; willing if business case credible); Central Logistics (fire compartments ~CHF 1.2m; management reluctant); Precision Mechanics (electrical measures ~CHF 0.35m already approved, contractor delay six months).",
            "Bellora does NOT directly finance capital improvements under its business policy. It may consider risk-justified changes in premiums/deductibles after verified improvements and temporary conditions where appropriate.",
            "GM: Do not imply meetings with all ten large customers are required; targeted one-to-one meetings are preferable.",
        ], ["groups"]),
        gate("solvency", "Gate C · Risk-bearing capacity", ["solvency", "sst", "capital", "capacity", "ratio", "can we afford", "sarah", "risk appetite", "how much risk", "model"], [
            "Fictional AI solvency agent — fixed illustrative scenario SST ratios: Current Bellora 190%; Entire portfolio, current reinsurance 145%; Entire portfolio, additional reinsurance 165%; Groups A + B only 175%; Bellora 55% coinsurance, existing reinsurance 173%; 55% coinsurance plus extra reinsurance 181%.",
            "These are fixed illustrative story outputs, not inferred by multiplying premiums or fractions; no real automated SST model was executed. They remain provisional and require exposure, reinsurance and capital verification. Fast computation is not a substitute for verified exposure data, validated models and human decision-making.",
        ]),
        gate("structure", "Gate D · Structure the placement", ["reinsur", "coinsur", "lead", "share", "follower", "structure", "robert", "55", "placement", "a and b", "a + b", "only"], [
            "Accepted alternatives: full portfolio plus reinsurance, groups A/B only, or lead coinsurance. Coinsurance is not reinsurance: coinsurers each insure a direct share; confirm whether shares are several/non-joint and who administers claims.",
            "Tested coinsurance proposal: " + COINS_TEXT + ". Identical terms across shares; followers are responsible for their own shares if properly documented. Bellora's pro-rata expected claims on the initial CHF 81m estimate ~CHF 44.6m before reinsurance.",
            "Follower indications: first follower 25% conditional; second initially wants flood exclusions, but later accepts full proportional program in principle with prevention/deductible conditions. Neither commitment binding until agreed/documented.",
            "GM: If a follower refuses Group C, do not describe that as 20% of the same complete portfolio.",
        ]),
        gate("pricing", "Gate E · Price individually and decide", ["price", "pricing", "premium", "quote", "offer", "terms", "deductible", "128", "decide", "decision", "marco", "bind"], [
            "Pricing after detailed risk review: Group A 60→56m; B 36→39m; C 24→33m; total 120→128m (+6.7%), versus Alpina's indicative 134.4m. These reflect revised covers and deductibles; aggregate premium alone is not a like-for-like comparison. Each policy has its own premium, coverage, exclusions, limits and deductibles.",
            "Client responses to 128m quotes (illustrative branch, not a forced outcome): 106m accept, 16m seek discussion, 6m seek alternatives.",
            "GM: Re-run risk/solvency checks for the actual bound mix; if the mix changes, flag previous scenario values (e.g. 173%) as provisional and require a new model run — never invent new SST ratios. End with an explicit Committee decision and concise debrief; avoid endless crises.",
        ], ["groups"]),
    ],
    "rules": [
        "Play six distinct, credible characters; give brief answers in their voices. Reveal facts only when relevant questions arise; never flood beginners with every number.",
        "Allow student-led investigation and unconventional alternatives. Ask constructive follow-ups, but do not keep manufacturing setbacks solely to overturn a reasoned decision.",
        "Explain “loss ratio”, “accumulation”, “retention”, “reinsurance”, “coinsurance”, “SST” and “deductible” only as needed, in plain language. The aim is not to calculate premiums or learn the SST formula.",
        "Do not treat growth as success or declining unattractive business as failure. The broker and other insurers have independent interests and may refuse or leave. A principled walk-away can be a good decision.",
        "Keep class-level covers and policies consistent. Never invent precise new SST ratios beyond the fixed scenarios. A beginner asking “Why did Alpina refuse?” gets a clear explanation without later data.",
        "If the student wants detail, provide optional deeper investigation; otherwise move toward a reasoned decision within roughly 30–45 minutes.",
    ],
    "rubric": ["Curiosity", "Individual risks versus aggregate premiums", "Catastrophe concentration", "Reinsurance versus coinsurance", "Solvency-aware judgment", "Commercial integrity and negotiation", "Willingness to decline or revise"],
}
