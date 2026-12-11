# HunarSetu (हुनरसेतु)

> **Continuing this project in a new chat?** Read [`HUNARSETU_CONTEXT.md`](HUNARSETU_CONTEXT.md) first: it holds the full history, decisions, architecture, test status, open items and the owner's requirements.

*"Before you throw it away, find the hands that can help you save it."*

AI turns a broken item into a safe, two-person repair-and-learn plan, so less gets thrown away (SDG 12) through local partnerships (SDG 17).

## How to run (Windows 11, Chrome)
1. Install Python 3 (python.org). Nothing else to install: the server uses only the standard library.
2. Copy `.env.example` to `.env` and paste **one** free AI key: either **OpenRouter** (https://openrouter.ai/keys, `OPENROUTER_API_KEY=`, uses free `:free` models, no card needed) or **Google Gemini** (https://aistudio.google.com/apikey, `GEMINI_API_KEY=`). If both are set, OpenRouter is tried first and Gemini is the backup. Free model names change; the defaults are in `.env.example`, and if a model is busy or gone the next one in `OPENROUTER_FALLBACK_MODELS` is used.
3. Double-click `run.bat`. It starts the server on `127.0.0.1:8000` and opens Chrome once the server is listening.
4. Tests (no key or internet needed): `python test_app.py`

## How the app works (user flow)
The site is a short step-by-step onboarding, one question per card, with a progress bar and full English/हिन्दी switching.

1. **Why are you here?** "I need help with a problem" or "I want to help people". The choice decides the next cards.
2. *(only for people asking for help)* **Can you help someone in return? (optional, with a Skip button).** The list of work you can do (tailoring, carpentry, cycle repair, phone basics, composting, gardening, plumbing), used for two-way swaps. People who chose "I want to help people" skip this card and go straight to the next question.
3. **Name** (a first name or nickname; phone numbers and e-mails are refused). 4. **Free time** (weekday evenings, weekend mornings, weekend evenings; pick any).
5. **City.** Google-style autocomplete over **about 162,000 cities and towns in 252 countries** (every GeoNames city and town of 1,000+ people, plus seats of administrative divisions), shown as *City, State, Country*. Localities and neighbourhoods are excluded on purpose. Works in Hindi script (e.g. `पटना`) and with older or alternate spellings of bigger cities (`Bombay` finds Mumbai, `Calcutta` finds Kolkata, `Bangalore`, `Allahabad`, `München`, ...). The list is built from GeoNames (see Data below) and searched on the device, so nothing you type here leaves the browser. If your place is not in the list (a small village, say), the last row of the dropdown, **"My place is not listed"**, lets you type it and choose its country (and optionally the state), so every place on Earth can be entered; typed-in places match by state and country but have no distance.
6. *(only for people asking for help)* **Photo of the problem (optional, Skip button).** A picture of an appliance, a failed engine, polluted land or water, anything showing the issue. It is shrunk in the browser and read by the AI (computer vision). A photo alone is enough to search.
7. *(only for people asking for help)* **Say or type the problem.** Press the microphone (Web Speech API, `hi-IN` / `en-IN`) and speak; if nothing is heard for 15 seconds, or there is no internet, a clear message appears and typing still works. Below it is a box with **what the AI heard**, editable, or just type. A live local **NLP** panel shows the language noticed (Hindi / English / Hinglish) and the repair words found.
8. **Check your details:** name, city, free time, what you can offer, and the help needed (the **photo if one was uploaded, otherwise the words** you spoke or typed), each with an Edit link, then **Search for help** (or **Join as a helper**).

After **Search for help**: the AI reads text + photo and returns item, problem, skill (from a fixed list), up to 3 likely causes with confidence, a follow-up question and a risk flag; then the **safety check** (fixed code rules, see below); then the **top 3 helpers** (peers) with scores, reasons, city and distance, or, for blocked items, the top 3 **professionals**; then a **joint plan** (max 5 steps: who does what, what each gains) and "We repaired it!". After **Join as a helper** the new helper sees the **3 best-matching people near them who could use a hand** (nearest, same language, same free time first). On that screen they can optionally tick the work they can help with and press "Update my matches" to see only the people who need exactly that; ticking work also makes them findable by people asking for it.

A local NLP step runs on every request, is shown to the user, cross-checks the AI's skill and fills it in when the AI is unsure.

**Skill gap (its own page).** The chart of *people offering* vs *people needing* each skill, with the one-sentence "biggest gap", is **not** part of the onboarding or the results. It is a separate page of its own, opened with the **Skill gap** link in the header and closed with **Back**, which returns you to whatever you were doing. It has its own address (`.../#skills`), so it can be bookmarked, shared or opened directly, and the browser's Back and Forward buttons work on it.

**Keeping the AI on:** the server retries busy/overloaded/rate-limited replies (429/5xx), then falls over to the next model in the chain (`OPENROUTER_FALLBACK_MODELS` or `GEMINI_FALLBACK_MODELS`), then to the other provider if it also has a key, within a ~90 s budget. A model that just failed is tried last for a minute. If a photo cannot be read by a model, the AI is asked again with the text only. If everything fails, the page says so, offers a **"Try AI again"** button and uses keyword rules labelled "not AI". The header chip shows whether a key is configured.

No key at all? The app still works with simple keyword rules and a template plan, clearly labelled **"not AI"**. The key stays on the server and is never sent to the browser. `.env` is in `.gitignore`.

## Static demo mode (GitHub Pages)
GitHub Pages serves files only, so there is no Python server there. When `index.html` cannot reach `api/profiles`, it switches itself to a **static demo mode** and answers everything inside the browser:
- Same safety rules, NLP keyword check, matching, skill-gap page, join form and counter, and a visible banner saying so. Photos can be attached but are **not analysed** (nothing leaves the browser).
- **No AI**: results come from keyword rules and the template plan, labelled "not AI". Nothing typed leaves the browser, and no API key is involved.
- The rules and templates live once in `data/rules.json`, used by both `server.py` and the browser, and `test_app.py` checks (with Node, if installed) that the JavaScript gives the same safety answers as Python.
- To publish: repo Settings → Pages → Deploy from a branch → choose the branch and `/ (root)` → Save. The site appears at `https://<user>.github.io/hunarsetu/`.
- Joined profiles and the counter reset on page reload. Voice input still works in Chrome (it uses the browser's own speech service).
For real AI answers, run the app locally with `run.bat` (or host `server.py` somewhere that can keep the key secret).

## Demo script (about 5 minutes)
Before the demo: double-click `run.bat`, check the header chip says **"AI ready"**, and rehearse your demo inputs once (a repeated request can be answered from the saved AI answer if the internet drops, and is labelled as such).
1. **Blocked first (safety):** type `my fans are not working` or say it in Hindi: `मेरा पंखा घूम नहीं रहा`. The red box appears with no DIY plan and no peer helpers; instead the top 3 matching **electricians** are shown. Try `gas smell from cylinder` to show the 112 advice and gas technicians, and `phone battery is swollen` for electronics repairers. Say: the fixed code rules decide this, the AI cannot override them.
2. **Normal flow with a photo:** choose "I need help", offer Gardening in return, enter a name, free time and your city (try `Patna`), add a photo of a broken item (any chair, bag or cycle photo), type or speak `meri kursi ka pair dheela ho gaya hai` (Hinglish). Show: what the AI saw in the photo, the **language and keyword check** box (NLP, runs locally), the likely causes with confidence, and the safety-check pass.
3. **Matching (code, not AI):** the top 3 of 754 profiles with scores, reasons, city and distance, "two-way swap" vs "one-way help". People in your own city come first. Press **Reach out** on a card to see the (simulated) connection message. Use "Edit my details" to change city or free time and watch the ranking change.
4. **Joint plan:** press "Make a joint plan", show who does what and what each person gains, then "We repaired it!" and the counter.
5. **Hindi:** press हिन्दी: every label, dropdown, reason and the skill-gap page switches, and the AI text is rewritten in Hindi.
6. **Data and the helper side:** press **Skill gap** in the header to open its page, show the chart and the one-sentence "biggest gap", then **Back**; then press "Start over", choose "I want to help people", join, and show the people near you who need your work.
Good inputs that always find three helpers: `My bag zip is stuck`, `My cycle tyre has a puncture`, `The kitchen tap keeps dripping`, `My plant leaves are turning yellow`, `Phone screen is very slow`, `मेरे बैग की ज़िप अटक गई है`.
**If the AI is slow or busy:** the server retries and switches to a backup model by itself. If it still fails, the page says so, uses clearly labelled keyword rules, and shows a **"Try AI again"** button; the demo can continue.

## Who does what
| | Role |
|---|---|
| **AI (OpenRouter free models or Gemini)** | Reads the typed/spoken problem (Hindi, English, Hinglish) and returns item, problem, skill, up to 3 likely causes with confidence, one follow-up question and a risk flag. Later writes the joint plan (max 5 steps, who does what, what each gains). |
| **Code** | Fixed safety rules the AI cannot override; helper matching and scoring; validation of every AI reply; signing the analysis so the plan step reuses exactly what the user saw; re-checking safety on the server; the skill-gap page and its "biggest gap" sentence; the session counter. |
| **Humans** | Decide whether to repair at all, do the repair with hand tools, stop if unsafe, call a qualified repairer or 112 when told to. |

## Safety design
- DIY is blocked by code for mains electricity, gas, batteries, overheating, fire/burning and pressure cookers, in English (incl. plurals), Hindi and Hinglish. Hindi terms match **whole words only** (`तार` is not found in `लगातार`; `आग` is not found in `आगे`).
- Blocked items get **no DIY plan and no peer helpers**. They get advice to contact a qualified professional (112 first for fire or gas) and a **list of the top 3 matching professionals** from 615 demo listings (electricians, gas technicians, appliance repairers, phone/electronics repairers, fire-safety inspectors, skilled handymen). The category of danger decides the trade (e.g. mains electricity -> electrician, gas -> gas technician, battery -> electronics repairer). Professionals are scored by code: right trade 40, same area 25, shared language 15, same free time 10, 10+ years of experience 10. The AI is not even called for blocked items.
- The AI's own reply is re-checked (item, problem, causes) and a `serious` risk flag blocks too. Ordinary hand-tool repairs are not serious risks.
- AI-written plans are checked against a narrower danger list (so "switch roles" or "iron the patch" pass); an unsafe or invalid plan is replaced by a template plan.
- `/api/match` and `/api/plan` accept only the server-signed analysis (HMAC), and re-run safety themselves.
- Photos are validated (type, magic bytes, size) and sent to the AI only from the server; anything the AI reports seeing in the photo goes through the same safety rules. User text is sent to the AI inside delimiters as data, never as instructions. All AI/user text is inserted with `textContent` (no `innerHTML`). Server binds to `127.0.0.1` only and checks Host/Origin.

## Matching (code, not AI)
Only people who offer the needed skill are listed. Score: skill 40, they need something I offered in return 25, same city 15 (same state 8), shared language 10, any shared free-time slot 10. Distance (km, from city coordinates) is shown for information. Shown with reasons and labelled two-way swap or one-way help. Ties go to the most recently joined profile.

## Data and ethics
- **Cities:** `data/cities.json` is built by `tools/build_cities.py` from the free GeoNames database (https://www.geonames.org, licence CC BY 4.0, attribution shown in the page footer): populated places with 1,000+ people (cities1000), localities, sections of a city and historical places removed. Villages under 1,000 people are not listed unless they are the seat of an administrative division (GeoNames includes those). Only city, state and country are kept (plus coordinates for distance). Hindi names come from GeoNames' alternate names where they exist; state and country names are translated for India and common countries and stay in English otherwise.
- **33 kinds of work**, 32 of which anyone can offer: repair and reuse (tailoring, carpentry, cycle repair, phone basics, shoe and sandal repair, toy repair, book and paper repair, furniture polish, wall painting, masonry, plumbing), food (cooking, baking, pickles and preserves), craft (knitting and crochet, embroidery, pottery, drawing), arts (music and singing, dance, photography, video editing), learning (school tutoring, spoken English, maths help, computer basics, online forms and apps), wellbeing (yoga) and sustainability (composting, gardening, saving water, sorting and reusing waste). Electrical appears in the list but is always blocked.
- **Asking to be taught is understood too.** "mujhe cake banana seekhna hai" is read as wanting to learn baking, not as something broken: the page marks it "Learning, not a repair", drops the likely-causes list, and the joint plan becomes a teaching plan. Hindi, English and Hinglish all work.
- 1,146 made-up peer profiles and 615 made-up professional listings, each marked "(demo)", spread over **97 real cities — 91 of them in India**, from the metros down to Shillong, Kohima, Itanagar, Port Blair, Darbhanga and Bikaner, plus six abroad.
- **Every one of those cities has a helper for all seven teachable skills and a professional for all six trades**, so wherever a user is, the best match is someone in their own city and a blocked item always lists a local professional. Tests check both, for every city, skill, time slot and language.
- Supply is deliberately even (about 100 helpers per skill in every city) while demand is not: cycle repair is wanted by 219 and offered by 106, computer basics by 208 against 97, spoken English by 196 against 97; at the other end water saving is offered by 97 and wanted by 12. That is what the skill-gap page is reporting.
- **Phone numbers, and the message a volunteer sends.** The onboarding asks for a phone number (**optional, with a Skip**) so that whoever you contact can reply to you. It stays in your browser: it is never sent to the AI, never saved on the server and never shown in anyone else's profile — it is only added to the end of a message you copy yourself. Every demo listing carries a number too, and they are all `+91 00000 xxxxx`: Indian mobile numbers start with 6, 7, 8 or 9, so these can never be issued to anybody and nothing here can reach a real phone.
- **Write a message.** On the helper side, each person who needs your work has a **Write a message** button. The AI writes a 50-to-60-word note in your name — greeting them, saying what you can help with, offering to meet somewhere public, making clear it is free — which you can edit, then copy with one press. The screen tells you to send it on WhatsApp or by SMS to the number shown, and says plainly that the number is a demo one. Without a key a template is used instead, labelled "not AI" like every other fallback. The AI is told never to ask for money, documents or personal details, and the result is rejected if it is the wrong length or mentions anything on the danger list.
- **Contacts and "Reach out".** Each demo listing carries one contact address so the page can show it and offer a **Reach out** button. Every address is on `demo.invalid` — RFC 2606 reserves `.invalid` so it can never resolve, which means nothing here can reach a real inbox even if it is copied out. There are no phone numbers at all: any plausible mobile number is somebody's real number. Pressing **Reach out** opens a confirmation screen saying a message has gone to that person, **and says on the same screen that nothing was actually sent** — the app has no mail service. It is there to show what a finished version would do.
- **Who is shown first.** Helpers in the user's own city are listed before everyone else, because the repair is done together in person; after that it is the highest score, then the newest profile, then the nearest. The score itself is unchanged, and the page says why the order is what it is.
- No street addresses. "Join" adds a profile only in server memory for the running session, and the join form never asks for an e-mail.
- Users are told not to enter personal details and that their text and photo go to an AI service (OpenRouter or Google Gemini, whichever you set up). Photos are not stored by this app; they live only in the request. Advise people not to photograph faces or documents.
- No CO2, weight or money figures are invented anywhere.

## Limits
- Keyword safety rules are deliberately broad and will sometimes block harmless items (e.g. "bulb", "wire", "plug"). A miss is still possible for unusual wording or spellings; this is not a certified safety system.
- AI text is written in the language selected at analysis time; switching language re-runs the analysis (one more AI call).
- Voice input needs Chrome with internet; it is not available everywhere.
- The static demo has no AI at all, and the safety rules are the same keyword rules, so the limits above apply to it too.
- Profiles, joined users and the repair counter live in memory and reset when the server restarts. Demo data only; no real people are matched or contacted.
- `electrical` appears in the skill list and on the skill-gap page, but electrical repairs are always blocked.

## Expected impact (not measured)
We expect, but have **not measured**, that matching a repair need with a nearby skill and a safe plan makes people somewhat more likely to try repairing instead of discarding, and that the swap model builds local skills. The "repairs reported" counter is a self-reported session count, not evidence of impact.
