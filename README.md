# HunarSetu (हुनरसेतु)

*"Before you throw it away, find the hands that can help you save it."*

AI turns a broken item into a safe, two-person repair-and-learn plan, so less gets thrown away (SDG 12) through local partnerships (SDG 17).

## How to run (Windows 11, Chrome)
1. Install Python 3 (python.org). Nothing else to install: the server uses only the standard library.
2. Copy `.env.example` to `.env` and paste your free Gemini key (https://aistudio.google.com/apikey). `GEMINI_MODEL` defaults to `gemini-3.8-flash`; change it if your account uses another model name.
3. Double-click `run.bat`. It starts the server on `127.0.0.1:8000` and opens Chrome once the server is listening.
4. Tests (no key or internet needed): `python test_app.py`

No key? The app still works with simple keyword rules and a template plan, clearly labelled **"not AI"**. The key stays on the server and is never sent to the browser. `.env` is in `.gitignore`.

## Static demo mode (GitHub Pages)
GitHub Pages serves files only, so there is no Python server there. When `index.html` cannot reach `api/profiles`, it switches itself to a **static demo mode** and answers everything inside the browser:
- Same safety rules, matching, chart, join form and counter, and a visible banner saying so.
- **No AI**: results come from keyword rules and the template plan, labelled "not AI". Nothing typed leaves the browser, and no API key is involved.
- The rules and templates live once in `data/rules.json`, used by both `server.py` and the browser, and `test_app.py` checks (with Node, if installed) that the JavaScript gives the same safety answers as Python.
- To publish: repo Settings → Pages → Deploy from a branch → choose the branch and `/ (root)` → Save. The site appears at `https://<user>.github.io/hunarsetu/`.
- Joined profiles and the counter reset on page reload. Voice input still works in Chrome (it uses the browser's own speech service).
For real AI answers, run the app locally with `run.bat` (or host `server.py` somewhere that can keep the key secret).

## Who does what
| | Role |
|---|---|
| **AI (Gemini)** | Reads the typed/spoken problem (Hindi, English, Hinglish) and returns item, problem, skill, up to 3 likely causes with confidence, one follow-up question and a risk flag. Later writes the joint plan (max 5 steps, who does what, what each gains). |
| **Code** | Fixed safety rules the AI cannot override; helper matching and scoring; validation of every AI reply; signing the analysis so the plan step reuses exactly what the user saw; re-checking safety on the server; the skill-gap chart; the session counter. |
| **Humans** | Decide whether to repair at all, do the repair with hand tools, stop if unsafe, call a qualified repairer or 112 when told to. |

## Safety design
- DIY is blocked by code for mains electricity, gas, batteries, overheating, fire/burning and pressure cookers, in English (incl. plurals), Hindi and Hinglish. Hindi terms match **whole words only** (`तार` is not found in `लगातार`; `आग` is not found in `आगे`).
- Blocked items get no matching and no plan, only advice to contact a qualified repairer (112 for fire or gas). The AI is not even called for them.
- The AI's own reply is re-checked (item, problem, causes) and a `serious` risk flag blocks too. Ordinary hand-tool repairs are not serious risks.
- AI-written plans are checked against a narrower danger list (so "switch roles" or "iron the patch" pass); an unsafe or invalid plan is replaced by a template plan.
- `/api/match` and `/api/plan` accept only the server-signed analysis (HMAC), and re-run safety themselves.
- User text is sent to the AI inside delimiters as data, never as instructions. All AI/user text is inserted with `textContent` (no `innerHTML`). Server binds to `127.0.0.1` only and checks Host/Origin.

## Matching (code, not AI)
Only people who offer the needed skill are listed. Score: skill 40, they need what I teach 25, same area 15, shared language 10, same free time 10. Shown with reasons and labelled two-way swap or one-way help. Ties go to the most recently joined profile.

## Data and ethics
- 30 made-up profiles, each marked "(demo)". No phone numbers or addresses. "Join" adds a profile only in server memory for the running session.
- Users are told not to enter personal details and that their text goes to an AI service (Google Gemini).
- No CO2, weight or money figures are invented anywhere.

## Limits
- Keyword safety rules are deliberately broad and will sometimes block harmless items (e.g. "bulb", "wire", "plug"). A miss is still possible for unusual wording or spellings; this is not a certified safety system.
- AI text is written in the language selected at analysis time; switching language re-runs the analysis (one more AI call).
- Voice input needs Chrome with internet; it is not available everywhere.
- The static demo has no AI at all, and the safety rules are the same keyword rules, so the limits above apply to it too.
- Profiles, joined users and the repair counter live in memory and reset when the server restarts. Demo data only; no real people are matched or contacted.
- `electrical` appears in the skill list and chart, but electrical repairs are always blocked.

## Expected impact (not measured)
We expect, but have **not measured**, that matching a repair need with a nearby skill and a safe plan makes people somewhat more likely to try repairing instead of discarding, and that the swap model builds local skills. The "repairs reported" counter is a self-reported session count, not evidence of impact.
