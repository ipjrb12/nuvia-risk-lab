# NUVIA Decision Lab — Living Spec

## Purpose
Standalone NUVIA Institute learning application for investigating insurance and risk decisions. The homepage exposes five clickable labs with different workspace patterns. The family underwriting lab contains the fully operational Miller Family Level 1 Discover experience.

## Data model
- `SectionInfo`: five lab landing pages; only family underwriting has a live case.
- `PublicCase`: Miller public opening facts and five family members plus a specialist consultation option.
- `MillerSession`: level 1 transcript, discovered disclosure keys, progress flags, timestamps, and recommendation status. Sessions persist in MongoDB and resume by browser-stored session id.
- `AssessmentReport`: exact five 4-point dimensions, total out of 20, three strengths, two opportunities, and learning points.

## Key flows
1. Home → any of five section landing pages (hero + learning objectives) → "Open the workspace" scrolls to that lab's interactive workspace.
   - Claims: vertical numbered steps — Claim overview, Evidence & documents (4 doc slots w/ review notes), Policy & coverage (Yes/No/Unknown per question), Investigation steps checklist, Assess & settle decision.
   - Corporate: horizontal tabs — Company profile, Operations checklist, Risk assessment (student 1–5 ratings), Financials checklist, Exposure analysis (bar chart from student ratings), Terms & decision.
   - Captive: circular hub nav — Risk profile list builder, Retention & transfer (4 sliders → donut, % of student mix), Captive structure choice, Capital & financing, Scenarios (severity slider → retained vs transferred bar), Recommendation.
   - Broking: right-side nav — Client brief, Requirements list builder (Must/Should/Nice), Market quotations (student-entered 3-row table), Coverage comparison (cards from entered insurers, pick "best fit"), Negotiation checklist, Placement (choose from entered insurers).
   - All four: workspace state persists in localStorage key `nuvia-ws-<slug>`; Reset clears; Save & Exit returns to home #modules; decisions need a choice + 20+ chars reasoning before "Record". No case figures are shown — only "Not supplied"/"Awaiting" states and student inputs.
2. Home/Family landing → Miller Level 1 Discover → start or resume a session.
3. Student selects a family member/specialists, asks free-form questions, and receives server-streamed AI conversation.
4. Backend disclosure rules reveal only relevant authoritative Miller facts; the AI receives only public plus disclosed context.
5. Student submits an independent recommendation and receives a 20-point reasoning report. Practice and Decide are separate accessible level pages and do not auto-advance.

## Source and safety
The uploaded NUVIA Game 1 Consolidated Master is the sole Miller source. Locked facts, prices, limits, policy conditions, fictional rules, and assessment criteria are held in `backend/routers/decision_lab.py`. No case figures are shown in the four prototype workspaces. OpenAI is server-side only. The backend uses `EMERGENT_LLM_KEY` (Emergent universal key, chosen by the user because their OpenAI account had no credits), falling back to `OPENAI_API_KEY`; neither is sent to the frontend. Model: openai gpt-5.4. The AI speaks as the selected family member, or as Clara Rossi / electrician / surveyor when "Specialists" is selected.

## Visuals
Header colour #0a2846 matches the logo background; the logo is served as a transparent PNG at `frontend/public/nuvia-logo.png`. AI-generated portraits of the five Millers, a specialists photo, and the riverside house are used on the Miller page and the family section card.

## Auth
No authentication or roles are implemented for this educational prototype.
## Live cases for Games 2–5 (added)
- Source docs: /app/memory/sources/game2..5.txt (converted from user uploads). Authoritative data in `backend/cases_data.py` (CASES dict).
- Cases: claims-l1, claims-l2 (Game 2); corporate-l2 (Game 3 — only Level 2 supplied); captive-l1/l2/l3 (Game 4); broking-l1 (Game 5).
- Gates: keyword-triggered missions, `requires` enforces story order (no chaining within one message). Facts prefixed "GM:" go to the AI only, never to student notes. Locked mission labels are told to the AI as "still locked".
- API (routers/cases.py, all on /api): GET /cases?section=, GET /cases/{id}, POST /cases/{id}/sessions, GET /case-sessions/{sid}, POST /case-sessions/{sid}/messages (SSE), POST /case-sessions/{sid}/assessment. Mongo collection `case_sessions`.
- Assessment: LLM (lib/llm.py `assess`) scores the case's rubric 0–4 ×5 = /20 from transcript evidence. Game 2 and Game 3 use their own rubrics; Games 4 & 5 have none in source, so they use the Game 1 framework. Miller assessment also uses the LLM now, with the old keyword heuristic as fallback.
- Frontend: `components/CaseConsole.tsx` ("Live case" tab, default, in each of the 4 workspaces; level switcher; initials avatars; missions; discovered facts; recommendation; report). `CaseProfile` replaces old "Not supplied" grids. Session id per case in localStorage `nuvia-case-<caseId>`.
- Character portraits: AI-generated photos in `PHOTOS` (backend/cases_data.py), returned as `image_url` on each CaseCharacter; shown in the character list, the "speaking with" bar and beside AI replies that start with that character's name. Same-name characters across games share a photo; John Miller reuses the Game 1 Mr. Miller portrait.

## Labs 06–11 (added) — home grouped A/B/C
- SectionInfo has `group` (A Professional Courses: 01–05; B Leadership & Governance: 06 ined, 07 insurer-appetite, 08 ic-market-fall, 09 ic-catastrophe, 10 ic-interest-rates; C Career Decisions: 11 career-decision). Home shows grouped headings; hero quick links jump to #group-A/B/C.
- Cases in `backend/cases_data2.py` (merged into CASES in routers/cases.py): ined (11 unit gates, assessment_mode "certificate" → static Unit 12 checklist, no LLM, no score), ic-a / ic-b / ic-c (shared Bellora cast Anna/Emma/Marco/Sarah/Daniel, ids ic_*), career. IC & career use assessment_mode "debrief" (AI feedback per brief's dimensions; scores hidden in UI). Deterministic numbers precomputed in code: EQUITY_TABLE (Game A 30% shock), BOND_PRICES (Game C two-year bond).
- 07 Appetite of Insurer: live case `appetite` (source memory/sources/appetite.txt). Bellora Executive Committee, 6 characters (Anna, Clara, David, Sarah, Robert, Marco), gates A–E (broker, classes, history, groups, stress, prevention, solvency, structure, pricing); fixed illustrative SST scenarios only; debrief report.
- Non-A sections render a generic "lab-shell" wrapping CaseConsole (no separate analysis tabs).

## D. Business Cases (12–13, added)
- Sections restaurant-owner (12) and restaurant-cyber (13), group "D". Cases `restaurant` (12 gates: 10 discover areas + Stage 2 Choose [requires business] + Stage 3 Respond [requires choose]) and `restaurant-cyber` (5 stages; lunch/customers/ransom require hotline; resilience requires ransom). Both debrief mode with `debrief_counts` [2 strengths, 1 improvement] and `fixed_learning_points` from the briefs. Sources: /app/memory/sources/rest.txt, cyber.txt. Clara reuses clara_rossi portrait; Sofia/Emma shared ids rest_sofia/rest_emma across both.

## November 2026 catalogue alignment (19 labs, 5 groups)
- Sections renamed/reordered exactly per memory/sources/catalogue.txt; home numbers 01–19 follow list order. Group E = Entrepreneurship, Innovation & Corporate Strategy.
- New live cases in backend/cases_data3.py: `crm` (06 Corporate Risk Manager, section corporate-risk-manager), `brazil` (13 International Assignment, international-assignment), `lossadj` (16 Claims Management – International Expansion, claims-expansion), `inspection` (17 Risk Inspection, risk-inspection), `mga` (19 NOVENTIS, noventis-mga). All debrief mode; sources crm/brazil/lossadj/inspect/mga.txt.
- 18 Reimagining (reimagining-insurer): live case `reimagine` in backend/cases_data4.py (source reimagine.txt), 16 characters, debrief.
- 01 Underwriter Levels 2 & 3: live cases `uw-practice` (section underwriter-practice) and `uw-decide` (underwriter-decide) in cases_data4.py (source game1.txt), 20-point score; rendered by CaseConsole on /miller/practice and /miller/decide. All 19 labs now live.
- Section page shows CaseConsole for every slug except the 5 original workspace labs (family-underwriting, family-claims, corporate-underwriting, captive-management, broking).

## Accounts (Phase 2 — Emergent-managed Clerk: Google + email/password)
- Clerk owns credentials, email verification, password reset and short-lived session JWTs (verified locally via JWKS in backend/clerk_auth.py).
- `users` collection (lib/auth.py `current_member`): user_id (Clerk id), name, email, email_verified, role (admin|member), status, created_at, env. First admins via ADMIN_EMAIL (verified email, first sign-in).
- All lab session/chat/assessment routes (cases + miller) require sign-in; sessions carry `user_id`; others' sessions answer 404. Anonymous pre-login sessions are claimed by the first signed-in user opening them (lib/auth.py `load_owned`).
- Public: /sections, /cases, /cases/{id}, /miller/case (overviews). Routes: /sign-in, /sign-up, /account (profile + learning history via GET /api/me/sessions), /admin/users (GET /api/users, PATCH /api/users/{id}/role).
- Case consoles resume the browser's session or the latest account session (any device).
- Session `notes` are rebuilt on every load and exclude any fact starting with "GM" (private game-master guidance).
- Next phases: 3 entitlements, 4 Stripe (Emergent sandbox), 5 access codes, 6 AI usage tracking, 7 admin + tests.
