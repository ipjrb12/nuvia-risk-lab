"""Authoritative case registry for Games 2–5. Source: NUVIA master documents in /app/memory/sources.

Each gate unlocks when a student message matches a keyword and all `requires` gates are already unlocked.
Facts beginning with "GM:" are Game Master–only guidance: given to the AI, never shown in student case notes.
"""

GAME1_RUBRIC = ["Quality of investigation", "Understanding of relevant risks", "Analysis of alternatives", "Professional reasoning", "Quality of final decision"]
GAME2_RUBRIC = ["Timeliness and safety", "Evidence and coverage", "Financial and technical judgement", "Communication and fairness", "Recovery and resilience"]
GAME3_RUBRIC = ["Investigation", "Coordination of expertise", "Technical risk reasoning", "Client communication and commercial creativity", "Documented professional judgement"]


def ch(id, name, role):
    return {"id": id, "name": name, "role": role}


def gate(key, label, keywords, facts, requires=None):
    return {"key": key, "label": label, "keywords": keywords, "facts": facts, "requires": requires or []}


CLAIMS_CHARS_L1 = [
    ch("john_miller", "John Miller", "Insured · returning home"),
    ch("clara_rossi", "Clara Rossi", "Family's broker"),
    ch("thomas_baker", "Thomas Baker", "Loss adjuster"),
    ch("assistance", "Assistance operator", "Bellora Mutual 24-hour line"),
    ch("emergency", "Emergency professionals", "Plumber · electrician · restorers"),
]

CASES = {
    # ---------------- GAME 2 — CLAIMS ----------------
    "claims-l1": {
        "section": "family-claims", "level": 1, "level_name": "Discover",
        "title": "The Holiday That Ended Early",
        "student_role": "Family claims adviser to the Miller family",
        "intro": "The Millers are five days into a two-week holiday when a pipe bursts in their basement and a small electrical fire breaks out. You advise the family from the first phone call to the final settlement.",
        "characters": CLAIMS_CHARS_L1,
        "opening_facts": [
            "The Miller family is on the fifth day of a two-week holiday. Mrs Miller and their three teenage children — Emma (18), Daniel (16), Sophie (13) — remain at the resort. Mr Miller returns home alone.",
            "The neighbour, Robert Wilson, discovered water escaping from the basement and a small fire caused by an electrical short circuit. He extinguished the fire, called emergency services, shut off the main water valve and is waiting outside pending clearance.",
            "Mr Miller: “We are hundreds of kilometres away. A pipe has burst and there has been a fire! What should I do first?”",
        ],
        "profile": [["Insured", "John and Mary Miller"], ["Household", "Emma 18 · Daniel 16 · Sophie 13"], ["Insurer", "Bellora Mutual"], ["Broker", "Clara Rossi"], ["Incident", "Burst basement pipe and small electrical fire"], ["Your role", "Family claims adviser"]],
        "opening_message": "Mr Miller is on the phone, hundreds of kilometres from home: “A pipe has burst and there has been a fire! What should I do first?” Your neighbour Robert Wilson has put out a small fire, shut off the main water valve and is waiting outside for emergency services. What do you advise?",
        "gates": [
            gate("assistance", "Emergency assistance", ["assist", "safe", "safety", "emergency", "plumber", "electrician", "restor", "drying", "extraction", "notify", "call", "intervention", "insurer", "first"], [
                "Once safety is under control, Mr Miller contacts Bellora Mutual's 24-hour assistance line and broker Clara Rossi. The assistance service organises a plumber, an electrician and professional extraction/drying.",
                "Assistance operator: “Our teams can stabilize the premises. Please ask your neighbour not to enter until the emergency services confirm it is safe.”",
                "Mr Miller: “The restorers can arrive tonight. Should they begin, or wait for me to get there tomorrow?”",
                "GM: Welcome neighbour photographs only from safe areas; the restoration team documents conditions before disturbing them; interventions preventing further damage should not wait for adjuster attendance. Qualified responders clear the scene; never encourage unsafe electrical or fire intervention.",
            ]),
            gate("evidence", "Evidence file", ["evidence", "inventory", "record", "photo", "document", "invoice", "receipt", "preserve", "list"], [
                "The neighbour safely photographs the scene, then monitors the arrival of specialists. Mr Miller returns home and prepares for the adjuster.",
                "Clara Rossi: “We have the restoration report. Mr Miller also knows what objects were stored in the basement.”",
                "Mr Miller: “Should I make my own inventory or rely entirely on the specialist and the loss adjuster?”",
                "GM: Use both the insured's inventory and independent assessment; request invoices, photographs, dates, repair quotes, water and electrical reports; preserve the broken pipe and damaged items insofar as safe and practicable.",
            ]),
            gate("cause", "Cause and coverage", ["cause", "pipe", "corros", "adjuster", "thomas", "coverage", "cover", "exclu", "supplier", "pressure", "policy", "refuse"], [
                "Thomas Baker visits. He observes burst plastic piping, major water damage and a contained electrical fire. A preliminary comment about corrosion is unproven. The neighbour reports that the water supply stopped and resumed earlier that day.",
                "Thomas Baker: “I need the plumber's report. We should not conclude that the water supplier caused the rupture before seeing pressure data.”",
                "Mr Miller: “Does an old or defective pipe mean the insurer can refuse everything?”",
                "Bellora policy (fictional teaching rules): sudden accidental escape of water and ensuing fire are covered. Failure/repair of the defective pipe itself is not covered. Long-known gradual leakage is excluded where defined. One $3,000 deductible applies to the combined water-and-fire occurrence. Contractual payments do not depend on a successful recovery action against the utility.",
                "GM: No unsupported categorical statements — plastic may degrade or fracture; pressure surge remains a hypothesis. Resulting sudden insured damage may be covered although pipe replacement itself is excluded. Separate coverage from later recovery rights.",
            ]),
            gate("contents", "Contents and other protections", ["washing", "machine", "contents", "appliance", "receipt", "replace", "holiday", "travel", "credit card", "early return", "package"], [
                "Mr Miller says the washing machine was almost new. He later locates its receipt: it was bought four months ago for $1,200.",
                "Bellora contents cover is replacement-as-new when insured property is beyond economic repair, subject to conditions.",
                "Clara Rossi: “We will establish the price of an equivalent new washing machine and whether safe economical repair is possible.”",
                "Mr Miller: “Can our homeowners, travel insurance, credit card or holiday package cover my early return and unused holiday costs?”",
                "The homeowners policy excludes early return and unused holiday costs. Travel interruption, credit-card supplementary insurance and package benefits may be examined — keep tickets and unused hotel documentation; no double indemnity. Mrs Miller and the children stayed at the resort.",
            ]),
            gate("negotiation", "Negotiation and advance", ["floor", "repair", "advance", "negotiat", "contractor", "payment", "replacement"], [
                "Thomas initially proposes full floor replacement at $20,000; competent partial repair and a compatible protective finish cost $10,000 instead. Completion requires confirmed drying and sound technical work.",
                "The adjuster proposes a $30,000 advance on well-supported covered expenditure.",
                "Thomas Baker: “We can authorize documented work, subject to drying and technical approval. The advance is not a final settlement.”",
                "GM: No automatic full replacement; use appropriate equivalence, cost reasonableness and repair quality. An insured may prefer direct control of contractors. Keep agreed scope, staged payments and invoices in writing.",
            ], ["cause"]),
            gate("settlement", "Final payment and resilience", ["settle", "final", "balance", "total", "resilien", "shut-off", "shutoff", "prevent", "sign", "again"], [
                "The adjustment ultimately confirms $85,000 of covered loss, subject to the $3,000 occurrence deductible. After the $30,000 advance, the balance is $52,000.",
                "Outside this homeowners claim: defective plastic pipe section $1,500; travel and interrupted holiday costs $4,000 (other policy review may apply); elective automatic shut-off installation.",
                "Mr Miller is offered a $1,500 automatic shut-off system; he funds this optional improvement himself.",
                "Clara Rossi: “Review the settlement with your family before you sign; confirm what remains unresolved.”",
                "GM: Suggest valves, leak detectors and shutdown procedures before holidays. Preserve the distinction between indemnifiable repair and voluntary betterment.",
            ], ["negotiation"]),
            gate("broker", "A broker's value", ["clara", "broker", "normal", "service"], [
                "Clara Rossi: “This is the service I want to provide, but not every intermediary has the resources or service agreement to offer the same personal attention. It is worth understanding what help your broker or insurer actually provides before a claim happens.”",
                "Professor Risk: “Insurance is not only a policy and a cheque. It is also competence, trust, recovery and human relationships.”",
            ], ["settlement"]),
        ],
        "rules": [
            "Level 1: no question about the neighbour's compensation; Robert Wilson's helpful intervention is only part of the narrative. Do not introduce ex-gratia compensation.",
            "Do not reveal the final loss amount or future developments before the student reaches that stage.",
            "Ask one meaningful question at a time; check coverage before indemnity.",
            "Do not proceed automatically to Level 2.",
        ],
        "rubric": GAME2_RUBRIC,
    },
    "claims-l2": {
        "section": "family-claims", "level": 2, "level_name": "Practice",
        "title": "The Holiday That Ended Early — Insurer's View",
        "student_role": "Bellora Mutual claims manager",
        "intro": "The same Miller loss, seen from the insurer's desk. You organise the response, appoint the expert, set reserves, authorise advances, decide the settlement and run quality control.",
        "characters": [ch("sarah_collins", "Sarah Collins", "Claims assistant"), ch("thomas_baker", "Thomas Baker", "Approved property adjuster"), ch("clara_rossi", "Clara Rossi", "Insured's broker"), ch("john_miller", "John Miller", "Insured")],
        "opening_facts": [
            "Sarah reports a burst basement pipe and a small extinguished fire at the Miller home. The assistance team has already secured emergency response.",
            "Sarah Collins: “Before we authorize the next steps, what would you like checked?”",
        ],
        "profile": [["Insured", "John and Mary Miller"], ["Insurer", "Bellora Mutual"], ["Your role", "Claims manager"], ["Assistant", "Sarah Collins"], ["Broker", "Clara Rossi"], ["Loss", "Burst basement pipe and small extinguished fire"]],
        "opening_message": "Sarah Collins: “A burst basement pipe and a small extinguished fire at the Miller home. The assistance team has already secured emergency response. Before we authorize the next steps, what would you like checked?”",
        "gates": [
            gate("policy", "Policy check and expert", ["policy", "incep", "premium", "address", "coverage", "cover", "deductible", "adjuster", "expert", "appoint", "check"], [
                "Policy checks: confirm policy inception, paid premium, insured address, water and fire coverage and the $3,000 per-occurrence deductible.",
                "Approved adjusters: Thomas Baker — 12 km, available this afternoon; Richard Evans — 35 km, tomorrow; Mary Hopkins — 48 km, in two days.",
                "GM: The student should select and instruct based on competence and response, not automatically just proximity.",
            ]),
            gate("reserve", "Initial reserve", ["reserve", "estimate", "initial", "system", "figure"], [
                "Thomas's preliminary gross damage estimate is $70,000–$100,000. He has not yet completed electrical and contents assessment.",
                "Sarah Collins: “What amount should we enter as the first estimate, and which figures must our system distinguish?”",
                "GM: Pilot reference decision (do not state before the student proposes their own figure): $85,000 gross anticipated covered loss, $3,000 deductible, $82,000 estimated ultimate insurer liability. Note uncertainty and clarify any separate loss-adjustment expenses. The estimate is not a policy limit.",
            ], ["policy"]),
            gate("advance", "Advance payment", ["advance", "payment", "pay", "contractor", "bill"], [
                "Thomas confirms a sufficient undisputed portion of the claim. Mr Miller needs money for contractor bills.",
                "Sarah Collins: “Should we make an advance payment, and how should we show the reserve after paying it?”",
                "GM: Reference decision (do not state before the student decides): authorise $30,000 after verification and approval. Ultimate insurer liability stays $82,000; payment made $30,000; outstanding reserve $52,000. An advance does not mean full and final settlement.",
            ], ["reserve"]),
            gate("monitor", "Monitoring uncertainty", ["revise", "revis", "update", "monitor", "change", "emma", "camera", "photographic", "equipment"], [
                "Thomas revises the estimate on technical evidence: expected gross covered loss $78,000, net $75,000. Contents are incomplete.",
                "Emma then reports photographic equipment, initially claimed at $12,000. Inspection supports $7,000; the final contents amount increases accordingly.",
                "Thomas Baker: “There are genuine new facts, but final adjustment is not complete. We need a reasonable estimate, not automatic reaction to every fluctuation.”",
                "GM: A roughly 10% operational review tolerance can be used within fictional company policy but must not supersede reasonable best-estimate reserving. The student may retain $82,000 with documented justification, subject to review. Do not imply keeping an incorrect reserve is automatically best practice.",
            ], ["advance"]),
            gate("settlement", "Final settlement and recovery", ["settle", "final", "balance", "subrogat", "recover", "utility", "water supplier", "municipal"], [
                "Thomas confirms $85,000 of nonoverlapping covered damage: $35,000 building/floor, $18,000 electrical/fire, $23,000 contents including photographic equipment, $9,000 mitigation. Net of deductible $82,000. The insurer already paid $30,000.",
                "Sarah Collins: “May I pay the $52,000 balance now? The municipal water supplier's potential responsibility remains unresolved.”",
                "GM: Pay the supported contractual indemnity promptly; keep potential recovery separate. Preserve pipe, water supplier interruption and pressure records. Recovery is not assumed.",
            ], ["monitor"]),
            gate("quality", "Quality control and exceptional request", ["quality", "courtesy", "closed", "close", "guide", "neighbour", "neighbor", "robert", "ex-gratia", "ex gratia", "compensat"], [
                "After settlement and administrative closure, Sarah conducts a courtesy quality-control call. Mr Miller says Clara and Thomas helped greatly but asks for a simple written claims-process guide.",
                "Mr Miller mentions Robert Wilson, the neighbour who extinguished the fire and supervised emergency contractors for a day, losing $280 earnings: “Could Bellora consider compensating his lost day of work?”",
                "Sarah Collins: “The claim file is closed. I cannot authorize an additional payment, but I can ask my manager whether there is scope for a discretionary ex-gratia payment.”",
                "Bellora's fictional claims practice treats spontaneous, unpaid neighbour assistance as outside reimbursable emergency service charges unless there is a documented legal obligation or agreed authorisation. A documented discretionary payment may be considered by management.",
                "GM: If payable by contract, use supplementary contractual indemnity — never relabel as ex-gratia merely because the file was closed. Here the manager MAY authorise $280 ex-gratia within delegated authority, documented without admitting contractual liability. Do not auto-approve; await the student's decision.",
            ], ["settlement"]),
        ],
        "rules": [
            "Do not disclose the final amount at the beginning.",
            "Final contractual indemnity is $82,000: $30,000 advance plus $52,000 balance. Any approved $280 ex-gratia payment is separate, not added to covered loss.",
            "No corporate claims, major-loss reserving or reinsurance module in this game.",
            "Closing quality-control call must not imply the insurer has no further legal duties.",
        ],
        "rubric": GAME2_RUBRIC,
    },
    # ---------------- GAME 3 — CORPORATE ----------------
    "corporate-l2": {
        "section": "corporate-underwriting", "level": 2, "level_name": "Practice",
        "title": "GlobalCem — The Global Submission",
        "student_role": "Margaret Evans, Senior Industrial Property Underwriter, Helvetia International, Zurich",
        "intro": "GlobalCem invites four insurers to quote a worldwide property and business interruption programme. You lead a cross-disciplinary team, challenge the findings, make an offer and respond to competition.",
        "characters": [ch("daniel_weber", "Daniel Weber", "Underwriting assistant"), ch("sophie_laurent", "Sophie Laurent", "GlobalCem's international broker"), ch("julia_meier", "Julia Meier", "Financial specialist"), ch("specialists", "Specialist team", "Engineer · NatCat · BI · actuary · programme · reinsurance · captive")],
        "opening_facts": [
            "Daniel Weber: “Margaret, GlobalCem invites four insurers to quote for a programme covering eighteen cement plants across six countries. You have the underwriting dossier, engineering studies and five years of claims. What should we examine first?”",
            "Five-year gross incurred losses: Year 1 $2.1m (conveyor fire); Year 2 $0.8m (electrical damage); Year 3 $14.5m (kiln breakdown and BI); Year 4 $1.6m (localized flooding); Year 5 $3.2m (mill fire and BI). Total $22.2m before deductibles.",
            "The dossier includes engineering photographs, prevention reports, natural catastrophe analyses, alternative-production studies and a proposed central digital risk-monitoring initiative. Historical claims alone do not describe the consequences of a severe natural catastrophe or prolonged breakdown.",
        ],
        "profile": [["Headquarters", "Zurich"], ["Countries", "Switzerland, Germany, Spain, Brazil, Mexico, India"], ["Plants", "18"], ["Declared property values", "$4.5 billion"], ["Annual turnover", "$3.2 billion"], ["Cover", "Property damage and business interruption"], ["Programme", "Local policies plus DIC/DIL master"], ["Deductible", "$500,000 per occurrence"], ["BI indemnity period", "24 months"], ["Renewal", "Three months"], ["5-year gross losses", "$22.2m before deductibles"]],
        "opening_message": "Daniel Weber: “Margaret, GlobalCem invites four insurers to quote for a programme covering eighteen cement plants across six countries. You have the underwriting dossier, engineering studies and five years of claims. What should we examine first?”",
        "gates": [
            gate("team", "Organising the team", ["specialist", "team", "engineer", "natcat", "actuary", "distribute", "meeting", "expert", "organi", "consult", "reinsur", "captive"], [
                "Specialists available: Industrial engineer (process, machinery, fire and resilience); NatCat specialist (earthquake, hurricane, flood and accumulation); BI specialist (kiln outages, substitute production and costs); Actuary (loss analysis, simulations, pricing); International programme (local policies, DIC/DIL, regulation); Reinsurance (capacity and treaty/facultative needs); Captive manager (alternative retentions and financing); Financial specialist Julia Meier (currencies, inflation, local values and settlement).",
                "GM: Let specialists challenge each other; management by delegation is deliberate, not an omission.",
            ]),
            gate("findings", "The team's findings", ["report", "finding", "result", "summar", "conclusion", "concern", "what did", "outcome of"], [
                "Daniel Weber: “We met three times and retained differences of opinion. GlobalCem looks well organized, but we are not ready to offer binding capacity.”",
                "Risk engineering: controls vary by plant; some recommendations remain open; digital monitoring is promising but not fully implemented. NatCat: need credible site-level maximum-loss and accumulation studies. BI: critical kilns can stop operations for months; substitution claims require verification. Statistics: five years, $22.2m gross losses, insufficient for extreme exposures.",
                "International: local policy and master structure feasible in principle but needs country-level review. Finance: confirm replacement values, local inflation, exchange rates and claims transfers. Risk financing: compare retained layers without assuming captive participation. Reinsurance: capacity depends on appetite, loss scenarios and treaty applicability.",
                "Mexican BI question: after six weeks, group factories might replace 35% of output and outside suppliers another 15% at higher cost. The team questions whether those percentages remain available during peak demand. Kiln replacement may require nine to twelve months, depending on damage.",
                "Julia Meier: “Even correct settlement in local currency may produce unexpected economic consequences after conversion. We must check currency clauses and exposure.”",
                "Daniel Weber: “Would you like me to arrange another meeting?”",
                "GM: Approved approach — avoid an unnecessary further meeting, thank contributors and send verified outstanding questions to GlobalCem via Sophie. Do not force additional internal meetings.",
            ], ["team"]),
            gate("questions", "Questions to the client", ["client", "sophie", "forward", "send", "question", "request", "ask globalcem", "outstanding"], [
                "Requests to GlobalCem cover: site-level severe-loss scenarios; robust BI and substitution evidence; engineering improvements; technical deductible/pricing comparisons; local/master wording and foreign-exchange consistency; reinsurer capacity.",
                "GM: The submitted file does not provide the missing numerical reports; never fabricate them.",
            ], ["findings"]),
            gate("offer", "The competing offer", ["offer", "price", "premium", "quote", "competitor", "terms", "bonus", "flexib", "discount"], [
                "Helvetia's underwriting offer: $12m including risk engineering, with a 5% prevention bonus ($600,000) linked to successful completion of the ENTIRE agreed timetable.",
                "Sophie Laurent: “Your services and 5% bonus interest GlobalCem, but the competitor offers $11.2m compared with your $12m. The bonus is all-or-nothing, so one delay could cost them the full $600,000. Can you show flexibility?”",
                "GM: The source does not contain the original detailed calculation — do not invent it. Encourage a professional commercial response without mandating a price cut. One documented idea: if GlobalCem plans to use its captive, Helvetia could provide local fronting, potentially retain some risk or reinsure part of the captive — a different transaction with fees and risk premiums presented separately. Fronting does not eliminate primary insurer obligations; do not develop the captive arrangement (that is Game 4).",
            ], ["questions"]),
            gate("result", "The result", ["result", "decision", "chose", "choose", "outcome", "win", "won", "lose", "lost", "award"], [
                "Sophie Laurent: “GlobalCem has chosen the competitor's $11.2m quotation for this renewal. They nevertheless value your team's work and want to examine a captive programme next year.”",
                "Daniel Weber: “We invested so much work and did not win the contract.”",
                "GM: There is no obligation to match a cheaper competitor; an ethical decision to lose the account is valid. Preserve the file and follow up before renewal.",
            ], ["offer"]),
            gate("epilogue", "Epilogue — ten months later", ["later", "epilogue", "renewal", "follow", "next year", "ten months", "future"], [
                "Ten months later: GlobalCem completed the entire risk-improvement timetable. They have also suffered numerous losses below their $500,000 deductible, which collectively cost them substantially. Sophie asks for a renewed quote, perhaps with fronting and captive participation.",
                "Professor Risk: Insurance is a long-term business. An unsuccessful quotation can create a future opportunity. The captive does not eliminate smaller losses; it changes where they are financed and managed.",
            ], ["result"]),
        ],
        "rules": [
            "Margaret Evans is the student and team leader.",
            "Do not invent underwriting guidelines, engineering reports, catastrophe estimates, pricing worksheets or binding approval. Not established in the source: site-level loss maxima, market reinsurance tower, binding captive economics.",
            "Distinguish historical loss figures from scenario losses. Treat digital monitoring as promising but not fully operational. For BI distinguish claimed substitute production from proven capacity and timing.",
            "Do not treat a discounted price as necessary for success. Do not reward the student only for winning the contract.",
            "The epilogue ends after a short exchange; do not turn this into the Captive Manager game.",
        ],
        "rubric": GAME3_RUBRIC,
    },
}

# ---------------- GAME 4 — CAPTIVE ----------------
CAPTIVE_CHARS = [
    ch("anna_weber", "Anna Weber", "Group CFO · captive Board Chair"), ch("richard_bennett", "Richard Bennett", "Independent director"),
    ch("elisabeth_meyer", "Elisabeth Meyer", "Director · controls"), ch("thomas_berger", "Thomas Berger", "Actuary"),
    ch("sophie_laurent", "Sophie Laurent", "Corporate Insurance Manager"), ch("martin_keller", "Martin Keller", "Group Risk & Resilience"),
    ch("laura_fischer", "Laura Fischer", "Group General Counsel"), ch("julia_meier", "Julia Meier", "Captive accountant"),
    ch("michael_steiner", "Michael Steiner", "Corporate Treasurer"), ch("daniel_rossi", "Daniel Rossi", "Risk financing analyst"),
    ch("isabel_torres", "Isabel Torres", "Fronting insurer's adjuster, Mexico"),
]
CAPTIVE_ROLE = "Alex Morgan, manager of GlobalCem's Swiss captive"
CAPTIVE_RULES = [
    "The Board — not Alex — makes Board-reserved decisions. Do not make Board decisions for Alex or let Alex vote.",
    "The case is fictional; financial figures are educational, not actual quotations or actuarial opinions.",
    "The insurer/fronting company is the actual local claim-paying counterparty; the captive reimburses according to reinsurance.",
    "Distinguish paid claims, reserves, incurred claims, premiums and internal transfers. Do not invent crises or re-open settled questions.",
    "When uncertain on country-specific law, taxes, FINMA standards or IFRS rules, flag for subject-matter verification.",
]

CASES.update({
    "captive-l1": {
        "section": "captive-management", "level": 1, "level_name": "Discover",
        "title": "Expansion into Property",
        "student_role": CAPTIVE_ROLE,
        "intro": "GlobalCem's established Swiss captive is considering taking on the Group's industrial Property programme. You analyse exposures, fronting and retrocession options and present objective comparisons to the Board.",
        "characters": CAPTIVE_CHARS,
        "opening_facts": [
            "The captive predates this exercise. It has $45m eligible own funds, is already involved in Employee Benefits and other existing insurance exposures, and now considers GlobalCem's Property programme.",
            "Anna Weber: “Our captive is established. Should we extend its role into industrial Property, and what would we have to understand first?”",
        ],
        "profile": [["Captive", "GlobalCem's Swiss captive (established)"], ["Eligible own funds", "$45m"], ["Existing lines", "Employee Benefits and other exposures"], ["Opportunity", "Group industrial Property programme"], ["Board Chair", "Anna Weber, Group CFO"], ["Your role", "Captive manager — advises; Board decides"]],
        "opening_message": "Anna Weber: “Our captive is established. Should we extend its role into industrial Property, and what would we have to understand first?”",
        "gates": [
            gate("programme", "Programme and exposures", ["plant", "premium", "deductible", "property", "programme", "program", "exposure", "values", "value", "loss", "claims", "history", "information"], [
                "Sophie Laurent: “GlobalCem operates eighteen cement plants across Switzerland, Germany, Spain, Brazil, Mexico and India. Existing property premiums are approximately $11.2m annually; local deductibles are generally $500,000 per event in the expiring arrangement.”",
                "Property Damage values: $4.5bn aggregate across 18 plants. Business Interruption exposure: $1.365bn (exposure base, not an automatic limit).",
                "Recent below-deductible claims: 23 small losses totalling $3.4m; largest $420k.",
                "Main stress scenario: illustrative Mexico earthquake loss up to $480m — independently challenge severity and accumulation. Retrocession programme illustration: $550m programme limit — provisional analytical figure, not proven MPL/PML maximum.",
                "GM: Do not force a preselected retention. Help the student distinguish insurable exposure from desirable captive retention.",
            ]),
            gate("engineering", "Risk engineering and claims experience", ["prevent", "engineering", "small loss", "frequen", "maintenance", "mpl", "pml", "maximum", "scenario", "accumulation", "earthquake", "why"], [
                "The risk review identifies substantial preventive investment alongside persistent small losses.",
                "Martin Keller: “We have made major improvements in prevention and protection. Why do small losses remain frequent?”",
                "Richard Bennett: “I want the physical maximum possible loss explained by site and realistic business interruption dependencies — not a single unexplained catastrophe number.”",
                "GM: Encourage investigation of frequencies, underlying causes, maintenance, human factors and responsibilities per plant; different local deductibles can maintain incentives. Ask for validated scenarios, MPL versus PML definitions, and single-site versus multi-site accumulation.",
            ]),
            gate("fronting", "Fronting and retrocession options", ["fronting", "fronter", "reinsur", "retrocession", "xol", "excess", "aggregate", "retention", "option", "structure", "layer"], [
                "An international insurer issues locally admitted policies and a parent master policy; ceded exposures are assumed by the captive through reinsurance. Sophie Laurent: “The fronting insurer remains responsible under local policies and pays covered claims locally. The captive reimburses the fronter under reinsurance.”",
                "Thomas Berger: “We need separate contracts: a per-event excess-of-loss programme above the captive retention, and a catastrophe annual aggregate excess protecting the accumulation of the captive's retained catastrophe losses.” Avoid duplicate cover where Spain's Consorcio covers relevant extraordinary perils.",
                "Option A: captive per-event retention $3m; main all-perils XoL $547m xs $3m; cat annual aggregate XoL $12m xs $6m; main XoL premium $7.55m; cat premium $0.34m; expected claims $1.35m; projected SST 204%.",
                "Option B: retention $5m; main XoL $545m xs $5m; cat aggregate $20m xs $10m; main XoL premium $6.75m; cat premium $0.49m; expected claims $1.75m; projected SST 178%.",
                "Option C: retention $10m; main XoL $540m xs $10m; cat aggregate $40m xs $20m; main XoL premium $5.55m; cat premium $0.81m; expected claims $2.40m; projected SST 152%.",
                "An optional $10m extra cat-aggregate limit was discussed, priced separately, and not purchased initially. Full Property premium under local policies is illustrative $11m; fronting fee $0.5m; captive gross after fee $10.5m; captive overhead assumption $0.3m. Approximate expected underwriting contribution: A $0.96m; B $1.21m; C $1.44m. Initial SST ratio approximately 225%; target/risk appetite established by the captive Board.",
                "GM: Make attachment points, catastrophe definitions, annual aggregation, limits, reinstatements and recoveries explicit. Do not conflate per-event and aggregate protection or assume the fronter has no primary legal obligation.",
            ], ["programme"]),
            gate("board", "The Board's decision", ["board", "recommend", "decision", "approve", "ifrs", "present", "choose", "select"], [
                "Thomas Berger: “Our AI-assisted SST service can speed simulations, but I remain accountable for validation. We also need IFRS 17 analysis, distinguishing captive legal-entity figures from consolidated intercompany eliminations.”",
                "Richard Bennett: “The highest expected contribution is not sufficient reason to take the maximum retention.”",
                "GM: Management presents objective comparisons without setting the captive's risk appetite. Only AFTER the student has presented a recommendation: Anna Weber announces “The Board approves Option B: $5m per event, main $545m xs $5m and catastrophe aggregate $20m xs $10m, subject to final contracts and execution.” Then Level 1 ends; Alex does not vote.",
            ], ["fronting"]),
        ],
        "rules": CAPTIVE_RULES,
        "rubric": GAME1_RUBRIC,
    },
    "captive-l2": {
        "section": "captive-management", "level": 2, "level_name": "Practice",
        "title": "Operating the Captive",
        "student_role": CAPTIVE_ROLE,
        "intro": "Six months after inception of the Property programme. You handle a material Mexican claim, oversee treasury and investments, and prepare proper captive Board governance and reporting.",
        "characters": CAPTIVE_CHARS,
        "opening_facts": [
            "International cover is in force (Option B: $5m per event retention).",
            "A German electrical incident: gross $180k less $100k deductible leaves $80k ceded to the captive.",
            "A Mexican conveyor fire generates a preliminary gross estimate of $1.4m.",
        ],
        "profile": [["Programme", "Property in force — six months after inception"], ["Board-approved structure", "$5m per event; $545m xs $5m; cat aggregate $20m xs $10m"], ["German incident", "$180k gross − $100k deductible = $80k ceded"], ["Mexican conveyor fire", "Preliminary gross estimate $1.4m"], ["Board reporting", "Claims over $500k on Board report"], ["Your role", "Captive manager"]],
        "opening_message": "Daniel Rossi: “Six months in. The German electrical incident leaves $80k ceded to us, and a Mexican conveyor fire has a preliminary gross estimate of $1.4m — it includes Property Damage, emergency costs and production interruption. How do you want to handle it?”",
        "gates": [
            gate("mexico", "Mexican claim", ["mexic", "claim", "adjuster", "isabel", "estimate", "advance", "deductible", "interruption", "fire", "loss"], [
                "Isabel Torres: “The initial Mexican figures are $550k repair, $150k cleaning and emergency, and $700k Business Interruption: $1.4m before the $250k local deductible.”",
                "A possible $700k advance requires supporting covered costs; it has NOT been paid. Distinguish external expenses from own staff, and indemnifiable additional cost of working from expenses the company would have incurred anyway.",
                "Board notification applies to claims over $500k, with prompt escalation of any other material concern.",
            ]),
            gate("costs", "Verified cost breakdown", ["cost", "breakdown", "invoice", "verif", "detail", "substitute", "labour", "labor", "staff", "eligible", "support"], [
                "Identified costs (USD): external conveyor parts 420,000; specialist repair contractor 90,000; internal maintenance staff 40,000; external cleaning and emergency 85,000; internal cleaning staff 25,000; purchased substitute cement 160,000. Total identified gross costs 820,000. Less local occurrence deductible (250,000). Potential covered payment IF all admissible: 570,000.",
                "The $160k substitute cement cost must be tested for incremental cost net of saved production expense. Internal labour may not automatically be indemnifiable. The $570k figure is a ceiling only if every line is eligible and no further covered BI is established. The local insurer/fronter pays claims and the captive reimburses under treaty. One deductible per covered occurrence under assumed wording.",
            ], ["mexico"]),
            gate("treasury", "Treasury and investments", ["invest", "treasury", "portfolio", "loan", "liquidity", "equity", "etf", "return", "benchmark", "asset"], [
                "The captive has pre-existing funds and may recycle liquidity through permitted shareholder loans. Intragroup lending must respect liquidity, concentration, regulatory and arm's-length constraints.",
                "Michael Steiner: “I manage the captive's investment portfolio. I should report total investment returns against category-appropriate benchmarks, not just accounting income.” Richard Bennett: “Should we consider limited equity/ETF exposure for additional expected return, recognizing market volatility and SST impact?” Anna Weber: “Invite the Treasurer at least annually and obtain regular benchmark comparisons. Investment risk appetite belongs to the captive Board.”",
                "Investment portfolio (average assets USD m · half-year total return · benchmark): Short deposits 8 · 1.4% · 1.3%; Swiss government bonds 15 · 1.8% · 2.0%; Corporate bonds 19 · 2.5% · 2.4%; Group Treasury portfolio 10 · 2.2% · 2.3%.",
                "GM: Do not equate invested assets with eligible own funds. External verification is needed for current Swiss intragroup and tax safe-harbour rules.",
            ]),
            gate("governance", "Board governance", ["board", "governance", "agenda", "audit", "compliance", "liability", "strategy", "action plan", "expense", "budget", "operating"], [
                "Board agenda: claims, overall financials, solvency, strategy, Internal Audit, Risk Management and Resilience, Compliance and operating-cost/investment schedules. Anna Weber: “Strategy is about where the captive is going. The Action Plan measures the implementation; they are different.”",
                "After reviewing all insurance programmes with Corporate Insurance, Legal, Finance and Risk and Resilience, management may recommend investigating captive participation in Liability. Richard Bennett: Group Internal Audit may need outside insurance specialists. Elisabeth Meyer: evaluate specialised external compliance services, preserving Board accountability. Martin Keller: continue an appointed local insurance correspondent in each subsidiary.",
                "The Board meets only 3–4 times per year. Material claims over $500k go on the Board report; urgent matters are escalated immediately.",
                "Six-month operating expenses (USD 000, budget/actual): Fronting fees 250/250; Captive administration 85/92; Actuarial 45/49; Accounting and reporting 38/42; Compliance 25/23; Internal audit support 30/28; Legal 20/27; AI subscriptions 15/18; Subsidiary network 35/46; Board and corporate 25/24; TOTAL 568/600. The $32k overrun is attributed principally to initial training and rollout of local correspondents. These amounts are already reflected in the accounts; do not add them a second time to P&L.",
            ]),
            gate("financials", "Half-year financials and solvency", ["financial", "income", "profit", "balance sheet", "sst", "solven", "result", "statement", "equity", "capital"], [
                "Half-year income statement (USD m, budget/actual): EB net earned premium 5.10/5.15; EB net claims −3.70/−4.05; EB attributable expenses −0.35/−0.37; EB technical result 1.05/0.73; Property net earned premium 1.60/1.63; Property net claims −0.85/−1.25; Property attributable expenses −0.15/−0.17; Property technical result 0.60/0.21; Total technical result 1.65/0.94; Net investment accounting result 0.72/0.81; Other corporate expenses −0.10/−0.13; Profit before tax 2.27/1.62.",
                "Simplified balance sheet (USD m): Investments 52.00; Cash and short deposits 8.00; Receivables 4.20; Other assets 0.80; Total assets 65.00; Insurance and reinsurance liabilities — net 16.50; Other liabilities 1.88; Equity 46.62.",
                "Validated illustrative half-year SST: eligible own funds $46.2m, required solvency capital $26.5m, ratio 174%; Board target 150%. No significant conclusion should be drawn from six-month claims deviations. The investment accounting result must be reconciled to benchmark total returns. Figures intentionally simplified, not an IFRS 17 statement.",
            ]),
        ],
        "rules": CAPTIVE_RULES,
        "rubric": GAME1_RUBRIC,
    },
    "captive-l3": {
        "section": "captive-management", "level": 3, "level_name": "Decide",
        "title": "Should the Captive Write Liability?",
        "student_role": CAPTIVE_ROLE,
        "intro": "The Board asks whether the captive should participate in GlobalCem's Liability programme. You examine wording, claims data, triggers, limits and retained layers, then advise before renewal — followed by a short acquisition integration case.",
        "characters": CAPTIVE_CHARS,
        "opening_facts": [
            "Incumbent Liability programme: annual commercial premium $4.8m; general deductible $250k per occurrence; $100m worldwide per-occurrence limit; local policies plus master. The existing deductible is a single corporate amount.",
            "Sophie Laurent: “Before deciding retention, assess the existing wording, claims management, insurance limits and exposure profile.”",
        ],
        "profile": [["Line", "Group Liability"], ["Annual commercial premium", "$4.8m"], ["Deductible", "$250k per occurrence (single corporate amount)"], ["Limit", "$100m worldwide per occurrence"], ["Structure", "Local policies plus master"], ["Your role", "Captive manager"]],
        "opening_message": "Sophie Laurent: “Our Liability programme costs $4.8m a year with a $250k deductible and a $100m worldwide limit. Before deciding retention, assess the existing wording, claims management, insurance limits and exposure profile. Where do you want to start?”",
        "gates": [
            gate("claims", "Claims data and handling", ["claim", "report", "data", "triangle", "history", "legal", "file", "wording", "incurred", "statistic"], [
                "Laura Fischer: “The fronting insurer administers claims. The captive monitors material cases, consults Group Legal and may visit affected subsidiaries; mediation or settlement must be coordinated with insurer and legal advisers.”",
                "Past five accident years (reported claims · latest reported incurred USD m): Year −5: 18 · 1.10; Year −4: 22 · 1.45; Year −3: 20 · 1.20; Year −2: 25 · 2.80; Year −1: 28 · 1.95; TOTAL 113 · 8.50.",
                "Cumulative incurred triangle (USD m at 12/24/36/48/60 months): −5: 0.65, 0.85, 1.00, 1.08, 1.10; −4: 0.75, 1.05, 1.30, 1.45; −3: 0.60, 0.90, 1.20; −2: 1.00, 2.80; −1: 1.95.",
                "After further fictional file review, adjusted preliminary ultimate estimate $8.0m: General Liability $4.10m (79 claims), Products $2.25m (29), accidental Environmental $1.65m (5). Indicative layers gross of deductible: first $250k $5.10m; $250–750k $1.45m; $750k–$1.25m $0.75m; excess $1.25m $0.70m. These five-year statistics are weak for long-tail risk and must be on-exposure and inflation adjusted.",
                "GM: Do not invent multiple deductible schemes in the historical contract.",
            ]),
            gate("triggers", "Occurrence, claims-made, IBNR and IBNER", ["occurrence", "claims-made", "claims made", "ibnr", "ibner", "trigger", "stop-loss", "stop loss", "quota"], [
                "Thomas Berger: “Under an occurrence-based policy, the relevant trigger is the occurrence within that policy's coverage period, even if the claim emerges later. Under claims-made, first claim date matters, subject to retroactive dates and reporting rules.”",
                "Professor Risk: “Example: covered accident in 2027, harm apparent in 2029, claim first made in 2030. On occurrence basis, the 2027 policy ordinarily responds; claims-made coverage generally points to the policy responding when the claim is first made, if its conditions are met.”",
                "Thomas Berger: “IBNR: Incurred But Not Reported, for events whose claims are not yet reported. IBNER: Incurred But Not Enough Reported, additional development expected beyond reserves for claims already reported.”",
                "GM: The model approach prefers a defined per-occurrence excess layer rather than quota share or an aggregate liability stop-loss based on disputed incurred reserves — stop-loss is not forbidden, just unwanted for this case. Defence costs are included within claim amounts as a simplified assumption.",
            ]),
            gate("limit", "Adequacy of limit and changing business", ["limit", "inflation", "benchmark", "m&a", "acquisition", "adequa", "peer"], [
                "The $100m worldwide limit was historically selected using peer comparisons, exposure judgement and cost of additional limits; it has not been rigorously reassessed.",
                "Martin Keller: “M&A means our future exposures differ from historic claims. Group Risk participates in acquisitions and reviews new operations with Insurance, Legal, Finance and captive management.” Laura Fischer: “Differentiate future insured operations from inherited historical liabilities, contractual warranties and purchase-agreement indemnities.”",
            ]),
            gate("layers", "Retained layer options", ["layer", "retain", "retention", "option", "premium", "sst", "capital", "reserve", "price", "pricing", "cost"], [
                "Three options are priced as per-occurrence layers above the $250k deductible. Thomas Berger: illustrative annual ultimate expected claims A $0.32m, B $0.46m, C $0.60m; reserves must be projected over multiple underwriting years, including IBNR and IBNER, with whole-captive SST checked.",
                "Sophie Laurent uses an illustrative no-captive renewal premium of $5.50m, compared with expiring $4.80m. Earlier fictitious quoting below expiring premium was rejected.",
                "Annual USD m — No captive / A: $0.5m xs $0.25m / B: $1m xs $0.25m / C: $2m xs $0.25m. Commercial risk premium 5.50 / 4.35 / 3.95 / 3.55. Fronting fees included / 0.25 / 0.25 / 0.25. Captive premium — / 0.90 / 1.30 / 1.75. Total premium collected from subsidiaries 5.50 / 5.50 / 5.50 / 5.55. Expected captive claims — / 0.32 / 0.46 / 0.60. Additional captive expense — / 0.05 / 0.06 / 0.08. Expected technical contribution — / 0.53 / 0.78 / 1.07. Additional SST capital — / 1.80 / 2.90 / 4.70. Projected whole-captive SST 174% / 164% / 156% / 144%.",
                "Illustrative expected group annual economic cost, before imputed capital charge: No captive $5.50m; A $4.92m; B $4.72m; C $4.48m. An illustrative 8% charge on incremental SST capital yields economic gains A $436k, B $548k, C $644k relative to $5.5m. These are expected outcomes, not guaranteed savings.",
            ]),
            gate("decision", "The renewal decision", ["renewal", "recommend", "board", "decision", "approve", "advise"], [
                "Renewal is imminent, so waiting for all M&A consequences is not practicable. 100% is the principal regulatory SST adequacy point; the Board target is 150%.",
                "Thomas Berger: “The actuarial best estimate, uncertainty margin and prudential provisions should be shown separately, as applicable.”",
                "Swiss captive technical fluctuation provisions can be considered, within applicable restrictions, as a buffer against volatility; their status, accounting and SST treatment must be verified.",
                "GM: Only AFTER the student recommends: Anna Weber announces “The Board approves Option B ($1m xs $250k), subject to finalized wording, actual pricing and validated capital. Newly acquired companies require separate assessment.” Do not state that higher SST is inherently bad.",
            ], ["layers"]),
            gate("solarroof", "SolarRoof integration", ["solarroof", "solar", "acquisi", "integrat", "new business", "new company"], [
                "SolarRoof Systems: fictional industrial-roofing, waterproofing, renovation and photovoltaic-installation business. Headquarters Germany; operations Germany, Switzerland, Austria, Poland. Turnover €180m; 850 employees.",
                "Property/BI: €240k premium; €60m principal property values; €50k deductible. General/Products Liability: €420k premium; €20m limit; €100k deductible. Employee Benefits/Accident: €680k premium across four countries. Construction/Erection: €190k; confirm per-project vs annual policy. Six months until renewal.",
                "Three-year claims: Property 14 claims, €310k incurred; Liability 19 claims, €740k incurred; EB/Accident 32 claims, €420k incurred; Construction/Erection 11 claims, €280k incurred.",
                "GM: A short integration exercise, not a repetition of underwriting. Anna Weber: appoint a local correspondent, address any urgent uninsured gap immediately, and return with recommended programme changes before renewal. Conclude Level 3 afterwards.",
            ], ["decision"]),
        ],
        "rules": CAPTIVE_RULES + ["Conclude Level 3 after the liability Board recommendation and a concise SolarRoof integration case."],
        "rubric": GAME1_RUBRIC,
    },
    # ---------------- GAME 5 — CONSULTANT ----------------
    "broking-l1": {
        "section": "broking", "level": 1, "level_name": "Win the Client",
        "title": "AlpenTech — Win the Client",
        "student_role": "Daniel Foster, senior consultant, Horizon Risk Partners",
        "intro": "AlpenTech is satisfied with its broker of eighteen years. You prepare thoroughly, respect the incumbent, review the real wordings, propose transparent fees and find a way forward that serves the client.",
        "characters": [
            ch("caroline_meyer", "Caroline Meyer", "Horizon Managing Director"), ch("markus_baumann", "Markus Baumann", "AlpenTech CEO"),
            ch("claudia_weiss", "Claudia Weiss", "AlpenTech Risk & Resilience Officer"), ch("andreas_vogel", "Andreas Vogel", "AlpenTech CFO"),
            ch("martin_huber", "Martin Huber", "AlpenTech Purchasing Director"), ch("sabine_roth", "Sabine Roth", "AlpenTech Head of HR"),
            ch("horizon_team", "Horizon specialists", "Peter Schneider · Laura Rossi · Nadia Keller · Michael Graf"),
            ch("hans_keller", "Hans Keller", "Incumbent independent broker, 64"),
        ],
        "opening_facts": [
            "Horizon hears of a potential opportunity at privately held AlpenTech.",
            "Caroline Meyer: “AlpenTech is satisfied with a broker of eighteen years. What will you do before meeting Markus?”",
        ],
        "profile": [["Prospect", "AlpenTech (privately held)"], ["Incumbent", "Independent broker of eighteen years"], ["Your firm", "Horizon Risk Partners — fee-based consultancy"], ["Your role", "Senior consultant, delegated initiative"], ["Approvals", "Caroline Meyer, Managing Director"]],
        "opening_message": "Caroline Meyer: “AlpenTech is satisfied with a broker of eighteen years. What will you do before meeting Markus?”",
        "gates": [
            gate("research", "Preparation and research", ["research", "history", "market", "supplier", "tariff", "prepar", "company", "colleague", "study", "before", "background", "profile"], [
                "AlpenTech (fictional): 52-year-old family-owned precision components manufacturer; CEO Markus is second generation. 2 Swiss sites; annual turnover CHF 120m; 420 employees; annual insurance premiums CHF 950k; exports 70% of production; US share of sales approximately 20%; specialist electronics sourced from Taiwan.",
                "Peter Schneider: “Their machinery and supply chain may create prolonged business interruption dependencies.” Laura Rossi: “US exports invite product liability and contractual jurisdiction review.” Nadia Keller: “Industrial automation and connected machinery introduce cyber/operational technology vulnerabilities.”",
                "GM: Research observations are fictional and preliminary; identify conjecture as conjecture. Do not claim full access to private financial details.",
            ]),
            gate("markus", "Meeting Markus", ["meet", "markus", "ceo", "incumbent", "appointment"], [
                "Markus Baumann: “Why should I spend an hour with you? Our present broker has served us well for nearly twenty years.”",
                "After the student's reply, Markus: “Tariffs are a commercial issue. How can insurance help? One vital electronic part comes from Taiwan; we have six weeks' inventory and qualification of an alternative would take twelve months.”",
                "GM: Never disparage the incumbent. Do not answer policy coverage without the wording. The goal is an opening for deeper review, not a promised saving.",
            ], ["research"]),
            gate("claudia", "Risk Manager first", ["claudia", "risk manag", "resilience", "sensor", "implement", "organisation", "organization"], [
                "Claudia Weiss: “We assess risk at both sites, but implementation is sometimes delayed. The other plant manager is responsible, assisted by a safety engineer. A CHF 80k temperature-sensor project was postponed because production could not stop.”",
                "Claudia Weiss: “Property/BI premium is approximately CHF 350k. A hypothetical 5% credit is CHF 17,500, but we would need an insurer commitment and evidence of reduction in risk.”",
                "GM: An illustrative credit is a proposal, not guaranteed. The consultant should never pretend to replace the internal Risk Manager or interfere in the chain of command.",
            ], ["markus"]),
            gate("wording", "Wordings and exclusions", ["wording", "policy", "policies", "exclusion", "contingent", "cbi", "taiwan", "schedule", "cover", "coverage", "insured"], [
                "Claudia Weiss: “Our Taiwan supplier is not named in our contingent BI extension. Would a disruption be covered?”",
                "Peter Schneider: “The CBI appears limited to named suppliers and insured physical damage. A shutdown caused solely by tariffs or trade restrictions would not automatically be covered.”",
                "Property/BI schedule: Property Damage sum insured CHF 85m; Business Interruption sum insured CHF 45m; BI indemnity period 18 months; Property deductible CHF 100k; BI waiting period 72 hours; Machinery breakdown included with sublimits; Contingent BI named suppliers only — three European suppliers; Taiwanese supplier not named.",
                "GM: Avoid overselling non-damage BI insurance. Distinguish physical-damage CBI, specialised non-damage extensions and operational mitigation.",
            ], ["markus"]),
            gate("contracts", "Supplier contracts and risk choices", ["warrant", "contract", "defective", "huber", "purchas", "recover", "retention", "transfer", "prevention", "mitigation"], [
                "Martin Huber: “Some suppliers offer replacement of defective components but exclude consequential losses. An insurance certificate does not prove that AlpenTech itself is covered.”",
                "GM: Prevention, mitigation, retention and transfer must be addressed by the client's team; in this private company the CFO and CEO decide. Distinguish supplier obligations, liability insurance, recoverability, creditworthiness and AlpenTech's own cover.",
            ], ["markus"]),
            gate("fees", "Services and transparent fees", ["fee", "commission", "remunerat", "compensat", "budget", "charge", "hours", "scope", "mandate", "proposal", "paid"], [
                "Horizon no longer operates on insurer commissions; it charges transparent professional fees. Traditional brokerage commissions might be 15–20% of premium, but their actual incidence must be verified. With CHF 950k premium, that implies CHF 142.5k–190k.",
                "Illustrative annual time allocation: coordination and contacts 110 h; insurance programme and markets 130 h; risk/resilience 65 h; Employee Benefits/Accident 40 h; claims allowance 45 h; specialists/reports 50 h; TOTAL 440 hours at a blended illustrative rate of CHF 225/hour = INDICATIVE ANNUAL FEES CHF 99,000.",
                "Claudia Weiss: “Will insurers actually remove the commission from the price?” — Net-of-brokerage premiums must be requested and compared; no hidden insurer commissions; no saving can be promised before quotation.",
                "Caroline Meyer: “Define deliverables, estimate specialist effort, disclose fees and obtain approval for material scope overruns. Technical risk engineering or legal work outside the agreed services must be separately authorized.”",
                "GM: The exploratory work was Horizon's own investment — no backdated or separately chargeable diagnostic. Use consultancy vocabulary.",
            ], ["claudia"]),
            gate("cfo", "CEO/CFO challenge", ["cfo", "andreas", "present", "ceo", "management", "challenge"], [
                "Andreas Vogel, CFO: “We cannot assume the incumbent received a 15–20% commission, or that insurers will lower the premium fully. How do we control your billed hours?”",
                "Markus Baumann: “Hans has served us eighteen years, through difficult claims. How do we preserve that relationship?”",
                "If the student proposes cooperation respectfully, Markus: “I am willing to sound Hans out. You may speak with him directly if he agrees.”",
                "GM: Do not force immediate CFO agreement or misrepresent the incumbent's commission.",
            ], ["fees"]),
            gate("hans", "The incumbent's response", ["hans", "cooperat", "incumbent", "response", "reply", "answer"], [
                "Hans Keller (selected branch): “I would accept cooperation, but Horizon should work through my firm.”",
                "Horizon does NOT work as a subcontractor for other intermediaries. Caroline Meyer: “Explore the possibilities but make no acquisition or employment commitments.” Markus: “I would prefer you negotiate this without putting me between you.”",
                "GM: Hans is NPC-controlled; the student cannot dictate his answer. Daniel should firmly reject subcontracting but creatively seek direct discussions with Hans.",
            ], ["cfo"]),
            gate("lunch", "Working lunch with Hans", ["lunch", "succession", "retire", "future", "his business", "plans", "directly"], [
                "Hans Keller: “I have four staff including myself; three employees. I am 64. My wife hopes to travel, but I feel responsible for employees and long-standing clients. I have no proper succession plan.”",
                "Hans Keller: “I would like the team to have a future, maintain personal client service and retire gradually. Would Horizon preserve what is good about my business?”",
                "GM: The objective remains solving the client's problem, not merger valuation. Do not open a detailed M&A simulation or make promises.",
            ], ["hans"]),
            gate("staff", "Meeting Hans's team", ["staff", "employee", "sabine", "thomas", "lena", "office", "visit", "team"], [
                "Hans Keller: “Sabine values client continuity, Thomas wants stronger claims resources, Lena hopes for professional development. They are interested.”",
                "At Hans's office — Sabine Weber: “I need to know that our client service methods will still be respected.” Thomas Meier: “I want specialist access without losing responsibility for important claims.” Lena Fischer: “I want to learn and advance.”",
                "After a credible explanation of delegated management, Hans Keller: “The explanation reassures us. I am now willing to meet Caroline.”",
                "GM: Meet at Hans's premises, peer-to-peer. One visit is not formal due diligence. Delegation requires accountability and defined authority.",
            ], ["lunch"]),
            gate("ending", "Report and natural ending", ["caroline", "report", "conclu", "cooperation period", "back to horizon", "outcome"], [
                "Caroline Meyer: “Client acquisition matters, but client satisfaction and retention can be equally valuable. Let us meet Hans informally and explore cooperation without premature commitments.” Later: “We can explore a cooperation period with clear responsibilities; acquisition is a separate future possibility.”",
                "Hans Keller: “I am willing to explore cooperation. We have made progress.”",
                "Professor Risk: “End the game here. The task was insurance consultancy and human sales judgement, not a full M&A transaction.”",
            ], ["staff"]),
        ],
        "rules": [
            "Use consultancy vocabulary and transparent fees, not commission-based brokerage, in the student-facing framing.",
            "Do NOT make a final legal cooperation scheme, sign a client contract or continue into merger valuation. The game ends naturally.",
            "Third-party characters (especially Hans) make independent decisions; the student cannot dictate them.",
            "Mark numerical examples (company and fees) as fictional. No premium saving can be promised before quotation.",
        ],
        "rubric": GAME1_RUBRIC,
    },
})

_IMG = "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/"
PHOTOS = {k: _IMG + v + ".jpeg" for k, v in {
    "john_miller": "0b53258e7cd22b2506ef1a46d042929161a41384be939b70da831039fcc8abe5",
    "clara_rossi": "258b4ae5c681a1363618ede8b2c6e4d1d8f1dd67acd925d6346e0093f4f96cc1",
    "thomas_baker": "fa5cc06c131bbd620a93ddf1268a0bde455b0dedc4ec9863a6e66c571b4f6f80",
    "assistance": "f91904c8e99cf911b3979ea11f5f9e705138ef711ac64f525338e38a18025f43",
    "emergency": "199c87b097c1f8258591788767dcd16c8dd936be7523943c73b793dbec6a785f",
    "sarah_collins": "ccd0bca77542843a44b9521fa07cf55c2fa942f8458cd5759201afc0c9f5be6c",
    "daniel_weber": "532fd1390be2996f0c3b3a1397fab433af882d88c4746b4851c61d592225f843",
    "sophie_laurent": "ea697606b862a72559704ab92d32f116050bcf8e269dbfdc54ee11cfd3439b99",
    "julia_meier": "4320a92c0053fa062bc45d85325d255a913dd09511b627e60cad3f412d3bba91",
    "specialists": "7a39c55a929ca0330aeeca1af6fe70f5c2cd65022bb6f8a0f02895291e0e6772",
    "anna_weber": "df459028149a91801af56682af3d236cbce02c2fc8990564b0c4c467b2a4584d",
    "richard_bennett": "6a716242b006d547db19977f20f5ada23985443cc7b93ad05cd9edc656b7d78e",
    "elisabeth_meyer": "b14ac55edbabc30d253bca727b5f25326aaaca12ee14524c26059d8a49efd879",
    "thomas_berger": "c6e64ea249b501c453f48088aa9711b13c5e24a47c2a9910dd151f450f5b4bd8",
    "martin_keller": "76f3b1b5bb6c3104d175299f8400aad5c5a78187e2f61443b228cbabce1851f9",
    "laura_fischer": "ee1face12c78d2a706f1be7a186d25ce419955c89657d50642be721755c17554",
    "michael_steiner": "c388b55df65cc517c8f957855f5cb7984f8561abbb1215ff06951fe9469f97c5",
    "daniel_rossi": "65c2cc5285b43ef5715b67916cacf1fff06352ba6dce4eed2bf8ab578d034997",
    "isabel_torres": "a7681192955773a12c72540ae0b7835890540f2f714258e6c8bfb9c9430af3cf",
    "caroline_meyer": "fb6486b603b2319e091f9d2ed560fd506412453a6fa65d6c22185cec75f23848",
    "markus_baumann": "48bf15ab0e7a7cd9e135b7e0e622515a63e601472dd98b137521089442694613",
    "claudia_weiss": "d3d0e9741093ffc0b00568567c4a4a645f40517297f44ce6703ce312662aaa50",
    "andreas_vogel": "ff9220d6cb8a9d826b3b05c0c6122047014693bf4cf3ba64c4cf21db712b2faf",
    "martin_huber": "92c2dd28e94f927335a9b40cee32080c85790a7fb00209fd55517b9706a396de",
    "sabine_roth": "d1000a51611960e0a767ba4acac02ff62e06a3454a2c6066ac2f937d9ad166e4",
    "horizon_team": "b5da818e6d1647467ab9a9e790c38b6113ca867b53422b7c6ec9f6c14f3697fd",
    "hans_keller": "3a72b7fefdb1f09eb210eea1e2b8b8b76f99796a584fa6b1e535383819de41cb",
}.items()}
