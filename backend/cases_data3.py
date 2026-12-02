"""Cases from the November 2026 master documents.
06 Corporate Risk Manager (crm.txt) · 13 International Assignment – Brazil (brazil.txt) ·
16 Claims Management – International Expansion (lossadj.txt) · 17 Risk Inspection (inspect.txt) · 19 NOVENTIS MGA (mga.txt).
All in /app/memory/sources/. Lab 18 (Reimagining the Insurance Company) has no master document yet, so it has no case.
"""
from cases_data import ch, gate

_I = "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/"
PHOTOS3 = {k: _I + v + ".jpeg" for k, v in {
    "crm_elisabeth": "41b2f810f35bf2c33be73bc08ca8532df64b051b6cdd06f524a8568e3c9ffaa6",
    "crm_thomas": "4a77fcfac47aac37dc14f1a59d069c6d907c64144412019af5ede86d12004aae",
    "crm_martin": "096442b225396d1c15d5452f744a6f1897a99d02582dc162b942e53c2a9971fd",
    "crm_andreas": "ac0a88d52acb8304592195585ddbb34338b23bf67558ab3c0c5de8504af8e9fa",
    "crm_claudia": "89b69457f15039d0001c6f48d0540e6dd70cd421c153b3189962ed2494b92463",
    "crm_sophie": "58c194e8d907446b466f3f3d31d39fa857a1392be23c434eff06bbd6a858e9a2",
    "crm_novak": "0dd0873c0eed6b8cf6521eab24974344c2e1f64993c3931c9f331e5da752932e",
    "crm_hartmann": "a80f12c50155c64065377ea52832435d2e75de623625883c374bc90a2a0812f8",
    "crm_viktor": "fc5866fc98102bec46809974c38ddec70288f85d23b615fbaff10dfccde52fd0",
    "crm_pavel": "2e3b6f6df9ef374c3b4d2407a6fb6ff11b9cc3faabd8d0fca6dbdece15307641",
    "crm_giulia": "fc6721b2d3cdd5c30b6440f2bef67834f1d04c9bb990e0f812b0fa727936dab9",
    "crm_carlo": "4ce9d5d942e403c3f8589aee8d83bbfce7885fd20bb71604b670920ff275ffde",
    "br_richard": "75d070bc2a5c006383cd039112c3b36ec1b0a2f20896905951cdfb4ec6ae3dfe",
    "br_helen": "1a0809db4ff376ec863e637deacd8f93b3a83a771357cc3424f0b3ef571e095e",
    "br_alex": "15d16cb761b33bfad63d8099893d80ee98854ac13df9e24fac375402cc1ebd19",
    "br_roberto": "eeaf175d1fe2410ccdbdf2c61f5ad02ba591c82a8f3a4d8f8881ce354d4839fa",
    "br_fernando": "9d95e95df3cebb74a92171774fae0147c63fe3ce7644a48a05e3958842d1b139",
    "br_beatriz": "6933483e2b0282c041a2c88769f2540abc0d70a56e6eb90b452491f0beb490f8",
    "br_carlos": "0525f6ed3987bfb982e5482884f219a354aa8f7034a04c55ce0ec6e9bbd4e5e9",
    "br_mariana": "ebc7dbeacd69b0eabab277771c7f5a60522114a5c0f02ea00c29e8ecdbeecfcb",
    "br_paulo": "05706d7a7916ab6745ac14668f75ae79b9dc6463513b25d4fa4d77283fe18502",
    "br_eduardo": "e59401d8cba45d43b2805a47a0df380640a9b4a53abc111552bb5cf71ac5968e",
    "br_lucia": "55d5c14c1e5ed21f814a82ca37e63e9fac62b64b59230571b0b483e32e6975d3",
    "la_consultant": "6cc90fb929a44335824a15ab321d4697ff939e3836402a4ce54ca6b791fe5daf",
    "ri_consultant": "00412338d4c40587b8a62c8ea0c998babf1f4d3669e485b0288a9433ff129821",
    "ri_network": "b9814634006164e47bd82b6895cbcf64e8f61576556aecad32f11b96e85e8afc",
    "mga_peter": "1f9cb498908656f95c88a5f4b1e2fb2f3988beb926740d43e7626afdb6405a36",
    "mga_professors": "a7fb55b2d7954ee08a22cd8c5f6cd5b6732ccc6e96a81e7cfbbbfa77769185d0",
    "mga_young": "458a992cc6d6b52b5b8759077ffdc26bed825739a1acb5a04863e2e48d200d69",
    "mga_philippe": "1ddbce7ebc8c118794f85b3b72e0dba5ac08f962b1e48f0df8a2bb08c478f4f9",
    "mga_elisabeth": "94eca00e567cbd087b39ef5aa120f88f4231775b70097a1e238ef15216f94ac8",
    "mga_martin": "203bafb25d22e6c850d98364119015483568b187bf5b47af42bfd610505a1ff9",
    "mga_christian": "1de0d2ef793b30643f72b8f797456d9122c91ea34a11e41035da06bff55edd9f",
}.items()}

# deterministic arithmetic from the NOVENTIS brief (kept out of the LLM)
_TECH = {"A — Existing platform": (60, [60, 70, 80], "eight weeks"), "B — Hybrid": (90, [42, 48, 54], "twelve weeks"), "C — Advanced hybrid": (155, [55, 60, 65], "eighteen weeks")}
TECH_TEXT = "; ".join(f"{k}: CHF {i},000 implementation; annual costs CHF {a[0]},000 / {a[1]},000 / {a[2]},000; total CHF {i + sum(a)},000; {w}" for k, (i, a, w) in _TECH.items())
_STAKES = {"Elisabeth": 400, "Martin": 350, "Christian": 250, "founders": 100}
STAKES_TEXT = "; ".join(f"{k} CHF {v},000 ({v / sum(_STAKES.values()) * 100:.1f}%)" for k, v in _STAKES.items())

CASES3 = {
    # ---------------- 06 Corporate Risk Manager ----------------
    "crm": {
        "section": "corporate-risk-manager", "level": 1, "level_name": "Zurich · Stuttgart · Brno · Turin",
        "title": "ALPINA Industries — The New Group Risk Manager",
        "student_role": "the newly appointed Group Risk Manager at ALPINA Industries",
        "intro": "Build trust and foster mature risk thinking across a multinational group — not a central inspection bureaucracy. Meet headquarters, visit Stuttgart in full, Brno and Turin in abbreviated form, write three short notes, then discuss them with the Group CEO.",
        "characters": [
            ch("crm_elisabeth", "Elisabeth Keller", "Group CEO"), ch("crm_thomas", "Thomas Berger", "Group CFO"),
            ch("crm_martin", "Martin Weber", "Insurance Manager"), ch("crm_andreas", "Dr Andreas Vogel", "Group Head of Engineering"),
            ch("crm_claudia", "Dr Claudia Steiner", "Group General Counsel"), ch("crm_sophie", "Sophie Baumann", "Group Head of HR"),
            ch("crm_novak", "Daniel Novak", "Group CIO"), ch("crm_hartmann", "Michael Hartmann", "Managing Director, Stuttgart"),
            ch("crm_viktor", "Viktor Moravec", "Managing Director, Brno"), ch("crm_pavel", "Pavel Beneš", "Deputy, Brno"),
            ch("crm_giulia", "Giulia Ferraro", "Managing Director, ALPINA Italia"), ch("crm_carlo", "Carlo Bianchi", "Chairman, ALPINA Italia"),
        ],
        "opening_facts": [
            "ALPINA Industries (fictional): Swiss multinational industrial group; approximately CHF 4.2 billion turnover, 12,000 employees and 14 manufacturing sites in 18 countries. Group management is based in Zurich. Figures are scenario anchors.",
            "Journey: HQ introductions → Stuttgart (full visit) → brief report → Brno → brief report → Turin → brief report → CEO meeting → conclusion. Three short notes (ideally ≤1 A4 page; bullets welcome) are the preferred deliverables.",
            "Every risk has an owner in operations or governance. The Group Risk Manager stimulates and coordinates; the function does not take over their decisions.",
        ],
        "profile": [["Group", "ALPINA Industries (fictional), Zurich"], ["Turnover", "≈ CHF 4.2 billion"], ["Employees", "12,000"], ["Sites", "14 manufacturing sites, 18 countries"], ["Your role", "Group Risk Manager (new)"], ["Deliverables", "3 short notes + CEO discussion"]],
        "opening_message": "Elisabeth Keller, Group CEO: “Welcome to ALPINA. Our departments are capable, but they don't always talk to each other about risk. I'd like you to meet the team here in Zurich before you visit our subsidiaries. Who would you like to see first?”",
        "assessment_mode": "debrief",
        "gates": [
            gate("hq", "Phase 1 · Zurich headquarters", ["headquarter", "hq", "zurich", "executive", "cfo", "coo", "hse", "board", "mandate", "silo", "meet", "introduc", "team", "investment", "eastern europe", "180"], [
                "Headquarters characters: Elisabeth Keller (Group CEO); Thomas Berger (Group CFO); Daniel Fischer (Group COO); Martin Weber (Insurance Manager); Dr Markus Reinhardt (Group Board Chair); Dr Anna Meier (Head of HSE); Sophie Baumann (Group Head of HR); Dr Andreas Vogel (Group Head of Engineering); Dr Claudia Steiner (Group General Counsel); Daniel Novak (Group CIO).",
                "Tensions: departments are capable but siloed; safety investments compete with production; a sizeable Eastern European investment (CHF 180m) is under Board consideration; the Group is exposed to climate, geopolitical, technological and cyber change.",
                "Governance: Group CEO and Executive Committee manage the Group; subsidiary CEOs and boards own local decisions; Group Board sets oversight and strategy; professional functions contribute expertise. The Risk Manager cannot simply instruct a subsidiary board to replace a managing director or approve an acquisition.",
                "GM: Do not turn this into a risk-policy lecture; no compulsory policy document. A single paragraph of risk judgment in major investment materials can be useful but is not mandatory.",
            ]),
            gate("threads", "Phase 1 · Optional threads", ["travel", "medical", "security assistance", "welfare", "benefit", "crocodile", "critical person", "key person", "absence", "ai", "succession", "retired", "expertise", "culture"], [
                "Optional threads: international travel medical/security assistance; employee welfare and benefits; critical-person absence (“crocodile clause”); AI's opportunities and the risk of not adopting AI; succession and retention of retired expertise; understanding cultures.",
            ]),
            gate("stuttgart", "Phase 2 · Stuttgart arrival", ["stuttgart", "travel with", "journey", "hartmann", "local management", "germany", "visit"], [
                "Travel from Zurich with Dr Andreas Vogel (Engineering) and Dr Claudia Steiner (Legal); their journey builds collegial trust and shows HQ expertise cannot substitute for local knowledge.",
                "Stuttgart: about CHF 620m annual sales; 1,600 employees; automotive 65%, industry/energy 35%; top five customers 55% of sales, largest 18%; proposed CHF 28m automated production line. Local characters: Michael Hartmann (Managing Director), Klaus Hoffmann (Plant Manager), Sabine Richter (Commercial Director), Dr Petra Schneider (HSE/Plant Security), Stefan Braun (Maintenance), Thomas Neumann (Procurement/Supply Chain).",
                "GM: Chronology — late-morning arrival and meeting with local management; discussions continue through lunch; factory tour in the AFTERNOON; resilience discussion near the end of the day; social dinner with Andreas and Claudia follows. Day two: procurement, suppliers, delivery obligations and IP. Never place the factory tour in the morning.",
            ], ["hq"]),
            gate("site", "Phase 2 · Site tour and recovery", ["tour", "factory", "machine", "line", "furnace", "inspection equipment", "recovery", "beyond repair", "resilience", "cyber", "replace", "backup", "plant"], [
                "17-year-old precision machining line: partially modernized, obsolete controls; repair stock exists, full replacement requires redesign/requalification. Discontinued-model heat-treatment furnace: partial backup capacity; long engineering and qualification lead times. Final inspection equipment: essential for customer release; substitute capacity limited.",
                "Operational protection is relatively mature, but recovery thinking is often “repair and replace” rather than “adapt, relocate, transfer capacity or redesign.” A cyberattack may stop interconnected production control, quality and planning simultaneously, with operational safety implications.",
                "GM: Local people must identify significant weak points and own practical mitigation; the Group RM should not specify a contingency for each of hundreds of machines. If the student skips the tour, permit it and adapt the information available.",
            ], ["stuttgart"]),
            gate("supply", "Phase 2 · Supply chain, legal and trade secrets", ["supplier", "supply", "procurement", "neumann", "sole source", "transport", "contract", "legal", "patent", "know-how", "intellectual", "trade secret", "source code", "university", "day two"], [
                "Procurement reviews ~850 active suppliers, ~70 strategic. Fictional rough stress scenarios: 4–6 weeks European supplier disruption: CHF 12–20m gross impact; Asian sole-source electronic component: 2–4 months, CHF 30–55m; transport disruption: 3–6 weeks, CHF 8–18m; multiple suppliers: 3–6 months, CHF 60–100m. Illustrative, uncertain estimates — not precise loss forecasts. Lost revenue is not lost profit.",
                "Some alternate sources are qualified, some only identified. One potential European alternative could require 6–8 weeks and initially supply about 40% of need; customer qualification may delay the switch.",
                "Legal/Engineering: aging proprietary control systems; source code and documentation rights; continuity terms in supplier agreements; mismatch between customer obligations and recovery capability. Stuttgart holds patents and valuable unpatented know-how. University partnerships bring publication/IP questions.",
                "GM: Evaluate access controls on their merits; never treat international student nationality itself as evidence of espionage.",
            ], ["stuttgart"]),
            gate("brno", "Phase 3 · Brno", ["brno", "czech", "viktor", "moravec", "attrition", "leaving", "young engineer", "informal network", "leadership style", "hr and it"], [
                "Abbreviated visit with Sophie Baumann (HR) and Daniel Novak (CIO); no repeat factory walkthrough. Brno: ~CHF 340m revenue, ~950 staff; growing operation with capable young engineers and innovation in automation, sensors, AI-supported quality controls. Technical risks (locally developed software, key-person dependence, cyber/access boundaries) are secondary to an organizational problem.",
                "Viktor Moravec, technically gifted Managing Director nearing retirement, has a strongly hierarchical and at times harsh style (the issue is his conduct, not his Moscow education). He believes demanding treatment prepares young engineers. Several promising people have left. An informal cross-functional network of younger staff works around the rigidity; governance/accountability can become unclear.",
            ], ["hq"]),
            gate("pavel", "Phase 3 · Confidential conversation with Pavel", ["pavel", "deputy", "private", "confidential", "transition", "succession", "retire", "research position", "one-on-one"], [
                "Deputy Pavel Beneš privately proposes a possible dignified transition: Viktor could take a Group research position while joining the Brno subsidiary board, with a new MD assuming operational leadership. This is an idea, not an approved plan; potential board interference and conflicts need consideration.",
                "GM: Student should distinguish observations from confidences and defer appointments to the CEO/appropriate boards. If the student discloses Pavel's remark carelessly, source trust and cooperation deteriorate.",
            ], ["brno"]),
            gate("turin", "Phase 4 · Turin", ["turin", "torino", "italy", "italia", "giulia", "decline", "automotive", "legacy", "capacity", "strategic"], [
                "ALPINA Italia: ~CHF 210m revenue versus CHF 390m eight years ago; ~620 employees versus 1,100; legacy automotive components and industrial engineering, shrinking demand and unused capacity.",
                "Giulia Ferraro, a capable younger Managing Director, joined to turn the company around but has little effective board/HQ support and is considering leaving — her resignation is NOT announced. Headquarters is heavily focused on M&A elsewhere and has not clarified Turin's strategic mandate.",
                "GM: Abbreviated visit; allow the learner to change the itinerary or decline a factory inspection.",
            ], ["hq"]),
            gate("carlo", "Phase 4 · The chairman and the options", ["carlo", "bianchi", "chair", "board", "novamech", "robotics", "acquisition", "partnership", "alliance", "diversif", "exit", "restructur"], [
                "Chairman Carlo Bianchi, a respected veteran of Turin industrial life, is cautious about ventures outside the traditional business and says the Board lacks confidence judging unfamiliar technologies.",
                "Giulia mentions a possible complementary robotics/automation company (“NovaMech,” fictional), perhaps €12–15m acquisition price plus capital needs — preliminary and unverified. Options include partnerships, minority investments, manufacturing alliances, diversification, restructuring or exit. The Board's industrial contacts, including younger entrepreneurs, could help; relatives' firms need conflict-of-interest safeguards.",
                "GM: The chairman gives a defensible, independent view and does not instantly agree. Respect confidentiality; do not turn private suggestions (e.g. an informal entrepreneurs' meeting) into public commitments.",
            ], ["turin"]),
            gate("ceo", "Phase 5 · CEO discussion", ["ceo meeting", "elisabeth", "report", "notes", "debrief with", "group coordination", "financing", "retention", "captive", "education", "board effectiveness", "retreat", "back in zurich", "back to zurich"], [
                "Elisabeth has read the short notes. She begins with a concrete concern (Turin or another issue the learner prioritized), challenges evidence versus inference — e.g. whether Giulia actually announced resignation — and decides what requires CEO/board attention.",
                "Possible topics, only if initiated: cross-functional risk appraisal meetings with local ownership and escalation only when warranted; risk retention and financing assessed by CFO, Treasury, Insurance and subsidiaries (no canned deductible, captive or reinsurance answer); prevention using existing Engineering, HSE, Maintenance and IT staff (sensors, drones, AI) without a new inspection bureaucracy; education broadened to risk judgment, resilience and recovery; board effectiveness through chairman-led strategic retreats.",
                "GM: If the student enters without all three notes, acknowledge the missing material; never fabricate reports. Conclude when the learner ends the meeting; optional playful line: the Group Risk Manager is “working to make my job redundant” — not required.",
            ], ["hq"]),
        ],
        "rules": [
            "All ALPINA facts are fictional scenario anchors. Respond to the learner's actual remark first; characters never ask a question and answer it themselves. One meaningful open prompt at a time; the learner decides when a conversation ends.",
            "Never force another factory tour after the student elects a strategic conversation or abbreviated visit. Avoid automatic flattery; executives have distinct, sometimes resistant opinions.",
            "Reveal information progressively; characters do not volunteer private motives, confidential personnel plans or unrevealed finances. Distinguish fact, estimate, opinion, hearsay, confidential discussion and approved decision.",
            "Let each character own their role (CIO digital controls, HSE safety, CFO capital, Legal contracts, MD strategy, boards oversight). If the student orders a subsidiary to replace its CEO, the board/CEO explains governance powers; trust may decline but can be recovered.",
            "A good decision can be to delegate, obtain more information, record disagreement, communicate discreetly or stop. Do not use the original player's choices as a model answer; keep technical detail subordinate to strategic risk judgment.",
        ],
        "rubric": ["Veracity / evidence", "Relevance", "Completeness", "Accuracy / judgment", "Collaboration", "Decisions and restraint"],
    },
    # ---------------- 13 International Assignment – Brazil ----------------
    "brazil": {
        "section": "international-assignment", "level": 1, "level_name": "Brazil",
        "title": "ALPINA Brazil — The Expatriate Assignment",
        "student_role": "a 35-year-old ALPINA headquarters manager offered an assignment in Brazil",
        "intro": "Richard offers you the prospective CEO role in São Paulo. Involve your family, prepare culturally, listen to local experts, and decide what the mission should really be — from first offer through to the return.",
        "characters": [
            ch("br_richard", "Richard", "Head of International Operations"), ch("br_helen", "Helen", "Group HR Director"), ch("br_alex", "Alex", "Your spouse"),
            ch("br_roberto", "Roberto", "CEO, ALPINA Brazil"), ch("br_fernando", "Fernando", "Deputy CEO & Commercial Director"), ch("br_beatriz", "Beatriz", "CUO"),
            ch("br_carlos", "Carlos", "CFO"), ch("br_mariana", "Mariana", "Claims"), ch("br_paulo", "Paulo", "Reinsurance"),
            ch("br_eduardo", "Eduardo", "Technology & Operations"), ch("br_lucia", "Lucia", "HR"),
        ],
        "opening_facts": [
            "You are 35 and have worked eight years at the Swiss headquarters of ALPINA Insurance Group, with underwriting, reinsurance and managerial experience. You speak English, Italian and some Spanish, but no Portuguese initially. Married to Alex, a marketing manager fluent in German, French, Italian and English; children aged seven and ten. Both spouses have previously lived abroad.",
            "ALPINA Brazil is a profitable, established wholly owned subsidiary in São Paulo, operating for about 25 years, with disappointing recent growth. Roberto has been CEO for 17 years and retires in nine months. All companies, characters and outcomes are fictional.",
        ],
        "profile": [["You", "35, 8 years at ALPINA HQ, Switzerland"], ["Languages", "English, Italian, some Spanish"], ["Family", "Alex (spouse), children aged 7 and 10"], ["Subsidiary", "ALPINA Brazil, São Paulo · ~25 years"], ["Current CEO", "Roberto · retires in 9 months"], ["Offer", "Prospective CEO role, 3 years"]],
        "opening_message": "Richard, Head of International Operations: “I'd like to offer you the prospective CEO role in Brazil for three years, succeeding Roberto in nine months. I'm not asking for a commitment — just your immediate reaction.”",
        "assessment_mode": "debrief",
        "gates": [
            gate("family", "01–02 · The offer and the family", ["wife", "alex", "family", "children", "kids", "spouse", "talk to", "home", "career", "school"], [
                "Alex is attracted to Brazil but has invested fifteen years in her career. She worries about schooling, friends, grandparents and the return after three years. She wants a family project.",
                "GM: Richard can offer an exploratory trip for both spouses, suggest meeting Helen and request confidentiality. Treat the spouse as a decision-maker, not a dependent; investigate work authorization and career continuity. If the family declines, explore alternatives or conclude respectfully.",
            ]),
            gate("package", "03 · Expatriate support", ["helen", "package", "support", "remuneration", "tax", "pension", "housing", "relocation", "benefit", "policy", "conditions"], [
                "Helen's standard package: remuneration, taxation, pension and social security, housing, schooling, medical and security support, relocation, language training, spouse support, annual home visits and repatriation.",
                "GM: Distinguish information gathering from premature negotiation; Helen can supply the policy, postpone individual negotiation until after the visit and offer contact with returned expatriates.",
            ]),
            gate("visit", "04 · Preparing the visit", ["visit", "trip", "prepare", "portuguese", "language", "mission", "consultant", "successor", "announce", "week"], [
                "Richard offers five working days and a weekend in São Paulo; Roberto can organize the professional programme. Language tuition can be arranged.",
                "GM: Roberto knows about the possible succession — avoid deception. Fernando may expect the CEO position. Help the student define an honest, non-threatening exploratory mission.",
            ]),
            gate("roberto", "05–06 · Roberto and the organization", ["roberto", "confidence", "trust", "succeed", "introduce", "organization", "arrive", "são paulo", "sao paulo"], [
                "Roberto's experienced team is wary of visitors with preconceived ideas. He sees value in international business, management development and Group integration. Fernando is an obvious candidate, but succession remains open.",
                "GM: The proposed role should be advisory, not supervisory; no parallel operational reporting structure. Any final assignment remains subject to approval.",
            ], ["visit"]),
            gate("team", "07–08 · Management team and Fernando", ["fernando", "management team", "meeting", "breakfast", "lost client", "capacity", "it approval", "cooperation", "strengths"], [
                "Fernando describes missed multinational business opportunities and unsuitable terms imposed by headquarters. At breakfast he cites six weeks to obtain capacity for a lost industrial client, eighteen months waiting for IT approval and one-way reporting with little cross-subsidiary learning.",
                "GM: Co-create findings; the student should avoid becoming a separate messenger or blame channel. Fernando can supply concrete examples and identify what Brazil contributes, including problems of local origin.",
            ], ["roberto"]),
            gate("functions", "09–14 · Underwriting, finance, claims, reinsurance, technology, HR", ["beatriz", "underwrit", "carlos", "finance", "capital", "exchange", "mariana", "claim", "paulo", "reinsur", "irb", "eduardo", "technology", "innovation", "lab", "lucia", "hr", "mobility", "integrat"], [
                "Beatriz: authorities ignore local expertise and results, engineering decisions made remotely, no knowledge sharing; visitors tend to teach rather than learn (some visiting specialists are very helpful). Carlos: capital allocation, CHF-based performance measurement distorted by exchange rates, imposed Group service charges.",
                "Mariana: a Swiss industrial client was promised a payment on account without local consultation. Paulo: Group reinsurance structure, retentions, cost allocation, facultative flexibility; IRB is an established Brazilian reinsurer, other local and international options exist (no market shares needed).",
                "Eduardo: Group core systems delay local innovations; he proposes Brazil as an innovation laboratory for controlled experiments, including AI, with safeguards. Lucia: proposes Brazilian executives going abroad for six to twelve months; warns some expatriates never truly integrate.",
                "GM: Acknowledging limits of expertise and gathering evidence is good practice. Distinguish organizational habits from nationality-based generalizations.",
            ], ["roberto"]),
            gate("report", "15 · The joint report", ["report", "present", "grievance", "consolidat", "headquarters reaction", "richard first"], [
                "Joint report strategic issues: International business; Underwriting authorities and CUO network; Finance (capital allocation, local-currency performance, Group service costs); Claims (local feasibility, protocols); Reinsurance (cost transparency, facultative flexibility, DIC/DIL); Technology (innovation laboratory); HR (reciprocal mobility); Management culture.",
                "GM: Roberto fears a catalogue of grievances will provoke defensive reactions. Frame issues as a Group opportunity and understand the audience first.",
            ], ["functions"]),
            gate("mandate", "16–19 · Family decision, HQ and the mandate", ["decision", "mandate", "authority", "purpose", "reporting", "role", "advisory", "three years", "executive committee", "why an expatriate", "one-page"], [
                "Alex has explored three schools, residential areas and professional contacts; she is willing in principle to go for three years but asks whether the student prefers a wider job in Switzerland. Richard independently sees fragmented HQ departments, weak reverse/horizontal knowledge transfer, responsibility without authority; he does not want an expensive reorganization and requests a one-page mandate (purpose, authority, relationships, evaluation).",
                "The Group CEO asks why three years in Brazil are necessary when visits, communications technology and AI are available.",
                "GM: Revisit family consent when the mission changes. A CEO route is acceptable — adapt authority and succession accordingly. Distinguish influence from executive authority.",
            ], ["report"]),
            gate("later", "20–24 · Arrival, succession, review and return", ["first three months", "month one", "succession", "fernando as ceo", "appoint", "board", "review", "twelve months", "evaluate", "return", "repatriation", "lessons", "learned"], [
                "If an advisory mandate is approved: three-year assignment with a twelve-month review. Six months later the local Board (five members) recommends Fernando as CEO but two directors have reservations (one: limited international experience; another values traditional social connections). The Board owns the appointment; the consultant does not organize or join Board deliberations.",
                "At twelve months: multinational coordination improved, the lab has two promising AI applications, two executives selected for Swiss assignments, a CUO network exists, market reports valued; finance and reinsurance issues remain. After two and a half years initiatives have spread to other subsidiaries and Richard discusses a future Group role.",
                "GM: Reveal these only as simulated time advances. Evaluate contribution through independent feedback and baseline comparison; scale learning, not uniform structures. End after the return discussion with a reflective debrief.",
            ], ["mandate"]),
        ],
        "rules": [
            "Guided open dialogue, one interaction at a time; wait for the student's reply. Never disclose reference responses or future developments in advance. Accept alternative defensible choices and adapt consequences.",
            "Keep personal preferences, fictional facts and real market or regulatory information distinct. Do not invent current market statistics.",
            "Track family readiness, language progress, proposed role, local trust, issues for HQ, reporting line, authority, governance boundaries and projects chosen by local management.",
            "Do not require a further career decision or an examination. Assess reasoning, respect for responsibilities and responsiveness to context, not matching sample answers.",
        ],
        "rubric": ["Family involvement", "Cultural intelligence", "Negotiating the mandate", "Listening to local experts", "Governance, management and advice", "Enabling others"],
        "fixed_learning_points": ["The success of an international assignment is not necessarily measured by what the expatriate achieves, but by what the expatriate enables others to achieve."],
    },
    # ---------------- 16 Claims Management – International Expansion ----------------
    "lossadj": {
        "section": "claims-expansion", "level": 1, "level_name": "International Expansion",
        "title": "From Regional Loss Adjuster to International Group",
        "student_role": "managing director of a Spain-based loss adjusting group",
        "intro": "Prepare the foundations for an ambitious expansion across Spain and Latin America — not a business plan. With an independent consultant, decide which classes, services, technologies, acquisitions and incentives fit your professional identity.",
        "characters": [ch("la_consultant", "Independent consultant", "Game Master · strategy adviser")],
        "opening_facts": [
            "Headquartered in Spain, with offices in Mexico, Brazil, Colombia and Argentina and partners elsewhere in Latin America. Serves SMEs through Spanish and multinational insurers, principally Property, Business Interruption and Combined Homeowners. Does not want to adjust motor claims. Fees are hourly. Wants to enter corporate insurance and follow clients internationally.",
            "The Board supports expansion, first into additional insurance classes and then other services; ambition: the leading loss adjusting group for Spain and Latin America within three years. A fund finances the company through equity and a credit line; executives own 40%. The Board has already approved expansion and a global budget. Spain is the testing ground.",
        ],
        "profile": [["Group", "Spain-based loss adjusters (fictional)"], ["Offices", "Spain, Mexico, Brazil, Colombia, Argentina"], ["Core lines", "Property, BI, Combined Homeowners"], ["Fees", "Hourly · no motor"], ["Ownership", "Fund + executives 40%"], ["Ambition", "Leader in Spain & LatAm in 3 years"]],
        "opening_message": "Consultant: “Good morning. Your Board has approved the expansion and a global budget — congratulations. Before we talk about new services, tell me about the firm: how would you identify unmet needs among your existing insurer clients?”",
        "assessment_mode": "debrief",
        "gates": [
            gate("strategy", "4 · Strategy and organization", ["insurer", "claims manager", "unmet", "meeting", "corporate", "captive", "risk manager", "network", "specialist", "subcontract", "lead", "executive", "cio", "cno", "recruit", "acquir", "acquisition", "minority", "control", "crocodile"], [
                "Consultant prompts, one at a time: identifying unmet needs among insurer clients; approaching corporate risk managers and captive owners; individual external specialists vs an integrated network; who leads innovation and network development; how to acquire new competencies; ownership and integration approach for acquisitions.",
                "GM reference (never display before the learner answers): informal advice-seeking meeting with 4–5 insurer claims managers (no prices or competitive coordination); inform risk managers without bypassing insurers, reinsurance captive appointments via the fronting insurer; permanent professional network led by a Group executive; two separate executives — Chief Innovation Officer and Chief Network Officer; recruit and/or acquire, Crocodile Clause for key experts, no rigid order of classes; acquire control, leave up to 25% to key managers, keep acquired names four years+ with “Member of … Group”.",
            ]),
            gate("inventory", "5 · Inventory of insurance fields", ["inventory", "classes", "fields", "liability", "marine", "engineering", "agricultur", "life", "cyber", "parametric", "which lines", "competenc"], [
                "Practical competency map (61 candidate fields): Property & engineering (residential, SME, large industrial property, BI, contingent BI, machinery breakdown, CAR, EAR, DSU/ALOP, electronic equipment, civil engineering, renewables, oil/gas/petrochemicals, mining, nuclear); Liability (general, product, recall/contamination, employers', PI, medical malpractice, D&O, environmental, construction/decennial); Marine, aviation & transport; Financial & special risks (cyber, crime, trade credit, surety, political, terrorism, K&R, IP, legal expenses, event cancellation, film, fine art/specie, misc. financial loss); Agriculture & natural resources; Life, accident & employee benefits — claims investigation; Alternative solutions (parametric, extended warranties, equipment performance guarantees).",
                "Motor is excluded from professional adjusting; technology may later cover it. Personal-lines claims investigation does not imply a general fraud investigation agency.",
            ]),
            gate("services", "6 · Initial service inventory", ["service", "before loss", "after loss", "survey", "continuity", "emergency", "forensic", "fraud", "salvage", "subrogation", "tpa", "outsourc", "repair", "reconstruction"], [
                "Initial catalogue (broader than the final strategy) grouped as: Before loss; Immediately after loss; During adjustment; Recovery and reconstruction; After settlement; Permanent insurer services (TPA, claims outsourcing, auditing, reserve reviews, run-off, repair networks, benchmarking, training, technology, international coordination, second opinions).",
                "GM: Let the learner review each area separately; later decisions supersede conflicting entries.",
            ]),
            gate("digital", "7 · Digital and information services", ["digital", "data", "companion", "intelligence", "app", "online", "follow", "anticipat", "catastrophe alert", "routing", "advance", "chatbot", "remote", "quality control", "platform", "software", "ai"], [
                "Topics: Claims Intelligence Companion (neutral data subscription); Live Claims Companion (online settlement tracking with role-based access); Claims Ready App (pre-loss documentation); claims anticipation after catastrophes; intelligent claims routing and advance payments; AI quality control of reports; comprehensive software platform.",
                "Routing reference table — 1 Simple: automatic advance if eligible, insurer completes settlement; 2 Intermediate: automatic advance if eligible, refer to insurer and adjuster; 3 Major: no immediate automatic advance, refer to insurer and adjuster. The insurer agrees payment authority and limits; no invented thresholds. A recalled “55 days” figure for simple claims is anecdotal, not a verified benchmark.",
                "GM reference (after the learner answers): AI quality control stays internal with adjuster sign-off; full platform not a priority; partner rather than build for anticipation; reinsurer access only at explicit cedant request; no expensive proprietary cost indices.",
            ]),
            gate("professional", "8 · Professional services: decisions and boundaries", ["portfolio review", "second opinion", "education", "training", "video", "salvage", "subrogation", "recover", "tpa", "international coordination", "access fee", "mobiliz", "surveyor", "valuation", "replacement value", "reinsurer", "wording", "cost index", "fraud", "expert witness", "arbitration", "secondment", "temporary"], [
                "Seventeen questions: portfolio review; business continuity; education; salvage; subrogation; TPA; international coordination fee; catastrophe mobilization guarantee; risk surveyors; pre-loss asset valuations; reinsurer access; product intelligence; cost indices; fraud agency; parametric verification; expert witness; temporary claims support.",
                "GM reference log (facilitator only): Core — multiline adjusting excluding motor, coverage/valuation/quantification/reserves/cause, remote assessment, salvage valuation, documenting subrogation, catastrophe mobilization when available. Excluded — motor adjusting, individual second opinions, direct industrial recovery/procurement/reconstruction, salvage sales, pursuing recoveries, pre-loss valuations, direct reinsurer disclosure, proprietary cost indices, fraud investigation, standalone parametric verification, expert witness. Deferred — TPA, integrated platform, separate tech company. Marketing — free short loss videos, international coordination without access fee. Accept other defensible decisions.",
            ]),
            gate("fees", "10 · Remuneration", ["fee", "hourly", "price", "pricing", "remunerat", "billable", "subscription", "licence", "license", "per-claim", "revenue share"], [
                "Professional fees: benchmark major competitors before changing hourly fees; examine fixed fees, complexity-based scales, hourly caps and service agreements; avoid discussing sensitive pricing jointly with competing insurers or adjusters.",
                "Digital pricing hypotheses (not approved tariffs): subscriptions for intelligence/early warning, insurer licences for Claims Ready, per-claim fees for routing, pay-per-use for survey tools, margins/revenue shares for distribution.",
            ]),
            gate("research", "11 · Market intelligence before a business plan", ["business plan", "market", "research", "study", "evidence", "country", "competitor", "legal status", "licens", "insurtech", "talent", "size"], [
                "Research areas: A market size; B international competitors; C local adjusters; D insurer attitudes; E gaps; F potential income; G entry mode; H candidates; I country context; J legal status; K insurtech; L talent (consultant addition).",
                "The two new executives own the research (CNO professional/network; CIO technology), Spain is the laboratory; existing local teams are consulted selectively. AI-assisted public research with source verification; no country ranking or hypothetical revenue figures required.",
            ]),
            gate("governance", "12 · Governance and incentives", ["board approval", "budget", "governance", "equity", "option", "incentive", "share", "dilution", "align"], [
                "No additional Board approval needed for the preparatory budget: global budget and ambition already approved; management reports progress and expenditure; major transactions follow approval rules.",
                "Equity incentives: the Board discusses shareholder participation before recruitment; both executives invest a small amount immediately and receive options exercisable over three years at prices to be defined. Board/shareholders determine percentages, dilution, exercise prices and departure terms.",
            ]),
            gate("swot", "13 · Final exercise — SWOT", ["swot", "strength", "weakness", "opportunit", "threat", "final"], [
                "Reference SWOT (hypotheses): Strengths — Spain/LatAm presence, insurer relationships, funding and supportive Board, management ownership, Property/BI expertise, professional identity, clear ambition. Weaknesses — competency gaps, modest brand, key-person dependency, hourly model, limited tech commercialization, two executives not yet recruited, acquisition integration and overstretch, management adapting to new size, continuous training need. Opportunities — fragmented markets, specialist acquisitions, Spanish clients abroad, AI/insurtech, vendors needing distribution, faster settlement demand, claims intelligence, tools for smaller players, learning organization. Threats — international competitors, insurer-owned technology, vendors bypassing the Group, talent shortages, political/economic instability, FX, excessive acquisition prices, cyber/confidentiality, automation reducing assignments, knowledge obsolescence.",
                "GM: Treat it as a living instrument. End after the SWOT review: summarize decisions and rationale, including disagreements with the consultant. Do not request a business plan or launch a second part.",
            ]),
        ],
        "rules": [
            "The Game Master is an independent consultant. Ask ONE question at a time and wait. Never display reference answers before the learner responds. Acknowledge corrections, adapt, and never force agreement with the reference dialogue.",
            "Treat decisions as provisional when evidence is missing. Do not invent current market statistics, vendor capabilities or financial forecasts. Crawford & Company is a benchmark, not a model to copy.",
            "Maintain a decision log in the conversation: topic, decision, rationale, status (core, commercial, marketing, internal, deferred, excluded or open). Allow revisiting earlier choices. No exam, no compulsory score, no Part II.",
        ],
        "rubric": ["Professional independence", "Commercial realism", "Disciplined sequencing", "Innovation", "Management", "Awareness of uncertainty"],
    },
    # ---------------- 17 Risk Inspection ----------------
    "inspection": {
        "section": "risk-inspection", "level": 1, "level_name": "Continuous Risk Intelligence",
        "title": "From Traditional Surveys to Continuous Risk Intelligence",
        "student_role": "Managing Director of a young Spanish risk engineering firm",
        "intro": "Your seven-engineer company inspects Property/BI risks and is preparing to expand into Latin America and build technology. Across ten sessions you decide on people, remote inspection, drones, AI reporting, self-inspection, implementation and an international partner network.",
        "characters": [ch("ri_consultant", "Independent consultant", "Game Master"), ch("ri_network", "Network Manager", "Latin America network development")],
        "opening_facts": [
            "A Spanish limited company founded three years ago by three engineers. Ownership: private investors and families 30%, management 30%, business angels 40%. Seven engineers providing Property/Business Interruption risk inspections, including earthquake construction and flood protection expertise.",
            "The company is preparing to expand into Latin America and develop its technological capabilities. All partner and client situations are fictional.",
        ],
        "profile": [["Company", "Spanish SL, founded 3 years ago"], ["Team", "7 engineers"], ["Ownership", "Investors/families 30% · management 30% · angels 40%"], ["Expertise", "Property/BI · earthquake · flood"], ["Ambition", "Latin America + technology"], ["Your role", "Managing Director"]],
        "opening_message": "Consultant: “Thank you for having me. Before we talk about Latin America or technology, describe your organization for me — its ownership, its expertise and where you want to take it.”",
        "assessment_mode": "debrief",
        "gates": [
            gate("s1", "Session 1 · Your company and people", ["management", "growth", "organize", "hire", "shareholder", "equity", "retention", "partner", "family", "families", "travel", "away from home", "safety", "women"], [
                "Prompts: organizing growth without distracting engineers from client work; whether making specialists shareholders improves retention; retaining engineers who spend much time away from home.",
                "GM reference (after the learner answers): two new management colleagues — network development in Latin America and technology; the Board approves a development budget. Do not turn the company into a partnership indiscriminately. Consider families; assess difficult assignments and personal safety, including specific risks women engineers may face.",
            ]),
            gate("s2", "Session 2 · The existing business model", ["value", "independent", "client", "pricing", "lump", "incentive", "observatory", "technolog", "esg", "risk companion"], [
                "Prompts: value of an independent risk inspection; aligning commercial terms with better services; benefiting from new industrial technologies.",
                "GM reference: the client's engineers remain responsible for the premises — inspection is an additional independent assessment. Lump-sum arrangements and client incentives; existing mission budgets and annual programs. A Technological Observatory, Risk Companion integration, joint marketing and common partner education; ESG where relevant.",
            ]),
            gate("s3", "Session 3 · Remote guided inspections", ["remote", "video", "guided", "sme", "small enterprise", "physical", "sufficient", "evidence"], [
                "GM reference: remote checks complement physical visits; not adequate for all risks. SME guided remote inspection (with drone support where appropriate) can open a market — accumulate about one year of survey experience before standardizing. An engineer decides whether more information or a physical visit is needed; the insured remains responsible for its own risk management.",
            ]),
            gate("s4", "Session 4 · Drones and thermal imaging", ["drone", "thermal", "imaging", "operator", "equipment", "camera"], [
                "GM reference: use qualified local drone operators where practical; assess permissions, safety and suitability. Use imaging only when it adds meaningful information; do not make expensive technology a universal requirement. Share findings via the Observatory; human engineers interpret the evidence.",
            ]),
            gate("s5", "Session 5 · Satellite and geographical information", ["satellite", "geograph", "gis", "flood map", "earthquake", "hazard", "loss estimate", "bi estimate", "scenario analysis"], [
                "GM reference: use satellite/geographical information for site exposure and integrate it into existing tools. The insured remains responsible for loss and BI estimates; an optional Assisted Loss Scenario Analysis on an hourly basis, clearly distinguishing assistance from responsibility for the figures.",
            ]),
            gate("s6", "Session 6 · AI-assisted survey reports", ["report", "ai", "artificial", "write", "draft", "executive summary", "stories", "debrief"], [
                "GM reference: standardize the report structure incl. an executive summary under one page; AI organizes observations, challenges assumptions and suggests recommendations; the engineer controls final content and retains professional responsibility. Maintain human debriefs and “Stories from the Field”.",
            ]),
            gate("s7", "Session 7 · AI professional assistant", ["assistant", "sell", "internal", "knowledge", "briefing", "on-site", "in front of clients", "colleague", "kiss", "personaliz", "education"], [
                "GM reference: keep the assistant inside the company and partners (selling creates maintenance burden and danger if information is wrong). AI identifies reusable report material; one HQ engineer periodically reviews what to incorporate; protect confidentiality. Proactive mission briefings. On site, first ask the accompanying engineer, then explore the assistant jointly. KISS: direct contact with colleagues. Personalized learning; no decision on mandatory training.",
            ], ["s6"]),
            gate("s8", "Session 8 · Evolution of the business model", ["productivity", "monitoring", "between visits", "diversif", "bank", "fund", "self-inspection", "self inspection", "restaurant", "pilot", "prototype", "automat"], [
                "GM reference: generalize pre-inspection budgets and annual inspection lists. Don't impose continuous monitoring — most clients have their own engineering departments; keep a consultation line. Recruit a commercially capable engineer to canvass industrial companies, banks, funds. Self-inspection for small businesses benefits owners and insurers; only the owner communicates results to the insurer. Pilot: an engineer builds the dialogue with ChatGPT without programming and tests it at his favourite restaurant, with consent and data safeguards. Every report requires engineer validation.",
            ]),
            gate("s9", "Session 9 · Implementing the transformation", ["implement", "chief ai", "structure", "priorit", "program", "budget", "approval", "measure", "success", "adoption", "refuse", "tools"], [
                "GM reference: no Chief AI Officer — Network and Technology managers already hired. Invite tech-enthusiastic engineers (Latin America via Teams), hear their ideas first; the Technology Officer develops the program and presents use of the Board-approved budget (split between network and technology). Technology is medium-term; first results after a year; show the Project Development Program slide. Announce the meeting six months ahead; ask each engineer for positive and negative experiences; ultimately the company may not work with engineers who refuse essential tools once demonstrated and supported.",
            ]),
            gate("s10", "Session 10 · Building an international network", ["network", "country", "countries", "latin america", "brazil", "mexico", "colombia", "chile", "argentina", "trip", "mission", "exclusiv", "commission", "culture", "exchange", "network manager"], [
                "Simulated preliminary overview (scenario assumptions, not verified research): Brazil – diversified industry and Portuguese-speaking capability; Mexico – manufacturing and cross-border programs; Colombia – energy, food and Andean opportunities; Chile – mining and natural hazards; Argentina – agribusiness and energy.",
                "After the first trip (scenario): two Brazilian companies are complementary; Mexico offers established insurance contacts; Colombia shows interest in technology; Chile has mining specialization but limited initial interest; Argentina offers established local clientele. Provisional recommendations.",
                "GM: The Network Manager now speaks directly. Reference ideas (after the learner answers): use the Spanish multinational's inspection program to accompany partner engineers (a quarter well spent); same integrity and quality, adapted behaviour; agree the basis of collaboration before remuneration; voluntary tool trials, evaluate after six months — partners are not subsidiaries; no universal exclusivity rule; MD accompanies the next trip; cultural curiosity (wife invited if she wishes, local authors such as Jorge Amado, Borges, Cortázar, Isabel Allende, Gabriela Mistral); engineer exchanges on real assignments.",
            ]),
        ],
        "rules": [
            "A guided dialogue, not an examination. Present one decision at a time; the learner decides and receives a constructive response before the next question. Never reveal reference responses in advance; accept other defensible strategies.",
            "Carry forward the student's decisions, especially budget, partner autonomy, confidentiality, human professional responsibility and the scope of services. Use simulated companies only; no claims about real named organizations.",
            "Avoid unnecessary committees, policies or complex scoring. Preserve the partner/subsidiary distinction; do not impose exclusivity, fees, common technology or an investment sequence. If an answer is ambiguous, ask one focused question.",
            "At each session close, briefly summarize the learner's decisions. At the end, give qualitative feedback and a management roadmap; no marks.",
        ],
        "rubric": ["KISS and experimentation", "Professional dignity", "Collective intelligence", "Client respect", "Entrepreneurship", "Delegation", "International management", "Human development"],
        "fixed_learning_points": ["Technology allows us to share knowledge. Human relationships create the willingness to share it."],
    },
    # ---------------- 19 NOVENTIS MGA ----------------
    "mga": {
        "section": "noventis-mga", "level": 1, "level_name": "Creating an MGA",
        "title": "NOVENTIS — From Idea to WHY NOT?",
        "student_role": "the internationally experienced co-founder of a new Swiss MGA",
        "intro": "You and Peter, two recently retired insurance executives, create an independent Zurich MGA serving brokers and multiple capacity providers. Research, meet brokers, weigh technology and finance, face investors and shape a board with a shared entrepreneurial spirit.",
        "characters": [
            ch("mga_peter", "Peter", "Co-founder · Swiss market"), ch("mga_professors", "The professors", "Weber (St. Gallen) · Meier (ZHAW) · Baumann (Lucerne)"),
            ch("mga_young", "Seven young specialists", "Research teams"), ch("mga_philippe", "Philippe", "Retired reinsurer · mentor"),
            ch("mga_elisabeth", "Elisabeth", "Prospective investor"), ch("mga_martin", "Martin", "Prospective investor · tech entrepreneur"),
            ch("mga_christian", "Christian", "Prospective investor · former private banker"),
        ],
        "opening_facts": [
            "You and Peter are recently retired insurance executives. Peter knows the Swiss market; you bring international insurance and reinsurance experience, including US excess and surplus lines.",
            "All NOVENTIS characters, meetings, quotes, market reactions, indicative financial figures and commitments are fictional. Real institutions are settings, not verified partners. Regulatory statements and name clearance need independent verification.",
        ],
        "profile": [["Venture", "Independent Swiss MGA (fictional)"], ["Base", "Zurich"], ["Founders", "You + Peter"], ["Distribution", "Brokers"], ["Risk carriers", "Multiple capacity providers"], ["Your role", "International co-founder"]],
        "opening_message": "Peter: “We've both had good careers — and now we have time. But I don't want to build just another insurance company. Where do we have a genuine opportunity?”",
        "assessment_mode": "debrief",
        "gates": [
            gate("idea", "01 · Idea and regulatory discovery", ["opportunit", "e&s", "excess", "surplus", "niche", "difficult", "sme", "affinity", "carry risk", "mga", "finma", "regulat", "intermediary", "legal structure", "ag", "lawyer"], [
                "The founders do not intend to carry insurance risk: a Zurich-based MGA serving brokers with multiple capacity providers. Use the E&S mindset without importing the US legal structure; focus on difficult conventional risks, special SME solutions, affinity groups, innovative products, selected professional services. Compete on speed, precision, creativity and service, not price. Switzerland is a laboratory; Europe only after consolidation.",
                "Regulatory discovery: first consult public FINMA information and use AI for a preliminary regulatory map — tied vs untied intermediary status, delegated underwriting and claims authority, qualifications, insurer oversight, legal structure. A Swiss AG is provisional. Any cell captive service would concern foreign structures. Legal validation before launch; not definitive law.",
                "GM: Do not immediately appoint a lawyer, hire or buy software. Encourage low-cost exploration and KISS.",
            ]),
            gate("research", "02 · Research before committing capital", ["research", "universit", "professor", "st. gallen", "st gallen", "zhaw", "lucerne", "student", "study", "lunch"], [
                "Three briefs: University of St. Gallen — Prof. Andreas Weber: difficult Swiss risks, exclusions and deductibles, interviews with eight SMEs and four corporations; CHF 6,800. ZHAW — Prof. Claudia Meier: administrative outsourcing, existing MGA platforms, modular and agentic AI architecture, four languages, broker integration, European readiness; CHF 9,500. Lucerne University of Applied Sciences — Prof. Michael Baumann: European MGA models, volumes and economics; CHF 4,200. Total CHF 20,500; four to five weeks; one-A4-page summary each.",
                "GM: Play professors individually; let the learner negotiate scope, price and outputs; reveal findings only after the assignment is agreed.",
            ], ["idea"]),
            gate("brokers", "03 · Brokers and capacity", ["broker", "kessler", "aon", "qualibroker", "capacity", "lloyd", "insurer", "delegated", "authority", "exclusive"], [
                "Kessler: Thomas — co-development; Markus — recycling plants improved after fires, non-damage BI, utility interruptions; Barbara — malpractice, AI consultancy PI, US exports, pollution; Daniel — SME cyber/crime package, possible portfolio rewrite; Christian — taxis, motorcycles, delivery fleets, telematics. Opportunities, not booked premiums.",
                "Aon: Robert — large corporates generally well served; Helen and Martin — services for captive/cell captive structures (insufficient to justify dedicated captive specialists initially). Qualibroker: Stefan — fast claims, broker IT integration, data sharing.",
                "Swiss insurers and Lloyd's capacity: preliminary reactions encouraging, but NO firm binding capacity agreements. GM: interest is not a signed agreement; let the learner prioritize.",
            ], ["idea"]),
            gate("young", "04 · Seven young specialists", ["findings", "anna", "lukas", "julia", "david", "sophie", "laura", "felix", "young", "specialist", "results", "hire", "employ"], [
                "St. Gallen — Anna: start with difficult conventional risks and selected deductible solutions; ordinary profitable business supports innovation. Lukas: service quality and claims speed; broker-branded prevention services. ZHAW — Julia: distinguish parametric, small rapid, technical and complex claims. David: compare existing platform, hybrid and agentic-first on three-year cost. Sophie: AI assistants vs cooperating agents vs orchestration. Lucerne — Laura: European models suggest sector specialization. Felix: minimum viable organization, financial scenarios, investor profiles.",
                "GM: Consider discrete consultancy assignments before permanent employment; do not promise seven jobs. Students may disagree with criticism intelligently.",
            ], ["research"]),
            gate("tech", "05 · Technology as an enabler", ["technology", "platform", "hybrid", "vendor", "offer", "claudia", "it", "software", "agent", "build"], [
                "Illustrative three-year comparison: " + TECH_TEXT + ". Claudia provisionally prefers B, subject to security, data rights, interfaces, contracts and supplier cooperation. Four languages (German, French, Italian, English).",
                "No production experiments; no prototypes before business priorities and vendor bids. Human accountability remains essential for delegated underwriting and claims. A university agreement does not eliminate the need for guaranteed operational support. Offers are invented, not current quotations.",
            ], ["research"]),
            gate("finance", "06 · Financial scenarios and the name", ["financ", "capital", "raise", "500", "million", "scenario", "premium", "break-even", "breakeven", "model", "name", "noventis", "salary"], [
                "Raise options: cautious CHF 500,000 or ambitious CHF 1 million. Founders manage jointly for the first six months without salary, expenses reimbursed when financed.",
                "Three-year illustrative model (CHF thousands): A — premiums 2,500 / 5,000 / 8,000; contribution 300 / 600 / 960; expenses 420 / 520 / 650; operating result –120 / 80 / 310. B — premiums 4,000 / 9,000 / 16,000; contribution 480 / 1,080 / 1,920; expenses 650 / 850 / 1,200; operating result –170 / 230 / 720. Contribution 12% of premiums. Premiums 30% lower, expenses unchanged: A –210 / –100 / 22; B –314 / –94 / 144. Operating results, not cash flows; investor presentation targets annual break-even by year three.",
                "Seven students propose ALTERIS, RISKBRIDGE, SIMPLIA, NEXORA, NOVENTIS, MERIDIA and PRAGMA; NOVENTIS selected as working name subject to trademark and domain clearance.",
            ], ["young"]),
            gate("investors", "07–09 · Investors: preparation and questions", ["investor", "philippe", "insurangels", "pitch", "presentation", "slides", "vote", "b-share", "dividend", "board", "question", "competitor", "copy", "succession", "crocodile", "withdraw", "hundred days", "select"], [
                "Philippe challenges the 90% payout, asks about founders' voting control, governance, conflicts and succession; distinguishes an insurer representative from an independent director; is interested in joining, subject to investors and his InsurAngels role. Founders seek two or three long-horizon investors; B-shares with five votes; normal salary plus result-related bonus.",
                "Five-slide deck: 1 Insurance can be simpler; 2 We have done our homework; 3 Efficiency is our advantage; 4 Two routes to market (CHF 500,000 or 1 million; break-even target by year three); 5 Build a profitable business. Eight to ten minutes; one-page summary distributed after the talk and before questions.",
                "Investor meeting in Zurich: eighteen participants; seven ask questions in turn — Elisabeth (which scenario?), Martin (if a major insurer copies your technology?), Christian (investor powers?), Catherine (succession), André (carrier withdraws?), Robert (first hundred days), Thomas (whom would you select?). GM: pause after EACH question for the learner's answer; do not guarantee favourable reactions.",
                "Afterwards five investors express interest; ten simulated days later Elisabeth, Martin and Christian make contact; André and Thomas do not.",
            ], ["finance"]),
            gate("shareholders", "10–11 · Three prospective shareholders", ["elisabeth", "martin", "christian", "shareholder", "ownership", "stake", "percent", "golf", "dinner", "brainstorm", "20%", "80%"], [
                "Elisabeth — CHF 400,000, retired insurance executive, wants a Board seat, no operational role; proposes Board creativity. Martin — CHF 350,000, technology entrepreneur, wants to meet Claudia, challenges continuity if student-built agents fail; interested in a Board seat, not unofficial IT director. Christian — CHF 250,000, former private banker, wants dividends, transparency, quarterly updates; not another directorship.",
                "Provisional economic interests: " + STAKES_TEXT + ". Total CHF 1.1 million including CHF 1 million external funding. Five votes per B-share alone does not establish majority control at this split — an open legal design issue, not validated.",
                "GM: Amounts are provisional expressions of interest. The informal golf-club evening reveals chemistry; do not turn it into a formal Board meeting or approve new projects.",
            ], ["investors"]),
            gate("final", "12 · The final meeting: WHY NOT?", ["final meeting", "ten-year", "ten year", "ambition", "never become", "principle", "trap", "slogan", "motto", "think", "why not", "culture"], [
                "One week later, 6 p.m., golf club: Elisabeth and Martin (investor directors), Christian (observer), Philippe (independent director), Andreas and Claudia (academic directors), Peter and the learner (executives). No chair yet; all roles prospective.",
                "Philippe asks what NOVENTIS must never become: volume at the expense of innovation, technology without a genuine problem, shareholders reluctant to fund experimentation after dividends.",
                "GM: Let the learner state their ten-year wishes and a guiding idea; candidates in the reference path were IMAGINE, EXPLORE, QUESTION and WHY NOT? — the slogan may emerge differently. End here; do not narrate later success or finalize legal arrangements.",
            ], ["shareholders"]),
        ],
        "rules": [
            "The learner owns decisions; Peter assists but does not pre-empt them. Ask one meaningful question at a time. Simulate realistic disagreement and consequences, not constant praise.",
            "“Note to Game Master” is an out-of-character instruction: acknowledge, adjust and resume. The learner may delegate an answer to Peter or compress routine meetings.",
            "Distinguish proposed, agreed in role-play and actually verified (none of the fictional commitments). Do not overwrite earlier decisions without reason. Never present reference pathways before the learner responds.",
            "Do not portray InsurAngels, FINMA or real institutions' opinions as official. No mandatory exam or rigid score.",
        ],
        "rubric": ["Market judgment", "Evidence", "Financial discipline", "Stakeholder relationships", "Technology judgment", "Governance", "Creativity"],
        "fixed_learning_points": ["The student has created conditions for success, not a guarantee of success."],
    },
}
