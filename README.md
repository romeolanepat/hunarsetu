# HunarSetu (हुनरसेतु) — Level Pixel Edition

*"Before you throw it away, find the hands that can help you save it."*

An AI-powered community repair and skill-sharing web app (SDG 12 & SDG 17) redesigned with a retro pixel **Level** game-cartridge & quest-log interface, built specifically so a **70+ year old person** can use every step comfortably—in both **English** and **हिन्दी**.

## Quick Start (Windows 11)
1. Unzip **`HUNARSETU_FINAL.zip`** to any folder (e.g., `D:\HUNARSETU_FINAL`).
2. Double-click **`run.bat`** (Python 3 standard library only—nothing to `pip install`!).
3. Your browser opens **`http://127.0.0.1:8000/`** automatically with `.env` already configured.
4. Keep the black terminal window open while using the app.

## What's Inside
- **Retro Pixel "Level" UI + 70+ Elder-Friendly Design:**
  - Interactive side-scrolling pixel neighborhood hero (tap or press Space to jump for coins!).
  - Chunky game-cartridge flashcards—one clear question per card with **`🔊 Read aloud`** voice guide and **`A+ Big text`** toggle.
  - 1-tap popular cities + world city autocomplete, categorized 32-skill shop, and 1-tap example problems.
- **Server-Backed Live Neighborhood Chat & Contact System (`data/chats.json`):**
  - Tap **`💬 Live chat`** or **`📅 Contact & Meetup`** on any helper, professional, or needy neighbour.
  - Persistent chat threads saved on the server, 1-tap quick replies for seniors, safe public meetup scheduler, and **`💬 Inbox`** in the top bar.
  - Built-in safety guardrail inside chat (blocks dangerous DIY electricity/gas/battery instructions).
- **Interactive Joint Quest Plan:** Tick off each repair/learning step, print/save in large print, and celebrate repairs on the live **`🏆 Saved`** counter.
- **Walking Pixel Cat Easter Egg (`bilautaa` 🐾):** A pixel-art cat patrols the bottom of the screen, naps, blinks, purrs tips when clicked, and unlocks **Royal Bilautaa Mode** when clicked 5 times or when you type `bilautaa`! (Toggle ON/OFF in the footer.)
- **Dual-Endpoint Gemini Support:** Automatically supports `AQ.` keys on both Google AI Studio and Vertex AI Express, with automatic model fallback and honest `"Not AI"` keyword fallback when offline.
- **Tests:** Run `python test_app.py` (zero internet or key required).
