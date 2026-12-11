# HunarSetu: complete project context (handoff file)

Read this first when starting a new chat. It records what the project is, what the owner asked for (verbatim where it matters), every decision taken, how the code works, how it was tested, the live state of GitHub/Pages/keys, what is unfinished, and the traps already hit. Last updated: 2026-12-10. Merged to `main` (PR #2), 117 tests passing. Newest change: the skill-gap chart moved to a page of its own (section 11a).

---

## 0. Prompt to paste into the next chat

> I am continuing the HunarSetu project. Read `HUNARSETU_CONTEXT.md` in the repo (repo `romeolanepat/hunarsetu`, branch `main`) fully before doing anything. Then run `python test_app.py` to confirm 109 tests pass. Do not delete or rebuild files unless I say so. Keep the safety rules, honesty labels ("not AI"), and the key-stays-on-the-server rule. Tell me honestly what you tested and what you did not.

---

## 1. TL;DR

- **What it is:** "HunarSetu" (हुनरसेतु, "skill bridge"), an AI web app for a sustainability software competition (SDG 12 responsible consumption, SDG 17 partnerships). Tagline: *"Before you throw it away, find the hands that can help you save it."* A person with a broken item is matched (by code) with a nearby person who has the skill, gets a safe two-person repair-and-learn plan written by AI; dangerous items (mains electricity, gas, batteries, fire, pressure cookers...) are blocked by fixed code rules and referred to qualified professionals instead.
- **Owner:** user `romeolanepat` (GitHub), builds this for a teacher/competition demo. Works on **Windows 11, Intel i3, 8 GB RAM, Chrome, normal internet**. Speaks Hindi and English. Wants it to "just work", wants honesty about what is tested.
- **Stack:** Python 3 standard library only (`server.py`), one `index.html` (plain CSS + JS, no framework), JSON data files, no database, no login. Server binds `127.0.0.1` only.
- **Two ways it runs:**
  1. **Local, with AI:** `run.bat` -> `server.py` -> browser at `http://127.0.0.1:8000` (or next free port). Needs a free AI key in `.env` (OpenRouter and/or Gemini).
  2. **Static demo (no AI), GitHub Pages:** `index.html` detects there is no server and answers everything in the browser with keyword rules + template plan, labelled "not AI". Live at https://romeolanepat.github.io/hunarsetu/ (Pages source = branch `claude/clever-clarke-62n6cp`, folder `/`). **A Pages site can never have AI** (the key would be public); the owner asked once for "the original one with AI enabled": the answer is run locally, or host `server.py` elsewhere (not done).
- **State of git:** PR #2 was merged into `main` on 2026-12-10. The skill-gap page (section 11a) was merged into `main` on the same day, and `main` was then **fast-forwarded onto `claude/clever-clarke-62n6cp`** (no force, no rewrite), so **both branches point at the same commit** and the live Pages site serves the current code. GitHub Pages is **still configured** to build from `claude/clever-clarke-62n6cp`; switching it to `main` (Settings -> Pages) is cleanup, not a fix -- until then, anything merged to `main` must also be pushed to that branch to reach the live site (`git push origin main:claude/clever-clarke-62n6cp`). New work should branch from `main`.
- **Biggest open items:** (a) real microphone round-trip never verified (no mic in the cloud sandbox); (b) `run.bat` never run on Windows; (c) Hindi wording never reviewed by a Hindi speaker; (d) OpenRouter never tested with a real key; (e) Pages source is still the old feature branch (switch it to `main`). See section 17.

---

## 2. The original brief (verbatim, from `HunarSetu_Claude_Code_Prompt.md`)

```
Build "HunarSetu", an AI web app for a sustainability software competition. The whole build must fit well inside 120 minutes, so keep it small and working.

## Idea
AI turns a broken item into a safe, two-person repair-and-learn plan, so less gets thrown away (SDG 12) through local partnerships (SDG 17).
Tagline: "Before you throw it away, find the hands that can help you save it."

## Constraints
- Must run on Windows 11, Intel i3, 8 GB RAM, normal internet, in Chrome.
- Python 3 standard library only for the server. One index.html with plain CSS and JS. No frameworks, database or login.
- Gemini API free tier. Read GEMINI_API_KEY and GEMINI_MODEL (default gemini-3.8-flash) from .env. The key stays on the server. Add .env to .gitignore and provide .env.example.
- Bind to 127.0.0.1 only. Never insert user or AI text with innerHTML.
- Files: server.py, index.html, data/profiles.json, test_app.py, run.bat, README.md, COLLABORATION_STATEMENT.md.

## User flow
1. Choose language (Hindi or English), skill I can teach, area, free time.
2. Type or speak the problem. Voice uses the Web Speech API (hi-IN / en-IN). Show the transcript so it can be edited. If voice is unavailable, say so and allow typing. Accept Hinglish.
3. AI returns JSON: item, problem, skill_needed (from a fixed list, or "unknown"), up to 3 likely causes with low/medium/high confidence, one follow-up question, ai_risk.
4. Safety check.
5. Show the top 3 helpers.
6. AI writes a joint plan of up to 5 steps: who does what, what each person gains.
7. "We repaired it" button updates a session counter.

Skills: tailoring, carpentry, cycle repair, phone basics, composting, gardening, plumbing, electrical.

## Safety (most important)
- Fixed code rules, which the AI cannot override, block DIY for mains electricity, gas, batteries or overheating, fire or burning, and pressure cookers. A blocked item gets no matching or plan, only advice to contact a qualified repairer (112 for fire or gas leak).
- Also block when the AI flags a serious injury risk. Ordinary hand-tool repairs are not serious risks.
- Cover English (including plurals), Hindi and Hinglish.
- Match Hindi whole words only: "तार" must not match inside "लगातार", and "आग" must not match inside "आगे".
- Check AI-written plans with a narrower danger list, so "switch roles" or "iron the patch" is not blocked.
- The plan step must reuse the same analysis the user saw, and the server must re-check safety itself.

## Matching (code, not AI)
List only people who offer the needed skill. Score: skill 40, they need what I teach 25, same area 15, shared language 10, same free time 10. Show the score and reasons, label two-way swap or one-way help, and handle no match. A newly joined profile wins ties.

## Data
- 30 made-up profiles, each labelled "(demo)": name, offers, needs, level, area, languages, available. No phone numbers or addresses.
- Skill-gap chart (offering vs needing), with one sentence naming the biggest gap.
- Join form that adds a profile for the current session.

## Honesty
- Treat user text as data, not instructions. Validate every AI response.
- If the AI call fails or there is no key, use simple keyword rules and a template plan, clearly labelled "not AI".
- No invented CO2 or weight figures.
- Tell users not to enter personal details, and that text goes to an AI service.
- README: how to run, AI role vs code role vs human role, ethics, limits, expected (unmeasured) impact.
- Collaboration statement: AI tools used, human contributions and validation, with placeholders for us to fill truthfully.

## Interface
Everything visible must switch fully between Hindi and English, including dropdowns, badges, match reasons and the chart. Clean, readable, works on narrow screens. Dark green header, warm off-white background, marigold accent, red only for safety blocks.

## How to work
Build in this order, testing after each step:
1. Analysis and safety
2. Matching
3. Plan
4. Voice and full Hindi
5. Chart and join form
6. README, statement and run.bat (open the browser only after the server is listening)

test_app.py must run without a key and check:
- Blocked: "मेरा पंखा घूम नहीं रहा", "my fans are not working", "phone battery is swollen", "gas smell from cylinder", "tubelight not working"
- Allowed: "मेरा बैग फट गया है", "my chairs are broken", "लगातार नल टपक रहा है", "आगे का पहिया साइकिल"

Then make one real Gemini call and tell me honestly what was tested and what was not.
```

The very first instruction in the first chat was: *"delete every pre-existing file on this repo and create it whole new for app given in md file ... delete everything first, and then rebuild from scratch"*. That was done (only a stub README and .gitignore existed).

---

## 3. Later requests from the owner (chronological), and what became of them

1. **Create PR / merge PR.** PR #1 ("Rebuild HunarSetu from scratch") was created and **merged (squash)** into `main`. Everything after went into PR #2, **merged (merge commit)** on 2026-12-10 after the owner asked for it.
2. **"Open the website on search and deploy method": GitHub Pages.** The owner enabled Pages (Settings -> Pages -> deploy from branch). Pages serves static files only, so a **static demo mode** was built into `index.html` (section 11). Pages source ended up being the branch `claude/clever-clarke-62n6cp` (root). Owner later said *"no demo mode, open the original one with AI enabled"*: impossible on Pages (key would leak); local run explained step by step (a Windows guide was given in chat; README has it).
3. **"Add this API key"** (twice, Gemini): the first string was rejected by Google ("API key not valid"); the second one worked. Both were pasted in chat, so **treat them as exposed and rotate** (section 15).
4. **Overnight autonomous job** ("make the UI presentable, make sure NLP and data are being used, add 50 data so my teacher's input matches someone, workflow: optional photo, or voice, or text; AI analyses; everything as the md file; make the website flawless; AI must never switch off"). Result: UI redesign, local NLP step, 50 more demo profiles (80 total), photo upload, model fallback chain, saved-answer reuse, "Try AI again" button, extensive audits.
5. **"Every problem that is not so big refers to professionals/electricians: add those portfolios too so they match with us."** Result: 36 demo professional listings; blocked items now show the top 3 matching professionals (still no DIY steps, no peer helpers).
6. **"Change API key from Gemini to a free OpenRouter key."** Result: provider layer (OpenRouter first if its key is set, Gemini as backup). The owner **declined to provide an OpenRouter key**, so OpenRouter was never tested with a real key (only an invalid-key request proving the endpoint is reachable, HTTP 401).
7. **`/goal`: the new onboarding flow** (verbatim in section 4). This replaced the old long-page UI with a one-question-per-card onboarding. A Stop hook (`/goal`) then repeatedly rejected completion for three reasons that cannot be fixed from the cloud sandbox (real mic, Windows, Hindi review) plus "every city". The owner cleared the goal with `/goal clear`.
8. **Latest:** "update the website, also update the md file so I can continue in a new chat; the md file should contain every info of hunarsetu". This file is the result.

---

## 4. The onboarding flow the owner specified (verbatim)

```
when user goes on website - a "" step onboarding card asking these questions respectively

why are you here ?? 2 options , offer help to needy ones and asking help ( you can reframe options for better sentence formation , this law applies everywhere )

when user click ask help , ask them in optional  what help can you offer ... give them the list of work where they can offer there help , and move on next question .. if they select offer an help , directly move to next question

ask them there name

then ask them there free time

after  that ask them there city , import atlas , every city in world should appear on list , like it happens on google , make it for city only , not locality .. city , state (if there ) , country

if they selected to seek help in first question , then show them these onboarding question one by one

upload an image of issue showing appliance , location or anything that shows a issue ( like a failed engine , or land pollution , or water pollution ) this step should be optional so provide user an option to skip it ( this shows use of CV)

then in next slide ask them to speak about issue verbally  provide them an option to speak about it ( this shows NLP) , below , provide a box where they can see what AI interpreted by thier voice .. so they can edit mistakes from there .... also they can write keyboard if they dont want to speak

in final onboarding card , show them there detail

name
area
free time
what help they need ( show image if uploaded ) , else show them their input through mic or keyboard

then search for help button below

do these all things then we will move forward ..... make no mistakes
```

### How it was implemented, and the interpretations taken

| Spec line | Implementation |
|---|---|
| Step 1: why are you here, 2 options | "I need help with a problem" / "I want to help people" (cards; choosing advances) |
| Ask-help -> optional "what help can you offer" list | Seekers get the optional card "Can you help someone in return?" with 7 kinds of work + **Skip**. Used for two-way swaps. |
| Offer-help -> "directly move to next question" | Followed literally (final decision): helpers skip the work question and go to Name. **Their work is asked optionally on the final "welcome" screen** ("Want more exact matches?") so they can still be matched. (An earlier version asked helpers for work first; the owner's hook said that contradicted the spec, so it was changed.) |
| Name, free time | Name (2-30 chars, no phone/email/URL); free time = any of 3 slots (weekday evenings, weekend mornings, weekend evenings) |
| City, atlas, every city, city/state/country, no localities | Google-style autocomplete over **161,900 cities and towns** (GeoNames `cities1000`: 1,000+ people or admin-division seats; localities, sections, historical places removed). Shows *City, State, Country*. Works with Hindi script and alternate spellings (Bombay, Calcutta, Bangalore, Allahabad, Munchen...). Places not in the list can be typed in (last dropdown row "My place is not listed") with a country. Villages under 1,000 are intentionally not in the list. |
| Photo step (optional, skip, CV) | File picker + camera + drag/drop; shrunk in browser (max 1024 px, JPEG, under ~850 KB); sent to the AI as an image; Skip button. A photo alone is enough to search. |
| Speak step (NLP), editable box, keyboard allowed | Big microphone button (Web Speech API, `hi-IN` in Hindi UI, `en-IN` in English UI), textarea "What the AI heard (fix any mistakes here)", typing always allowed, live local NLP panel (language Hindi/English/Hinglish + repair keywords). 15 s no-speech timeout with messages. |
| Final card: name, area, free time, help needed (image if uploaded, else the words) | Review card: Name, City, Free time, Can help with, Help needed = **the photo if one was uploaded, otherwise the words**; each row has an Edit link; button **Search for help** (seekers) / **Join as a helper** (helpers). |
| "area" | Shown as "City" |

Step counts: seeker = 8 cards (role, offers, name, free time, city, photo, say, review); helper = 5 cards (role, name, free time, city, review).

---

## 5. Repository map

```
server.py              Python stdlib server + all logic (about 1,150 lines)
index.html             the whole front end: CSS, i18n, wizard, results, static engine (about 1,100 lines)
run.bat                Windows launcher (picks py -3 or python, server opens the browser once listening)
test_app.py            109 unit/integration tests (about 1,200 lines), run: python test_app.py
README.md              user-facing documentation (how to run, flow, safety, matching, data, limits, demo script)
HUNARSETU_CONTEXT.md   this file
COLLABORATION_STATEMENT.md   template with [PLACEHOLDERS] the team must fill truthfully
.env.example           documented variables (copy to .env)
.gitignore             .env, __pycache__/, *.pyc, .venv/, .DS_Store, Thumbs.db
data/
  profiles.json        754 demo peers ("(demo)"), each with a real city "loc" (391 KB)
  professionals.json   615 demo professionals ("(demo)"), each with a real city "loc" (283 KB)
  rules.json           SHARED by server.py and index.html: safety terms, keyword lexicon, templates, trade map (see 8)
  cities.json          161,900 cities (built from GeoNames, ~11 MB, ~4.5 MB gzipped)
tools/
  build_cities.py      builds data/cities.json from GeoNames downloads
  demo_data/           the throwaway generators that produced profiles/professionals (JSON is canonical)
  e2e/                 Playwright browser audits + API fuzz script (see 13)
```

Not in the repo: `.env` (gitignored; exists only in the cloud container), screenshots, the GeoNames raw downloads.

---

## 6. Environment variables (`.env`)

```
OPENROUTER_API_KEY=            # free OpenRouter key (https://openrouter.ai/keys), ":free" models need no card
OPENROUTER_MODEL=nvidia/nemotron-3.5-lightning:free        # TEXT ONLY; the suffix matters (see below)
OPENROUTER_FALLBACK_MODELS=google/gemma-4-31b-it:free,google/gemma-4-26b-a4b-it:free,openrouter/free,nvidia/nemotron-3.5-super-vl:free
OPENROUTER_TEXT_ONLY_MODELS=nvidia/nemotron-3.5-lightning:free,nvidia/nemotron-3.5-lightning  # skipped when a photo is sent
GEMINI_API_KEY=                # https://aistudio.google.com/apikey
GEMINI_MODEL=gemini-3.8-flash  # the brief's default; real, but often returns 503 "high demand"
GEMINI_FALLBACK_MODELS=gemini-3.5-flash-lite   # this one answered most requests in testing
AI_PROVIDER=auto               # auto | openrouter | gemini
PORT=8000                      # optional; if unset the server tries 8000..8010
```
- `load_env()` reads `.env` (UTF-8 with BOM tolerated), never overrides real environment variables (so `GEMINI_API_KEY="" python server.py` forces "no key" in tests).
- **The owner asked on 2026-12-10 for `nvidia/nemotron-3.5-lightning`.** Two traps, both checked against `https://openrouter.ai/api/v1/models`: (a) the slug in OpenRouter's own doc page is the **paid** variant ($0.025/M in, $0.10/M out); the free one is the same id **with `:free`**, and that is what is configured. (b) It is **text only** (`input_modalities: ["text"]`), unlike every other model in the chain. A photo sent to it returns HTTP 400 and would also put it in the 60 s cooldown, slowing the next text request, so `or_model_chain(image=True)` drops models listed in `OPENROUTER_TEXT_ONLY_MODELS`; if that would empty the chain the chain is kept as-is. Free-model limits (OpenRouter docs): **20 requests/minute, 50/day** under $10 of credits ever purchased, 1000/day at or above it.
- `auto`: OpenRouter first if its key is set, then Gemini if its key is set. With neither key the app runs in keyword mode, labelled "not AI".
- OpenRouter free model names change often; verified list on 2026-12-08 (15 free models) was fetched from `https://openrouter.ai/api/v1/models` (public). Gemini 2.5 flash returned 404 "no longer available to new users".

---

## 7. Server (`server.py`) in detail

**Server basics:** `ThreadingHTTPServer` on `127.0.0.1`; checks `Host` (127.0.0.1/localhost only, blocks DNS rebinding) and `Origin` on POST; sets CSP (`default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; connect-src 'self'; img-src 'self' data:`), `X-Content-Type-Options`, `Referrer-Policy`, `Cache-Control: no-store` (cities.json: `public, max-age=3600`). Body limits: 16 KB, except `/api/analyze` 2 MB (photo). Text limit 600 chars. Photo: JPEG/PNG/WEBP only, magic bytes checked, decoded size under 1.2 MB. `main()` picks the first free port 8000-8010 (unless `PORT` set), prints the AI status, and opens the browser (`--open`) only after the socket is listening.

**GET routes (whitelist only):** `/`, `/index.html`, `/data/rules.json`, `/data/cities.json`, `/api/profiles` (profiles, stats, repaired counter, `ai_configured`, `provider`, `models`, `pro_count`). Everything else, including `.env`, `server.py`, `/data/profiles.json`, is 404.

**POST routes:**

| Route | Body | Returns |
|---|---|---|
| `/api/analyze` | `{text, lang, image?{mime,data}}` (text may be empty only if image) | blocked: `{blocked:true,categories,emergency}` (no token). else `{analysis, token, source ai\|rules, note, model, provider, cached, photo used\|not_analysed\|none, nlp, skill_by, nlp_agrees}` |
| `/api/match` | `{analysis, token, text, lang, me, skill?}` | `{blocked:false, skill, matches[3]}` (each `{profile, score, reasons, type, swap}`) |
| `/api/plan` | same + `helper_id, answer?` | `{plan{steps[],gain_me,gain_helper}, source, note, model, provider, cached, type}` or blocked |
| `/api/pros` | `{categories[], me}` | `{trades, pros[3]}` (professionals for blocked items) |
| `/api/join` | `{name, offers[] (may be empty), free[], lang, loc}` | `{profile, key, profiles, stats}` (`key` = secret to edit later; never listed publicly) |
| `/api/offers` | `{id, key, offers[]}` | updates the helper's work; wrong key -> 400 |
| `/api/needy` | `{offers[], free[], lang, loc}` | `{people[3], total}` people who need help |
| `/api/repaired` | `{}` | `{repaired: n}` session counter |

`me` = `{offers[] (work I can give in return, may be empty), free[] (1-3 slot ids), lang "hi"|"en", loc}`; `loc` = `{city, city_hi, state, country, geo, lat, lon}` where `geo` is a GeoNames id (>0), or a typed-in place `{..., geo:0, custom:true}`. Slot ids: `weekday_eve`, `weekend_morn`, `weekend_eve`. Skill ids: `tailoring, carpentry, cycle repair, phone basics, composting, gardening, plumbing, electrical`. Joining/offering `electrical` is rejected.

**Signed analysis ("the plan step must reuse the same analysis the user saw"):** after a successful analysis the server returns `token = HMAC-SHA256(secret, canonical-JSON({a: analysis, t: text, l: lang}))`; the secret is random per server process. `/api/match` and `/api/plan` accept only analyses whose token verifies, then **re-run the safety rules themselves** (user text + AI fields). A blocked analysis returns no token, so match/plan cannot be called for it.

**AI layer (all in `server.py`):**
- `call_ai(system, user, max_tokens, image)` tries providers in `active_providers()` order; returns the model's JSON dict with `_model` and `_provider` added (popped before use).
- `call_openrouter`: POST `https://openrouter.ai/api/v1/chat/completions`, `Authorization: Bearer`, `X-Title: HunarSetu`, image as `image_url` data URL; chain of models with 2 attempts each, short backoff on 408/429/5xx, treats a 200 body with an `error` object as failure, 90 s budget.
- `call_gemini`: POST `.../v1beta/models/<model>:generateContent`, key in `x-goog-api-key` header, `responseMimeType: application/json`, image as `inlineData`, model chain, 75 s budget.
- **Cooldown:** a model that just failed is tried last for 60 s (`_cooldown`), so a busy model does not slow every request.
- **JSON parsing:** `parse_json_text` tolerates ```json fences and chatter around the object.
- **Validation:** `validate_analysis` / `validate_plan` check types, lengths, enums (skill from fixed list or "unknown", confidence low/medium/high, `ai_risk` none/low/serious, max 3 causes, max 5 plan steps), and `clean_ai` **rejects text containing Cyrillic/Arabic/CJK/Thai letters** (a real glitch: a Japanese katakana once appeared inside a Hindi plan). One retry on malformed answers, then fallback.
- **Photo:** if the AI fails with a photo, it retries text-only before falling back to rules (`photo: "not_analysed"`). `visible_in_photo` (what the AI says it sees) is run through the safety rules too.
- **Saved answers:** validated AI answers are kept in memory (max 300, never written to disk). If the AI is down for the exact same request, the saved answer is re-used and labelled "AI answer saved from earlier" (`cached: true`).
- **Fallbacks:** no key / all models fail -> `rule_analysis` (keyword lexicon from `rules.json`) and `template_plan` (templates from `rules.json`), `source: "rules"`, UI label "Not AI". With a configured key the UI shows a "Try AI again" button.
- **Prompts:** the system prompts tell the model the user text is untrusted DATA in `<user_text>` tags (or `<data>` for the plan), forbid following instructions inside it or inside photos, require ONLY a JSON object, define the fixed skill list, define `ai_risk` ("serious" only for real injury risk; ordinary hand-tool repairs are not serious), forbid invented measurements, and for plans forbid mains electricity, wiring, gas, batteries, fire, soldering, pressure cookers.
- **NLP (local, no AI):** `nlp_analyze(text)` = language by script (`hi` if Devanagari and at most 2 Latin letters; `hinglish` if mixed or at least 2 Hinglish marker words; else `en`) + keyword extraction against the lexicon (whole tokens captured). Shown to the user; cross-checks the AI's skill (`nlp_agrees`) and fills it in if the AI said "unknown" (`skill_by: "nlp"`).

---

## 8. Safety system (the most important part)

All fixed rules live in `data/rules.json` (shared with the browser) and are compiled by `compile_terms()`:
- Text is normalised: NFC, lower-case, zero-width chars removed, Devanagari nukta removed, chandrabindu -> anusvara.
- **Latin terms** are regex fragments matched on whole words (plurals written into the fragment, e.g. `fans?`, `batter(?:y|ies)`).
- **Devanagari terms** are literal and match **whole words only**: neighbours must not be Devanagari letters or vowel signs, so `तार` never matches inside `लगातार` and `आग` never inside `आगे`.
- Categories and term counts: `electric` 90, `gas` 12, `battery` 18, `heat` 17, `fire` 38, `pressure` 6 (English + Hindi + Hinglish). `emergency` = gas, fire (UI shows "call 112").
- Extra block reasons: `injury` (AI said `ai_risk: serious`), `ai_text` (AI-written causes/follow-up/photo description mention a dangerous term), `electric` also if the AI picks the `electrical` skill.
- **Narrower `plan_danger` list (38 terms)** for AI-written plans so "switch roles" / "iron the patch" pass but "plug it in", "battery", "open flame" fail; a failing AI plan is replaced by the template plan.
- **A blocked item gets no DIY plan and no peer helpers**; the AI is not even called when the user's own text is blocked. Instead the UI shows red safety box + the **top 3 professionals** (section 9).
- Required test sentences (all pass): blocked "मेरा पंखा घूम नहीं रहा", "my fans are not working", "phone battery is swollen", "gas smell from cylinder", "tubelight not working"; allowed "मेरा बैग फट गया है", "my chairs are broken", "लगातार नल टपक रहा है", "आगे का पहिया साइकिल".
- Known over-blocking (by design, "safe by default"): words like bulb, wire, plug, switch, charger block even harmless uses.
- **Out of scope (added 2026-12-10, after a peer typed "i need help making cake"):** HunarSetu covers eight repair skills and nothing else, so anything outside them comes back `skill_needed: "unknown"`. It used to answer with the template causes ("Could be wear and tear") and "this looks like an ordinary hand-tool repair", which read as the app being broken rather than the request being outside its scope. Now: the say/type step states what the app covers before anything is typed (`scope_hint`); when the skill is unknown **and** the source is `rules`, the invented causes are replaced by an honest note (`scope_none` + `scope_body`) and the safety line becomes `safe_unmatched` ("none of the dangerous words were found ... we did not recognise the item"), which claims less without weakening the check. The existing skill chooser is untouched. When the AI is on, real AI causes are still shown. Covered by five checks in `audit_onboarding.js`.
- Other security: user/AI text inserted only with `textContent`/`createTextNode` (the string `innerHTML` does not appear in `index.html`; a test enforces it), photo validation, Host/Origin checks, body limits, key never sent to the browser, HMAC token, edit keys for helpers, no files served except the whitelist.

---

## 9. Matching and scoring (all code, no AI)

**Ordering (changed 2026-12-11, at the owner's request):** a helper in the user's **own city comes first, whatever the score** -- the repair is done together, in person, so a neighbour beats a better-scoring stranger two states away. Then score, then newest joined, then nearest. `same_city()` compares GeoNames ids, so a typed-in place (geo 0) never counts. The page carries a line saying why a 75 can sit above an 85 (`order_note`). The scores and their weights are untouched, so the README's table still holds. Measured over every city x skill x language x time slot, with and without work offered in return: the top match is local in **4074 of 4074** lookups.

**Ordering among equal scores:** nearest first, after the newest-joined rule. With 754 profiles a two-way swap 1,600 km away was being listed above an equally scored one in the next district. Scores themselves are untouched; `km_between` in `server.py` mirrors `km` in the page, and the browser engine sorts the same way.

**Peers (`score_profile`)**, only profiles that offer the needed skill: skill **40**; they need something I offer in return **+25** (two-way swap, else one-way help); same city **+15** (`geo` equal and non-zero) or same state **+8** (same `state` and `country`); shared language **+10** (user's current UI language vs profile languages); any shared free-time slot **+10**. Sort by score, then newest joined profile (`seq`) wins ties. Top 3. Distance in km is displayed (haversine from stored lat/lon; hidden for typed-in places).

**Professionals (`score_pro`)** for blocked items: right trade **40**; same city **+25** (state **+12**); language **+15**; free time **+10**; 10+ years **+10**. `top_pros` guarantees the best pro of each relevant trade is included first (so gas+fire shows both kinds), then fills by score. Category -> trades (`trade_map`): electric -> electrician; gas -> gas_technician; battery -> electronics_repair; heat -> appliance_repair, electrician; fire -> fire_safety, electrician; pressure -> appliance_repair; injury -> handyman; ai_text -> handyman, electrician.

**People who need help (`do_needy`)** for new helpers: with no work chosen yet, anyone with a need qualifies (base 30, reason "any"); once the helper names work, only people who need it (base 40, reason "skill"); plus city/state, language, time bonuses.

---

## 9a. The skill list and learning requests (added 2026-12-11)

The owner typed **"mujhe cake banana seekhna hai"** and got nobody, because the app knew eight repair skills.

- **33 skills now** (32 offerable; electrical is still always blocked), defined entirely in `data/rules.json` by `tools/demo_data/07_add_skills.py`: each has `skill_name`, `kw` (English regex fragments + Devanagari + Hinglish), `item` and three `causes`, in both languages. Adding another skill means adding it there; `server.SKILLS`, the page's `SKILLS`, `SKILL_ICON` and `LBL.skill` must be extended to match, and a test now asserts the page's list equals the server's.
- **A learning intent.** `rules.json.learn` holds markers ("learn", "teach me", "seekhna", "sikhna", "सीखना", "सिखाइए", "kaise banate"...). `is_learning(text)` in `server.py` and `isLearning()` in the browser engine decide it; `/api/analyze` returns `intent: "learn" | "fix"`. When it is a learning request the page shows a "Learning, not a repair" chip, replaces the likely-causes list with one line naming the skill, uses `follow_learn` for the follow-up question and `safe_learn` / `risk_low_learn` for the safety wording, and `template_plan(..., learning=True)` uses `plan_tpl_learn`, a teaching plan instead of a repair one. **Safety is untouched**: the rules run on the text either way, so "teach me to fix my fan" and "mujhe gas cylinder theek karna seekhna hai" are still blocked, and a test pins that.
- **Keywords may never reuse a word the safety rules block** (oven, gas, cooker, microwave, toaster), since such text is blocked before any skill is worked out. Both the generator and a test enforce it. Consequence to know: "learn baking in the oven" is still blocked. Safe by default, as everywhere else.
- **Three bugs the owner's own run exposed (2026-12-11), all with the AI switched on:**
  1. The analysis prompt only ever described repairs, so for "i want to learn making cake" the model answered `skill_needed: "unknown"` with **no causes at all**. The prompt now says the person may want to be taught, tells the model to pick the closest skill either way, and allows `causes` to be empty.
  2. The page rendered a **"Likely causes" heading with nothing under it**, and the repair safety line, because `unmatched` and `learning` were only applied when `source === "rules"`. They now hold whatever produced the analysis, and the causes block is skipped when the list is empty.
  3. The page claimed **"The AI and the keyword check agree on the skill"** at the same time as "The AI was unsure, so the keyword check chose the skill". After the NLP fills a gap the AI left they match by construction; `agree` now also requires `skill_by == "ai"`.
- **A JS syntax error reached the browser** while fixing the above (a ternary missing its `:null`), and all 128 tests still passed, because the JS tests only parsed the i18n and engine blocks. `test_the_whole_page_script_parses` now runs `node --check` over every inline `<script>`; putting the bug back fails it.
- **A bug this found:** the browser engine carried its own hard-coded list of eight skills (`const SK=[...]`), so in the static demo `stats()` counted only those and the skill-gap chart printed **NaN** for the other 25. It reads `rules.json` now, and a test fails if a literal list comes back.

## 10. Data

**Phone numbers and the outreach message (added 2026-12-11, at the owner's request).**

- **A phone step in the onboarding**, for both roles, after the name: `q_phone`, validated by `validPhone` (7-15 digits, or empty). It is **optional with a Skip**, deliberately: this is a public demo and nobody should have to give a real number to try it. Step counts are now seeker 9, helper 6.
- **The number never leaves the browser.** `S.phone` is not in `me()`, not posted to `/api/outreach`, not stored in a joined profile and not in the public profile list. `fullMessage()` appends it to the copied text in the page. A test spies on the AI call and fails if the number appears in the prompt.
- **Demo numbers are impossible numbers.** `tools/demo_data/08_add_phones.py` gives every demo person `+91 00000 xxxxx`. Indian mobile numbers begin 6-9, so this range can never be issued and nothing in the public demo can message a real phone. A test pins the format and fails on anything that looks like a real mobile.
- **`POST /api/outreach`** (`do_outreach`): takes `{lang, person_id, name, offers}`, returns `{message, source, note, model, provider, person:{name, phone, city, needs}}`. `OUTREACH_SYSTEM` asks for 50-60 words, first person, warm and specific, and forbids asking for money, documents or personal details, and inventing prices, qualifications or numbers. `validate_outreach` rejects anything outside 35-90 words or matching `PLAN_DANGER`, and falls back to `template_outreach`, labelled "not AI". The static engine has `outreachTemplate` so GitHub Pages can do the same.
- **The screen** (`mode "reach"`, `renderReach`): the message in an editable textarea, a provider/model badge or the "Not AI" chip, **Copy the message** and **Copy the number** (clipboard API with a `execCommand` fallback), how to send it by WhatsApp or SMS, a notice that the number is a demo one, and Back to the list / Back to home.
- Covered by eight unit tests, five fuzz cases in `tools/e2e/fuzz_api.py` and twelve checks in the browser audit, in all three modes.

**Contacts and the "Reach out" screen (added 2026-12-11, at the owner's request).** Every demo peer and professional has a `contact` field, generated by `tools/demo_data/06_add_contacts.py` from the name, e.g. `asha.verma@demo.invalid`. The domain matters: RFC 2606 reserves `.invalid` permanently, so none of these can ever resolve or receive mail even if a visitor copies one out. **No phone numbers were added** -- any plausible Indian mobile number is somebody's real number -- and a test asserts the only `@` in the demo data is the contact field and that no 10-digit runs appear anywhere. The join form still never asks a real user for an address. Pressing **Reach out** on any card opens mode `"sent"` (`renderSent`), which says a message has gone to that person's inbox, names the address, says what happens next, **and carries a notice that nothing was actually sent** and that the app has no mail service. Buttons: "Back to home" (`resetAll`) and "Back to the matches". Nothing is posted to the server; `reachOut()` only sets `S.sentTo` and switches mode. Checked by the browser audit in all three modes.

- **`data/profiles.json`:** 1,146 made-up peers, ids `d01..`, names `"X (demo)"` and `name_hi` `"... (डेमो)"`. Fields: `id, name, name_hi, offers[], needs[], level (beginner|intermediate|expert), languages[], available[], loc{...}`. Joined helpers add `joined:true, seq`. The first 80 are the original hand-written set (varied availability and languages); the rest were generated on 2026-12-11 by `tools/demo_data/05_more_cities_and_pros.py` to cover **all 32 offerable skills in each of 97 cities, 91 of them Indian**. Generated helpers offer **three skills each** (`PER_HELPER`), so a city needs 11 people rather than 32. Supply is even by construction (~97-113 per skill, electrical still 3); demand is weighted hard towards the skills people most want taught, or the chart would report nothing: cycle repair 219 needing vs 106 offering (the "biggest gap"), computer basics 208 vs 97, spoken English 196 vs 97, water saving 12 vs 97.
- **Why the generated helpers are all bilingual and free at all three times.** Each city gets exactly one generated helper per skill, so that helper has to win on "same city". The score gives city 15, state 8, language 10, time 10 -- so a local helper missing the time slot or the user's language loses to one in the next city, and Patna stopped showing Patna. A city therefore counts as covered only when a helper there has all three slots **and** both languages; otherwise a full-time bilingual one is added alongside. Result, checked by tests over every city x skill x language x time slot: the top match is local in **4074 of 4074** lookups, and a local professional appears in **776 of 776** blocked cases. The original 80 keep their varied availability, so the "same free time" and "shared language" reasons still vary in the metros.
- **`data/professionals.json`:** 615 made-up pros `p01..`: electrician 106, appliance_repair 103, electronics_repair 103, gas_technician 102, handyman 102, fire_safety 99. **Every one of the 97 cities has all six trades**, so every blocked category resolves to someone local. Fields: `id, name, name_hi, trade, years, loc, languages, available`. No phone numbers, no addresses, no licences (UI says: check ID and licence in real life).
- **`data/rules.json`** (shared): `rules` (safety terms), `emergency`, `plan_danger`, `kw` (keyword lexicon per skill, English/Hindi/Hinglish), `item`, `causes`, `follow` (fallback texts, en/hi), `skill_name`, `plan_tpl` (template plan en/hi), `hinglish_markers`, `trade_map`, `trade_name`.
- **`data/cities.json`:** `{source, c:[[cc,name]...252], a:[state names...3686], r:[rows...161900]}`, row = `[geonameid, name, ascii or "", hindi names "a|b" or "", state idx or -1, country idx, lat, lon, population, other spellings "a|b" (100k+ cities only)]`, sorted by population descending. Built by `python tools/build_cities.py <folder with cities1000.txt, admin1CodesASCII.txt, countryInfo.txt>` from https://download.geonames.org/export/dump/ . GeoNames licence **CC BY 4.0**; attribution is in the page footer and README. Measured in Chromium: load+index ~0.35 s, search 1-30 ms, ~47 MB heap.
- **Cleanliness checks (tests):** every demo `loc.geo` exists in cities.json with matching city/state/country; no phone-like numbers or emails in demo data.

---

## 11. Front end (`index.html`)

**Layout:** header (logo, **Skill gap** link, language toggle English/हिन्दी, AI status chip, tagline) over a centered onboarding card with step label and progress bar; results view (summary bar, analysis, professionals or helpers, plan); skill-gap page (its own view, see 11a); helper "welcome" view; footer with disclaimer + GeoNames credit. Colours (CSS variables): dark green `#123626/#1f4d3a/#2c6b50`, warm off-white `#faf6ee`, marigold `#f2a900`, red `#b3261e` **only** for safety blocks and errors. All text colours pass WCAG AA (lowest 4.61:1).

**State:** one object `S` (role, offers, name, free, loc, photo, text, step, mode wizard|results|done|skills, backMode, analysis fields, matches, plan, pros, aiOn, etc.). Rendering is plain functions that rebuild DOM from `S` (`renderAll`, `renderStep`, `renderResult`, `renderHelpers`, `renderPros`, `renderPlan`, `renderDone`, `renderChart`). Elements are created by `el(tag, props, ...kids)` (no innerHTML anywhere).

**i18n:** one `T = {en:{...}, hi:{...}}` block between `/*I18N-START*/` and `/*I18N-END*/` (about 220 keys, each present in both languages; a test checks parity, dynamic keys, and that every key used by the page exists) plus `LBL` (skill/trade/slot names), `HI_PLACE` (Hindi names for Indian states and ~55 countries). Language switch re-renders everything and, on the results page, **re-runs the analysis (and plan)** so AI text comes back in the new language (one extra AI call).

**Wizard functions:** `stepsFor(role)`, `stepContent(id)`, `stepOK/stepMsg`, `next()/go()/jump()`, `cityBox()` (combobox with ARIA, keyboard, debounce, typed-place panel), `photoBox()/onPhoto()/compress()` (FileReader, canvas, JPEG), `sayBox()/toggleMic()/paintNlp()` (Web Speech API, 15 s timeout, messages `v_na, v_denied, v_nospeech, v_net, v_err`), `reviewBox()`, `startSearch()/runAnalysis()/doMatch()/doPlan()/startJoin()/updateOffers()`.

**Browser engine (`makeEngine(DATA)`, between `/*ENGINE-START*/` and `/*ENGINE-END*/`):** a JavaScript port of the safety rules, NLP, scoring, validation, needy, template plan and professionals, driven by the same `rules.json`. It powers (a) the live NLP preview in the speak step in every mode and (b) the whole **static demo mode**: on load the page tries `GET api/profiles`; if that fails (GitHub Pages) it fetches `data/rules.json`, `data/profiles.json`, `data/professionals.json` and answers all `api/...` calls in the browser (`staticApi`). A banner explains "Static demo mode". Photos are accepted in the UI but not analysed there; nothing leaves the browser. Tests run this engine under Node and require identical safety/NLP/professional-ranking results to Python.

**All API paths in the page are relative** (`api/analyze`), so it works under `https://user.github.io/hunarsetu/`.

### 11a. The skill-gap page (`#skills`)

The owner asked (2026-12-10) for the skill-gap chart to be **its own page, not on the home page**. Before, `#chart-card` was shown underneath both the results and the helper "welcome" view (`showMode` hid it only on the wizard). Now:

- `#chart-card` sits inside a new view container `<div id="skills">`, a fourth mode beside `wizard`, `results` and `done`. `showMode("skills")` shows it and hides the rest; `renderAll` draws the chart **only** in that mode.
- It is reached by the **Skill gap** link in the header (`#btn-skills`, a `.pill.lnk` button, marked `aria-current="page"` while open) and left by **Back** (`#btn-skills-back`), which returns to `S.backMode` -- whatever view you came from, onboarding or results.
- **Routing is the URL hash.** `openSkills()` sets `location.hash="#skills"`, `closeSkills()` clears it, and a single `hashchange` handler `onHash()` is the only thing that changes the mode, so the browser's Back/Forward buttons work and `.../#skills` can be bookmarked or shared. `onHash()` also runs once at boot, so a deep link opens the page straight away.
- If the profiles have not loaded yet (deep link on a slow connection), the page shows `chart_wait` and `loadProfiles()`'s `renderAll()` fills it in.
- New i18n keys (en + hi): `nav_skills`, `skills_back`, `chart_wait`. The Hindi ones, like all Hindi in the project, are **not yet reviewed by a Hindi speaker** (open item 5).
- The audit `audit_onboarding.js` now asserts the chart is **absent** from the results page, then opens the page from the header, checks the 8 rows, the biggest-gap sentence and the `#skills` URL, and checks Back returns to the results.

---

## 12. Honesty/labelling rules the project follows (keep them)

- AI output is always labelled: "Written by AI . <Provider> . <model>", or "AI answer saved from earlier", or **"Not AI: keyword rules"** with the reason.
- The static demo never claims AI. No invented CO2/weight/money figures anywhere. "Repairs reported" is a self-reported session count, not evidence of impact.
- Demo people/professionals are fictional and labelled "(demo)"; professionals have no contact details and the page says to check ID/licence and get a written quote.
- Privacy copy: do not enter personal details; text, voice transcript and photo go to the AI service (OpenRouter or Gemini). Photos are not stored by the app.
- When reporting to the owner: say plainly what was tested and what was not.

---

## 13. Testing

**Unit/integration:** `python test_app.py` (no key, no internet needed; 117 tests, about 2 s). Classes: Safety, Analysis, Matching, Join, Plan, HTTP, StaticDemoParity (Node-based parity of safety/NLP/professionals/i18n keys; skipped if Node missing), Photo, ModelFallback, NLP, DemoCoverage (every skill always yields 3 matches for every combination of city/time/language; Patna has a local helper for every skill), AiCache, ForeignScript, Professionals, OpenRouter (mocked HTTP; includes the free-variant and photo-routing checks), CityData, HelperJourney, RunBat (static checks on the batch file, which cannot be executed on Linux). The tests never read `.env` (they clear AI env vars and mock `call_gemini` / `_post_openrouter`).

**Browser audits (need Node + Playwright; run from `tools/e2e`; servers on 8123 (real server) and 8124 (`python -m http.server 8124` in the repo root = static mode)):**
- `node audit_onboarding.js <server|static|live> <desk|mob>`: about 100 checks of the full flow in both roles: step order, validation messages, city search (Patna, Pune, Sydney, New York, London, Tokyo, Dhaka, Nairobi, Sao Paulo, Mumbai, Hindi names, locality exclusion, "No city found", typed-in place), photo add/remove/skip, simulated voice (mocks `SpeechRecognition`), live NLP, review card (image instead of words), results, plan, Hindi switch with no English leftovers, start over, blocked flow with professionals, helper journey and optional work update, stray "null/undefined" check, horizontal overflow, console errors. `live` targets the real GitHub Pages URL.
- `audit_edge_cases.js`: photo-only search with real AI, Hindi voice flow, no-key (port 8125) and bad-key (port 8126) fallbacks. Start those servers with `GEMINI_API_KEY="" PORT=8125 python server.py` and `GEMINI_API_KEY="AQ.invalid" PORT=8126 python server.py`.
- `check_real_speech_api.js`: exercises the **real** (not mocked) browser speech API; in the sandbox it starts, shows "Listening...", then times out with the no-speech message.
- `check_city_search.js`: timings and sample queries for the city list.
- The static-mode pages log two `404`s for `api/profiles` in the console: that is the **by-design** probe that detects there is no Python server. Not an error.
- `python tools/e2e/fuzz_api.py [port]`: abuse tests (Host/Origin, path probing, oversize, malformed JSON, forged/tampered tokens, bad photos, bad locations, join/offers keys).
- Last results (2026-12-10): all green on static desktop and mobile, live Pages, real server with live Gemini (analysis written by `gemini-3.5-flash-lite` because `gemini-3.8-flash` was overloaded), photo-only search worked ("a wooden chair missing one or more legs" from the picture alone), Hindi voice flow worked with a simulated transcript.

**What was never tested (be honest about these):** a real person speaking into a real microphone (the cloud sandbox has no audio device or speech service); `run.bat` on Windows 11; Hindi wording reviewed by a Hindi speaker; OpenRouter with a real key (no key given); real users' photos beyond a synthetic test image; behaviour on an i3/8 GB machine (only measured in a cloud Chromium).

---

## 14. Deployment and running

**Local (the intended way, with AI):** install Python 3 (tick "Add python.exe to PATH"); copy `.env.example` to `.env` and put ONE key; double-click `run.bat` (creates `.env` from the example if missing, picks `py -3` or `python`, prints a friendly message if Python is missing, runs `server.py --open`). The chip in the header must say "AI ready . <Provider> . <model>". Results should say "Written by AI".

**GitHub Pages (static demo, no AI):** Settings -> Pages -> Deploy from a branch -> branch + `/ (root)`. Currently set to the branch `claude/clever-clarke-62n6cp` (same content as `main` after the merge); switch it to `main`. Pages gzips `cities.json` (about 4.5 MB on the wire).

**Public hosting with AI (NOT done):** would need a host that can run `server.py` with the key as a secret (Render, Railway...), `HOST` changed from `127.0.0.1`, and rate limiting so strangers cannot burn the free quota. Offered to the owner, never requested.

---

## 15. Secrets, accounts and infrastructure state

- **Keys:** two Gemini keys were pasted in chat in plain text (the first invalid, the second valid). Neither is in git history (checked). The valid one sits in `.env` inside the old cloud container only. **Advise rotating both** at https://aistudio.google.com/apikey and never pasting keys in chat (the cloud tool `request_credential` is the safe way; the owner declined it for OpenRouter).
- **Repo:** https://github.com/romeolanepat/hunarsetu (public). Default branch `main` (contains all work since the PR #2 merge). The cloud sessions were told to develop and push only on `claude/clever-clarke-62n6cp`; a new session may be given a different branch name. Commit messages end with `Co-Authored-By: Claude ...` and a `Claude-Session:` line.
- **Claude cloud environment** used by the session: a personal environment named `hunarsetu` (id `env_01H3aB6ECT6pEK3dWEm1rtg8`) with limited network. Allowed hosts were added one by one, each approved by the owner: `romeolanepat.github.io` (check the live site), `generativelanguage.googleapis.com` (Gemini), `openrouter.ai`, `download.geonames.org`. A new chat may run in a different environment and must request hosts again (`update_environment`). The GitHub tool in that sandbox is REST-only via `gh api` (no GraphQL, no `gh pr`); PRs were created/edited with `gh api -X POST/PATCH repos/romeolanepat/hunarsetu/pulls...`. The Pages settings API is blocked from there (the owner enabled Pages in the web UI).
- The sandbox network proxy blocks unknown hosts with HTTP 403 (`[agent-proxy]` lines).

---

## 16. Lessons learned / traps already hit

- **CSS class collisions:** a header class `.bar` collided with the chart bar class (header collapsed to 20 px) and `.top` collided with the "best match" card (white text). Use specific names (`cbar`, `site`).
- **`replaceChildren(null)` prints the text "null".** Always spread arrays: `replaceChildren(...(x ? [node] : []))`. The audit now fails on stray `null/undefined/NaN/[object ...]`.
- **Nested arrays in DOM children** print `[object HTMLHeadingElement]`; `stepContent()` results are flattened.
- **CSP blocks `blob:` images**; read photos with `FileReader` (data URLs).
- **Stale timers:** the city dropdown's blur-close timer could hide fresh results; it now only closes if the input is no longer focused.
- **Playwright treats `aria-disabled="true"` as disabled**: tests click Continue with `{force:true}` where the app deliberately keeps it clickable to show the validation message.
- **Chromium defines its own `SpeechRecognition`**: mocks must replace both `window.SpeechRecognition` and `window.webkitSpeechRecognition`.
- **GeoNames `name` has diacritics** ("Bhagalpur" stored as a native spelling): display uses the ASCII name when present. `cities1000` also contains tiny admin-seat villages (population under 1,000).
- **Gemini 3.8 flash overload (503)** is frequent: the fallback model chain, retries and cooldown exist for this. A 400 "API key not valid" means a bad key, not a bad model name.
- **Tooling quirks in the cloud assistant:** the Write tool refuses to overwrite a file not Read in the same session; `pkill -f server.py` also kills your own test servers; long `sleep`s are blocked (use a polling loop or Monitor); Python heredoc patching with exact-match `replace` + `assert count == 1` was the safest edit method.
- **`run.bat` must be CRLF.** It was stored with Unix LF endings, which cmd.exe can mis-parse; `.gitattributes` (`run.bat text eol=crlf`) and a test now pin it. Open item 3 (never run on Windows) is why this hid for so long.
- **`run.bat` is parsed as whole blocks by cmd.exe.** An unescaped `)` inside an `if ... (` block -- even in the middle of an echo message, e.g. `echo ... (or GEMINI_API_KEY= for Gemini).` -- closes the block early and the file dies with `. was unexpected at this time.` before a single line runs. This was shipped once and broke the owner's run. There is no cmd.exe in the sandbox, so the `RunBat` test class checks the file statically instead; keep parentheses out of echo lines.
- **The NLP box's old heading read as a verdict on the whole app.** "Language and keyword check (runs on this computer, no AI)" sat directly under an AI-written analysis, and the owner read it as the app having no AI at all, while the badge above said "Written by AI . OpenRouter". The heading is now plain and a sub-line says the parenthetical applies to that box only. Label a component's scope, not just its nature.
- **`shortModel` showed `openrouter/free` as `free`.** It takes the part after the last slash, which for that model id is a word that reads like a label rather than a model name. It now keeps the whole id in that case.
- **Never trust a model's Hindi without a human check**; Hindi UI strings were written by the assistant and have not been reviewed.

---

## 17. Open items and ideas (backlog)

Must-do for the owner / next chat:
1. **Switch GitHub Pages to `main`** (Settings -> Pages -> Source: branch `main`, folder `/ (root)`), then delete `claude/clever-clarke-62n6cp`. Not urgent: both branches currently point at the same commit, so the live site is correct. It matters because every future merge to `main` otherwise needs a second push to the Pages branch to go live.
2. **The shared link has no AI, by design.** https://romeolanepat.github.io/hunarsetu/ is the static demo: Pages serves files only, so there is no server and no key, and every answer is keyword rules labelled "not AI". Anyone the owner shares it with sees the full flow -- onboarding, city search, matching, safety blocks, professionals, skill-gap page, Hindi -- but not the AI. The AI runs only locally via `run.bat` with a key, or on a host that can keep a key secret (section 14, never done).
3. **Real microphone check on a PC** (Chrome, allow mic): say "my kitchen tap is dripping" and "मेरी साइकिल का टायर पंक्चर हो गया है" at "Tell us what is wrong"; the words must appear in the box.
4. **Run `run.bat` on the owner's Windows PC** with a real key; confirm "AI ready" chip and "Written by AI".
5. ~~OpenRouter real test~~ **DONE 2026-12-11.** The owner ran it on their PC with a real key: the badge read "Written by AI . OpenRouter . free", a photo of a cracked phone screen was described correctly ("a smartphone with a heavily cracked screen ... on a rough ground surface"), the skill was Phone basics and the NLP agreed. Note which model answered: `openrouter/free`, **not** `nvidia/nemotron-3.5-lightning:free` -- the request carried a photo, so the text-only primary was skipped as designed. The text-only path has still not been seen answering a real request.
6. **Hindi review** by a Hindi speaker (all `hi` strings in `T`, `HI_PLACE`, template plans in `rules.json`).
7. **Fill `COLLABORATION_STATEMENT.md`** truthfully (placeholders), as the original brief requires.
8. **Rotate the leaked Gemini keys.**

Done since this file was first written:
- **Skill gap moved to its own page** (`#skills`, header link, Back button, hash routing) and taken off the home/onboarding and results views -- section 11a. Verified: 109 unit tests, plus `audit_onboarding.js` green on `static desk`, `server desk`, `static mob` **and `live`** (the real GitHub Pages site). Merged to `main` and deployed on 2026-12-10; the live home page now shows no chart at all, and https://romeolanepat.github.io/hunarsetu/#skills opens the page directly.

Ideas, if the owner wants more:
- Public hosting with AI + rate limiting; GitHub Actions workflow that runs `python test_app.py` on every push (none exists yet).
- Persist joined helpers (currently in memory; resets on restart by design for the demo).
- Contact/booking for professionals (deliberately absent: no personal data).
- Hindi/other-language names for more states and countries; cities500 (adds villages, 14 MB+) only if the owner insists; "use my location" button.
- Moderation of photos (faces/documents); EXIF stripping is already implicit (canvas re-encode).
- Real analytics of impact (README says expected impact is unmeasured).
- Browser-only version could use a small on-device model for the photo; not attempted.

---

## 18. About the owner and how to work with them

- Communicates in short, informal English; sometimes Hindi. Gives long goal-style instructions and says "make no mistakes", "don't ask me input" when asleep, "use every token". Expects autonomous work, but also expects **honest** reporting (they have a `/goal` Stop hook that rejects "done" claims lacking evidence; it kept flagging three things only a human can verify, so say clearly when something needs their PC or a Hindi reader, and suggest `/goal clear` if blocked).
- Prefers things to **just work in Chrome on Windows**, minimal steps, step-by-step guides when they ask (a Windows run guide was written in chat).
- Presents this to a **teacher**: demo inputs that always find 3 helpers: `My bag zip is stuck`, `My cycle tyre has a puncture`, `The kitchen tap keeps dripping`, `My plant leaves are turning yellow`, `Phone screen is very slow`, `meri kursi ka pair dheela ho gaya hai`, `मेरे बैग की ज़िप अटक गई है`. Blocked demos: `my fans are not working`, `gas smell from cylinder`, `phone battery is swollen`. City to use: **Patna, Bihar, India** (the owner's address hint; Patna has helpers for every skill and a professional for every trade).
- Wanted: red only for safety, dark green header, marigold accent, warm off-white background; everything switches fully between Hindi and English.
- Does not want: "demo mode" as the main experience; a long form instead of the onboarding cards; invented numbers.

---

## 19. Git history (newest first, branch `claude/clever-clarke-62n6cp`)

```
1a5e019 Helpers skip the work question (asked optionally after joining); places not in the list can be typed; fix stray 'null' text; tests and audits
201c40c City list: every GeoNames city/town of 1,000+ (161,900) with alternate spellings; final card shows photo or words; real mic timeout and messages; tests
38c48f1 Show plain-letter city names; Hindi names for states and countries; README for onboarding flow
b361124 Onboarding-card redesign: role, offers, name, free time, world city search, photo (CV), voice/text (NLP), review; city-based matching; helper join + people who need you
4aef428 Support OpenRouter free models as the AI provider (Gemini stays as backup); tests, docs
4be1444 Blocked items now list matching qualified professionals (36 demo listings); tests, README
af639e6 run.bat: pick Python explicitly, friendly message if missing
63ee609 Server tries the next free port if 8000 is busy
b4996d3 Reject AI text with stray foreign-script letters and retry once; tests
4443b9c Skip a busy Gemini model for a minute so requests stay fast; test
d3010cf Reuse earlier validated AI answers when Gemini is down; demo script; tests
6222f8d Status messages re-translate; README for photo, NLP, fallback chain
5ae490a Redesign UI; add photo input, local NLP, model fallback chain, 50 more demo profiles, more tests
9aeaf70 Retry Gemini calls on temporary 429/5xx errors
2f7d170 Add static demo mode for GitHub Pages; share rules via data/rules.json
ac9387e Merge remote-tracking branch 'origin/main' into claude/clever-clarke-62n6cp
64e86bc Rebuild HunarSetu from scratch (#1)        <- main
b28f8ff Rebuild HunarSetu from scratch: safety rules, matching, plan, Hindi/English UI
8fe04c6 Initial commit
```

(A later commit adds this file and `tools/e2e`, `tools/demo_data`.)

---

## 20. Quick commands

```bash
python test_app.py                                   # 109 tests, no key needed
PORT=8123 python server.py                           # run the real server (reads .env)
python -m http.server 8124                           # static (Pages-like) mode at http://127.0.0.1:8124/
python tools/e2e/fuzz_api.py 8123                    # API abuse checks (server must be running)
cd tools/e2e && node audit_onboarding.js static desk # full browser audit (needs Node + Playwright)
cd tools/e2e && node audit_onboarding.js server mob  # same against the real server on a phone-size screen
python tools/build_cities.py <geonames folder>       # rebuild data/cities.json
```
