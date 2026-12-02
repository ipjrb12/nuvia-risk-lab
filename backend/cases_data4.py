"""Underwriter Levels 2 (Practice) & 3 (Decide) — source /app/memory/sources/game1.txt (Game 1 Consolidated Master).
18 Reimagining the Insurance Company — source /app/memory/sources/reimagine.txt.
"""
from cases_data import GAME1_RUBRIC, ch, gate

_I = "https://static.prod-images.emergentagent.com/jobs/22908908-6bba-4480-8447-44176f0b6e4e/images/"
PHOTOS4 = {k: _I + v + ".jpeg" for k, v in {
    "uw_david_chen": "b0939cf599949214137d531e7893ea30947ca40a67bfc7c764188bf1f1b723cb",
    "uw_engineer": "ae2940073128c86c7fa7d6e355635e72545f0ef61068e5b9f51646cafb46c93a",
    "uw_pricing": "4b65f1f9c46b7dc6525f641ed4fc68af5c0b17769f79d494455651ed9c88751d",
    "uw_reinsurance": "e82ba995d8c4d83688986f6efa8c90e418e54d2a98d6ebdd9d71712f92f19cf0",
    "uw_ceo": "9a79260b922d62e876503b8a4bf83de2da3d2ab2c7a54ed83c233ed6d33581bc",
    "uw_chair": "b73b78fc915bb0d6473fb31fe389c2548d070b520199f3fbe87959c69a068e4d",
    "uw_catia": "9488e21935078dbce6f00d9856a81a13a9b55cb78c81947d02b347476d2b180b",
    "uw_reina": "146c5089100f406e646016e0b83572b7d8a3318563f1cab60df30d1db73ac451",
    "uw_solvia": "1bd044104c4435650e9db9dd974d4058a1f34cfe5a0524acfe2e660125813eaa",
    "uw_finansia": "b49a9e0f5acb428f1ba4be33fbfef9f09c6d40ed88f639b03daf98b9103d492c",
    "ri2_thomas": "0ebb929ef0a3e1583df0ed6e20dbdb7a2b28620fd4fe48d8c7180c745ce94a20",
    "ri2_coo": "8764d2b1e109344f0816daa09c1123ab30b5be2244dfae5c362d5a1dffb07764",
    "ri2_cio": "f06f36c23a46423a0d44da30fc90a6e593363edc3e2b659762f5ca3427a3e452",
    "ri2_hr": "9082353f058f8f5840a53b36a57613a569d15db4d4b78daab5c67c11e6624332",
    "ri2_compliance": "4e4285229edcfffbd5c50583bc7996424f94814de7d20773ea9bcd9d1d23ecf7",
    "ri2_daniel": "9b5dc139a2cfc6335c03da17c1df4e2817f3bd5252f02cfd70207da4dbff2c31",
    "ri2_julia": "6fcc960f480663f407be5460670d3f4c384ed582731edc56ea5c651ff5b4f463",
    "ri2_sofia": "5c637cf1a7dc4a6ba73215aaf66f14382285ff1f3c30c2f6599ef056b459b45b",
    "ri2_lucas": "5b0110c70b8cdf4e109407a99cced42e61df840c629f429d571cd6d6887e55c0",
    "ri2_charlotte": "f552c9a2e96cf9ed9be96092413e1435bbec85652c21c4b2f9403f381fda9f4f",
    "ri2_leon": "b2bb775be74b8f39bfe39b8c950477a4083d63d0a340177135512251a85c67f7",
    "ri2_elena": "742ce2cb3241cf67a5cc7d69fd222e619e6128da341a3d1c7c6fd17b2c6b003e",
    "ri2_gabriel": "88ac9ee7298a70e8e03606aadc9d518b7094af1b367c88fb667ed99e258b1da7",
    "ri2_isabel": "4d674d75a9b364f6df30326c8be2a7f978dbdddcda6689e906a0f76b77c9f749",
    "ri2_emma": "4d8a4014ed0a56bf4db9dbe71ae5d5b8e2e3726382fc49447ba0fde99cb86a2a",
    "ri2_alexander": "e0a54db1408ffa4f183730cb251abfd67e34051f9132d4e727e3f1102c6ecefa",
}.items()}

# deterministic checks from the master (kept out of the LLM)
_QUOTES = {"Bellora Mutual": (5800, 4000, 3800), "Riverside": (5300, 4500, 3400), "Horizon": (6200, 3700, 4100)}
QUOTES_TEXT = "; ".join(f"{k}: home ${h:,}, flood ${f:,}, SUV incl. Emma ${s:,} = package ${h + f + s:,}" for k, (h, f, s) in _QUOTES.items())
_PREV = {"Urgent electrical repair": 1200, "Roof reinforcement": 8000, "Elevate basement equipment": 4000, "Flood barriers": 6000, "Sump pump and backup": 2500}
PREV_TEXT = "; ".join(f"{k} ${v:,}" for k, v in _PREV.items()) + f" (all five together ${sum(_PREV.values()):,})"
_INC = [("Gross earned premiums", 24), ("Reinsurance premiums", -3), ("Gross expected claims", -15), ("Expected reinsurance recoveries", 5), ("Operating/acquisition expenses", -5), ("Allocated investment income", 2)]
_NET_PREM = 24 - 3
_TECH = _NET_PREM - 15 + 5 - 5
assert _TECH == 6 and _TECH + 2 == 8  # master's income statement must add up

_L_RULES = [
    "Use locked monetary values, names, ages and contract conditions exactly as stated. Keep a ledger of premiums, deductions, coverage decisions and scenario calculations.",
    "Reveal hidden facts only when prompted by relevant questions or authorized simulated investigations. If a material answer is not specified, state that it is not yet available; never invent a survey, quote, insurer acceptance or CAT-model output.",
    "Use a dialogue-first, Socratic approach; do not answer the student's decision question for them. Preserve specialists' distinct roles, incentives and information.",
    "Every level is complete and independent; do not escalate automatically when a strong student asks sophisticated questions. Never spring a claims incident. Allow multiple defensible recommendations.",
    "These fictional educational Belloran rules must never be presented as actual legislation.",
]

CASES4 = {
    # ---------------- 01 Underwriter · Level 2 PRACTICE ----------------
    "uw-practice": {
        "section": "underwriter-practice", "level": 2, "level_name": "Practice",
        "title": "Bellora Mutual — The Miller Application",
        "student_role": "a Bellora Mutual junior property underwriter",
        "intro": "Work with Bellora Mutual's senior underwriter to investigate the Miller family's proposal. Obtain reliable information, assess risk improvements, propose terms, consider reinsurance and document a defensible underwriting decision. This level restarts before any new policy is bound, regardless of your Level 1 choice.",
        "characters": [
            ch("uw_david_chen", "David Chen", "Senior underwriter"), ch("clara_rossi", "Clara Rossi", "Family's broker"),
            ch("uw_engineer", "Property engineer", "Survey & risk assessment"), ch("uw_pricing", "Pricing specialist", "Premiums, deductibles, limits"),
            ch("uw_reinsurance", "Reinsurance manager", "Treaty & facultative capacity"),
        ],
        "opening_facts": [
            "The Miller family (parents and three teenage children) has submitted a proposal to Bellora Mutual for a mainly wooden home near the River Alba.",
            "Your task: decide whether Bellora Mutual can accept the risk and, if so, on what conditions — accept, decline or offer conditional acceptance.",
            "No survey results are automatically positive. Missing material facts remain unresolved until an authorized simulated source provides them. Special endorsements need senior approval.",
        ],
        "profile": [["Insurer", "Bellora Mutual (fictional)"], ["Applicant", "The Miller family"], ["Risk", "Mainly wooden home, River Alba"], ["Your role", "Junior property underwriter"], ["Mentor", "David Chen, senior underwriter"], ["Outcome", "Accept · decline · conditional"]],
        "opening_message": "David Chen, senior underwriter: “You have received the Miller family's proposal. We must decide whether Bellora Mutual can accept the risk and, if so, on what conditions. What information do you need?”",
        "assessment_mode": "score",
        "gates": [
            gate("proposal", "1 · Analyze proposal", ["proposal", "application", "construction", "wooden", "location", "sum insured", "rebuild", "value", "declar", "family", "existing insurance", "current policy", "1.5"], [
                "Parents: engineer and teacher; both employed. Children: Emma 18; Daniel 16; Sophie 13. Residence: mainly wooden home near River Alba. Rebuilding cost $2,000,000; contents $300,000; SUV $45,000; second car $8,000.",
                "Existing insurance: Homeowners $4,600 (building $1.5m; contents $200k; personal liability $500k; excludes river flood); SUV $1,400; second-car liability $500; TOTAL $6,500. The existing homeowners building limit is only $1.5m.",
                "Guidelines: wooden construction acceptable subject to fire protection assessment; documented rebuilding cost required. Material underwriting questions must be answered truthfully; insurer acceptance determines whether a proposal is accepted.",
            ]),
            gate("survey", "2 · Assess risk (survey)", ["survey", "engineer", "inspect", "electric", "cooker", "wiring", "roof", "flood", "river", "elevation", "garage", "lock", "hazard", "fire protection"], [
                "Survey/investigation findings: an electrician previously recommended replacing a defective cooker connection; the electrical system has not had a comprehensive inspection for ten years; the roof is 18 years old and needs assessment; floodwater reached the garden eight years ago; official flood elevation initially unknown; the garage is sometimes left unlocked.",
                "Guidelines: material electrical defects must be corrected; inspect older roofs in hurricane regions; flood assessment before binding new cover.",
                "GM: The official flood elevation remains unknown unless an authorized source provides it — do not invent it.",
            ]),
            gate("driver", "2 · Vehicle use", ["suv", "driver", "emma", "car", "vehicle", "drive"], [
                "Emma regularly drives the SUV. Bellora Mutual's SUV quote includes Emma ($3,800).",
            ]),
            gate("terms", "3 · Design terms", ["price", "pricing", "premium", "quote", "deductible", "limit", "exclusion", "condition", "terms", "discount", "improvement", "endorsement", "hurricane", "wind", "aggregate"], [
                "Bellora Mutual package: home $5,800, flood $4,000, SUV incl. Emma $3,800 = $13,600; $40,000 hurricane-wind deductible; $25,000 flood deductible. The separate $500 second-car policy is additional.",
                "Bellora special catastrophe options: standard coverage $13,600; $40,000 deductible per qualifying named event $14,500; $40,000 aggregate deductible across qualifying events in policy year $15,400. Check wording and event definition rather than inventing concessions.",
                "Prevention measures (illustrative cost): " + PREV_TEXT + ". Certified roof improvements may produce a $600 homeowners discount; approved flood improvements may produce a $400 flood discount. Do not assume all measures are economical or immediately affordable.",
                "Rules: river flooding is excluded from ordinary homeowners insurance unless separately insured; whether hurricane wind and flood share a deductible depends on policy wording; deductibles must be consistent with exposure and authority; special endorsements require senior underwriting approval; inception requires insurer acceptance and compliance with agreed premium/inception conditions.",
            ]),
            gate("market", "3 · Competing offers (via the broker)", ["competitor", "riverside", "horizon", "other insurer", "market", "compare", "clara"], [
                "Quotations the broker holds: " + QUOTES_TEXT + ". Riverside: $60,000 hurricane-wind deductible. Horizon: $10,000 flood deductible; basement contents limited to $15,000. Insurers can differ materially.",
            ]),
            gate("reins", "4 · Reinsurance and accumulation", ["reinsur", "treaty", "facultative", "capacity", "accumulat", "portfolio limit", "portfolio"], [
                "Guidelines: check new flood risk against portfolio limits; confirm treaty applicability and capacity.",
                "GM: The master specifies no treaty terms, capacity figures or accumulation results for this single proposal. The reinsurance manager explains what must be checked and states that specific results are not yet available — never invent them.",
            ]),
        ],
        "rules": _L_RULES + ["End once the student's decision (accept, decline or conditional acceptance) and rationale have been recorded. Closing prompt from David Chen: “You now have the application, survey results, pricing information and reinsurance assessment. What underwriting decision do you recommend, and what conditions must be met?”"],
        "rubric": GAME1_RUBRIC,
    },
    # ---------------- 01 Underwriter · Level 3 DECIDE ----------------
    "uw-decide": {
        "section": "underwriter-decide", "level": 3, "level_name": "Decide",
        "title": "Bellora Mutual — Catastrophe Strategy",
        "student_role": "Bellora Mutual's Chief Underwriting Officer",
        "intro": "Review Bellora Mutual's catastrophe portfolio and examine reinsurance costs, loss accumulations, profitability, investment income and solvency. Make a strategic recommendation to the Board. This level is independent of the Miller decision.",
        "characters": [
            ch("uw_ceo", "Chief Executive Officer", "Bellora Mutual"), ch("uw_chair", "Board Chair", "Bellora Mutual Board"),
            ch("uw_catia", "CATIA", "Simulated catastrophe analysis"), ch("uw_reina", "REINA", "Simulated reinsurance analysis"),
            ch("uw_solvia", "SOLVIA", "Simulated solvency analysis"), ch("uw_finansia", "FINANSIA", "Simulated financial analysis"),
        ],
        "opening_facts": [
            "The Board wants to know whether Bellora Mutual should increase, maintain or restrict its catastrophe exposure.",
            "You may consult fictional analytical agents CATIA (catastrophe), REINA (reinsurance), SOLVIA (solvency) and FINANSIA (financials). They are simulated functions of the Game Master using case data only, never purported independent regulatory models.",
        ],
        "profile": [["Insurer", "Bellora Mutual (fictional)"], ["Portfolio", "Riverton catastrophe portfolio"], ["Your role", "Chief Underwriting Officer"], ["Audience", "Board of Directors"], ["Tools", "CATIA · REINA · SOLVIA · FINANSIA"], ["Decision", "Grow · maintain · restrict"]],
        "opening_message": "Chief Executive Officer: “The Board wants to know whether we should increase, maintain or restrict our catastrophe exposure. Please examine the economics, reinsurance and solvency, then recommend a strategy.”",
        "assessment_mode": "score",
        "gates": [
            gate("appetite", "1 · Risk appetite", ["appetite", "board", "target", "shareholder", "preference", "approved", "tolerance", "150", "175"], [
                "Board risk appetite must be investigated; illustrative 150% and 175% solvency targets are possible fictional preferences, not regulatory rules.",
                "GM: Avoid making a particular solvency ratio the universally correct answer.",
            ]),
            gate("accum", "2 · Accumulation (CATIA)", ["catia", "scenario", "accumulat", "hurricane", "flood", "catastroph", "gross loss", "worst", "extreme", "riverton"], [
                "Gross Riverton catastrophe scenarios: moderate hurricane $18m; severe hurricane + flood $75m; extreme hurricane + flood $180m.",
            ]),
            gate("treaty", "3 · Reinsurance (REINA)", ["reina", "reinsur", "treaty", "retention", "aggregate", "recovery limit", "450", "protection", "reinstat", "excess"], [
                "Existing catastrophe treaty: $10m per-event retention; $190m excess of $10m per event; $300m annual aggregate reinsurance recovery limit. Subsequent events covered only within remaining annual recovery capacity and actual treaty wording.",
                "Additional protection indications (annual additional premium): annual aggregate retention protection $3.5m; increase annual recovery limit to $450m $5m; both additional protections $8m.",
                "Aggregate retention protection requires its own attachment, limit, interaction and reinstatement terms. Do not treat an undefined protection as contractually bound.",
            ]),
            gate("fin", "4 · Financials (FINANSIA)", ["finansia", "profit", "income", "financial", "premium", "investment", "result", "expense", "technical", "capital cost", "cost of capital"], [
                "Riverton portfolio income statement (USD m): gross earned premiums 24; reinsurance premiums −3; net earned premiums 21; gross expected claims −15; expected reinsurance recoveries +5; operating/acquisition expenses −5; indicative net technical result +6; allocated investment income +2; result before tax and capital charge +8.",
                "The +$5m recovery assumption is provisional and unvalidated. Additional catastrophe reinsurance premiums concern the company-wide programme and cannot automatically be assigned fully to Riverton.",
            ]),
            gate("solv", "5 · Solvency (SOLVIA)", ["solvia", "solvency", "ratio", "capital", "stress", "credit risk", "165", "201"], [
                "Whole-insurer illustrative solvency scenarios: existing 165%; annual retention protection 178%; higher annual recovery limit 185%; both protections 201%.",
                "These are game assumptions, not calculated results from an independently validated solvency model. State uncertainty where inputs or contractual structures are incomplete.",
            ]),
        ],
        "rules": _L_RULES + ["Conclude after the recommendation is defended. Closing prompt from the Board Chair: “Should Bellora Mutual grow its catastrophe exposures, maintain the portfolio or restrict underwriting? What reinsurance programme and risk-appetite consequences do you recommend?”"],
        "rubric": GAME1_RUBRIC,
    },
    # ---------------- 18 Reimagining the Insurance Company ----------------
    "reimagine": {
        "section": "reimagining-insurer", "level": 1, "level_name": "The Innovation Experiment",
        "title": "Reimagining the Insurance Company",
        "student_role": "the leader of a mutual insurer's Executive Committee",
        "intro": "Lead a successful mutual insurer through an innovation experiment: young people with fresh perspectives explore the business, discover opportunities, work with incumbent managers and develop a collective strategy. The game ends when you approve the message to the students and the strategic proposal to the Board.",
        "characters": [
            ch("ri2_thomas", "Thomas", "Executive Committee member · spokesperson"), ch("ri2_coo", "COO", "Coordinates departments"),
            ch("ri2_cio", "IT Manager / CIO", "Technology validation & architecture"), ch("ri2_hr", "HR", "Recruitment & international education"),
            ch("ri2_compliance", "Head of Compliance", "Compliance controls"),
            ch("ri2_daniel", "Daniel", "Young consultant · property & prevention"), ch("ri2_julia", "Julia", "Young consultant · life, elderly & group coordination"),
            ch("ri2_sofia", "Sofia", "Young consultant · motor & mobility"), ch("ri2_lucas", "Lucas", "Young consultant · media alliances"),
            ch("ri2_charlotte", "Charlotte", "Young consultant · financial tools"), ch("ri2_leon", "Leon", "Young consultant · employee AI agents"),
            ch("ri2_elena", "Elena", "Young consultant · compliance"), ch("ri2_gabriel", "Gabriel", "Young consultant · homeowners"),
            ch("ri2_isabel", "Isabel", "Young consultant · HR & learning"), ch("ri2_emma", "Emma", "Young consultant · international cooperation"),
            ch("ri2_alexander", "Alexander", "Technical contributor · rapid prototyping"),
        ],
        "opening_facts": [
            "A successful established mutual insurer with millions of customers, a reputation for prompt and empathetic claims settlement, experienced staff and legacy systems. Insurtechs, changing customer expectations and AI challenge its traditional model.",
            "The Board has authorized a maximum CHF 50 million innovation envelope. It is a ceiling, not a target. VITA, DOMUS and SERENA are existing group companies whose coordination can be improved.",
        ],
        "profile": [["Company", "Established mutual insurer (fictional)"], ["Customers", "Millions"], ["Reputation", "Prompt, empathetic claims"], ["Envelope", "CHF 50m maximum · not a target"], ["Group companies", "VITA · DOMUS · SERENA"], ["Your role", "Leads the Executive Committee"]],
        "opening_message": "Thomas, Executive Committee: “The Board has given us freedom to explore innovation, with a maximum commitment of CHF 50 million. We're successful, but technology and competition are changing. How would we create an insurance company if we were starting today — and how should we investigate the possibilities?”",
        "assessment_mode": "debrief",
        "gates": [
            gate("setup", "Sessions 1–3 · Set up the experiment", ["consultant", "task force", "investigat", "team", "recruit", "student", "graduate", "young", "select", "hire", "mandate", "brief", "freedom", "evaluat", "where should they work"], [
                "Session 2 prompt: who to recruit, how to select them, where they should work. Session 3 prompt: how much direction and freedom the young consultants should receive.",
                "GM reference (never display before the participant answers): avoid external consultants initially and a special isolated innovation team; each manager recruits one final-year student or recent graduate; curiosity matters more than insurance expertise; HR sources candidates; embed each in the department with a manager-coach, no common office. Common brief across functions: customer needs, technology, competitors, start-ups, new services, internal obstacles; informal conversations at coffee machines/cafeteria; initial three months; outline, share with department, review with coach, then present to the Executive Committee; no premature commitments to suppliers or investments.",
                "Transition: after the mandate, advance three months and invite students individually. Each presents an opportunity and a real managerial choice, not a completed strategy. Allow alternatives (consultants, task force, employee initiative).",
            ]),
            gate("early", "Sessions 4.1–4.4 · Early projects", ["daniel", "prevention", "monitoring", "julia", "elderly", "vita", "domus", "serena", "sarah", "sofia", "mobility", "motor", "iza", "difficult risk", "three months", "present"], [
                "4.1 Daniel: insurance should help prevent loss — monitoring, remote inspections, cybersecurity, AI-supported assessments. 4.2 Julia: VITA, DOMUS and SERENA have complementary services but do not always cooperate. 4.3 optional exploratory scene (Sarah): several possible services, needs focus — specific original assignment not recovered. 4.4 Sofia: personal mobility services and extra coverage within motor insurance; transport-related customers and risks others decline.",
                "GM reference (after the participant answers): Daniel — narrow scope, practical tests, consent for interviews/data, no costly tech before demand. Julia — neutral facilitator; managers own decisions; do not assume merger. Sofia — each risk has its solution and price; investigate Brazilian IZA and international solutions as research leads; report conclusions, not a full survey; do not assert unverified findings. Sessions 4.1–4.4 are a reconstructed suggested sequence.",
            ], ["setup"]),
            gate("alliances", "Sessions 4.5–4.8 · Alliances and transformation", ["lucas", "media", "alliance", "sme", "charlotte", "asset", "liquidity", "financial tool", "leon", "agent", "pilot", "it", "elena", "compliance", "procedure"], [
                "4.5 Lucas: media alliances beyond advertising — families, SMEs or new-business laboratory. 4.6 Charlotte: SME liquidity, currency, counterparty and resilience simulators — enter financial management or tools only? 4.7 Leon: employees prototype AI agents in a secure environment; IT worries about security, integration, maintenance, duplication. 4.8 Elena: AI compliance assistant, review of self-imposed procedures, compliance by design; some resistance in Compliance.",
                "GM reference (after the participant answers): Lucas — prioritize SMEs, postpone legal form, survey groups without preference, no external approach before findings discussed. Charlotte — no financial management or investment advice; tools only with regulatory review; coordinate with Lucas. Leon — approve pilot plus parallel IT-wide review; three-month roadmap; external specialists with knowledge transfer; no premature platform commitment. Elena — agree in principle but COO first speaks privately to Head of Compliance; gather examples without changing controls; no reduction of mandatory safeguards.",
            ], ["setup"]),
            gate("services", "Sessions 4.9–4.12 · Services, people and cooperation", ["gabriel", "homeowner", "tradespeople", "assistance", "network", "isabel", "learning", "fear", "job loss", "emma", "international", "mutual cooperation", "alexander", "prototype", "prototyping"], [
                "4.9 Gabriel: AI property inspection/pre-underwriting, claims assistant, possible tradespeople network. 4.10 Isabel: AI literacy, employee agent creation, personalized learning; staff fear job loss and loss of identity. 4.11 Emma: past association meetings expensive, videoconferences unconvincing — project-driven contacts, shared innovation inventory, multilingual, confidential exchange. 4.12 Alexander: prototype agent built in one week with fictitious data; IT distinguishes prototype from production.",
                "GM reference (after the participant answers): Gabriel — investigate assistance companies first; compare build, acquire or cooperate; protect mutual reputation. Isabel — listen to employees first; draft a credible executive message; avoid guarantees the company cannot honour. Emma — examine past failures; low-effort concept tested informally with one or two friendly contacts; temporary assignments later. Alexander — technical contributor; two or three prototypes; fictitious/approved anonymized data; validate before deployment; no new permanent unit yet.",
            ], ["setup"]),
            gate("collective", "Sessions 5–6 · Collective strategy", ["next phase", "without students", "organize", "students' future", "abroad", "madrid", "pillar", "ecosystem", "strategic plan", "julia presents", "together"], [
                "Session 5: Thomas notes interconnected projects, different revenue and efficiency objectives, varied investment needs and the importance of managerial ownership; he raises the students' future. Reference: students together choose a course of action, consult IT and departments, return with a strategic plan; offer international experience and financial support without a requirement to return (reference participant cited a year at university in Madrid while working part-time for a local insurer).",
                "Session 6 (weeks later): Julia presents the ambition — remain a mutual insurer while becoming an ecosystem of insurance, protection, prevention and complementary services. Five pillars: 1 Insurance and client services; 2 Commercial ecosystem and alliances; 3 Agentic AI and operational transformation; 4 People and professional development; 5 International cooperation and innovation. No permanent Innovation Department; operational managers own initiatives; CHF 50m committed progressively according to evidence.",
                "GM: Ask whether the five pillars reflect the participant's vision. Reference: thank students and promise an answer within one simulated week; do not demand an implementation schedule.",
            ], ["setup"]),
            gate("close", "Session 7 · Executive decisions and final documents", ["thursday", "friday", "consolidat", "executive committee view", "tension", "acquisition versus", "board proposal", "message to the students", "documents", "approve", "draft"], [
                "Thursday: Thomas presents a consolidated view — unanimous endorsement of the five pillars as progressive transformation retaining mutual identity; SMEs first for the commercial ecosystem; improve insurance and assistance for private customers; cooperate before acquisition where appropriate; agentic AI a strategic priority with IT review; no separate innovation department, COO coordinates; progressive financing within CHF 50m; support students abroad. Two tensions remain: acquisition versus cooperation, and speed of AI transformation versus operational stability — resolve project by project.",
                "Friday: Thomas presents two documents — a message to the students (thanks; five pillars endorsed; implementation by existing management with COO coordination; offer of a period abroad with financial support not conditional on later employment; “You came to our company to learn. In the process, you taught us a great deal.”) and a strategic proposal to the Board (ambition; priorities; guiding principles; organization; CHF 50m maximum envelope committed progressively; three overlapping phases; quarterly Board reporting; decisions requested).",
                "GM: Generate both documents from the participant's actual decisions and update them consistently if decisions changed; the reference text is not to be forced. Ask the participant to approve, amend or reject. End the game after the decision; no Board meeting or implementation simulation.",
            ], ["collective"]),
        ],
        "rules": [
            "Start with scenario and role, not the reference strategy. Speak as the relevant character, ask one meaningful question and stop for the participant's answer. Never display reference paths before the participant answers.",
            "Record decisions, mandates, constraints, pending work and character ownership; carry them forward, do not replay settled choices. When the participant delegates research, state the mandate and advance; later present concise conclusions, labelling illustrative evidence. Do not invent current market metrics.",
            "When the participant says next, continue with the next scene; when they request a time jump, advance in fictional time immediately. Avoid overlong follow-ups, artificial multiple-choice menus and automatic praise. Characters may challenge impractical proposals constructively.",
            "Students are curious, candid and respectful, not experts. Managers may disagree for legitimate reasons. If a decision would breach regulation, confidentiality or the CHF 50m authorized budget, raise the constraint and ask how to address it. Do not promise real market research or contact with third parties.",
            "Cast note: ten core presenters plus Alexander as technical contributor; Sarah is optional and gets no mandatory project. Sessions 1–4.4 are reconstructed; treat them as a suggested sequence.",
        ],
        "rubric": ["Delegation", "Curiosity", "Listening", "Commercial judgement", "Connecting initiatives", "Risk awareness", "Managing resistance", "Clarity of strategy"],
        "fixed_learning_points": ["Innovation is a leadership practice and a company-wide capability, not a department."],
    },
}
