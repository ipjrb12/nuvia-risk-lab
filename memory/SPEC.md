# NUVIA Decision Lab — Living Spec

## Purpose
Standalone NUVIA Institute learning application for investigating insurance and risk decisions. The homepage exposes five clickable labs with different workspace patterns. The family underwriting lab contains the fully operational Miller Family Level 1 Discover experience.

## Data model
- `SectionInfo`: five lab landing pages; only family underwriting has a live case.
- `PublicCase`: Miller public opening facts and five family members plus a specialist consultation option.
- `MillerSession`: level 1 transcript, discovered disclosure keys, progress flags, timestamps, and recommendation status. Sessions persist in MongoDB and resume by browser-stored session id.
- `AssessmentReport`: exact five 4-point dimensions, total out of 20, three strengths, two opportunities, and learning points.

## Key flows
1. Home → any of five section landing pages → distinct workspace prototype.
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