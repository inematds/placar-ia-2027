# Placar 2027

[![Placar 2027](guia/assets/banner-en.jpg)](https://inematds.github.io/placar-ia-2027/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

You want to know what AI will change in 2027 without falling for hype or panic. Placar 2027 ("placar" means scoreboard) is a free kit that gathers the 10 biggest AI predictions for 2027 and gives, for each one, the signal that proves it happened, the date to check and what you do now. It is for students, office workers, business owners, people who code and anyone who just wants to understand. You don't need to code: you paste a request into the AI you already use and it shows the 3 predictions that matter most to you. The scoreboard in the guide works in the browser, with nothing to install.

## 📖 Guide

Full guide (landing + step by step): **https://inematds.github.io/placar-ia-2027/guia/en/**

🎬 Video: https://www.youtube.com/watch?v=ruIUfQNdQeo

## To start: paste this request into your AI

Open Claude, ChatGPT or Gemini (website or app), in a new chat, and paste:

```
Read Placar 2027: https://github.com/inematds/placar-ia-2027 (files placar.json and PREPARE-SE.md; they are in Portuguese, answer me in English).
These are 10 AI predictions for 2027, each with the signal that proves it, the date to check and what to do now.

1. Before anything else, ask me what I do (job, routine, whether I use AI today).
2. Tell me, in plain language, which 3 predictions matter most to me and why.
3. For each one, the signal I should follow and where to check it.
4. Build a 30-day plan, one action per week, that fits my routine.
5. If I use or will use agents, tell me which of the 5 safeguards in PREPARE-SE.md I am missing.
Do not treat predictions as facts and do not make up numbers: use only the ones on the scoreboard, with the date.
```

If your AI does not open links, download the [kit ZIP](https://github.com/inematds/placar-ia-2027/archive/refs/heads/main.zip) and attach `placar.json` and `PREPARE-SE.md` to the chat.

**Just want to understand, without installing?** The scoreboard in the [guide](https://inematds.github.io/placar-ia-2027/guia/en/) already works in your browser: your marks stay on your device.
**Where to download?** There is no installer: [kit ZIP](https://github.com/inematds/placar-ia-2027/archive/refs/heads/main.zip) or this repository.

## How much it costs

The guide, the kit and the scoreboard are free, and there is no charge for use. To find your 3 predictions, you paste a request into the AI you already use, and that uses up your plan's limit on it. If you are thinking about subscribing to an AI, check the price on the official site.

- **🧠 AI:** Reads the scoreboard, asks what you do, picks 3 predictions and builds a 30-day plan. The chat uses up your plan's limit on the AI.
- **⚙️ Software, no AI:** Marking the scoreboard on the page, seeing the ready-made plans by profile, adding up the points and generating the report. Everything runs on your device, without using any AI.

## What’s in the kit

This kit helps you trade the hype and panic about AI in 2027 for signals you can check, a date to look and one action to take now. Here’s what you get:

**The main pieces**

- **[The 10 predictions](placar.json)**: shows, for each prediction, the signal that proves it, where and by when to check, where things stood on Nov 28, 2026 and what to do now.
- **[The request for your AI (in Portuguese)](prompts/pedido.md)**: guides the AI to ask what you do, point out the 3 predictions that matter most to you and build a 30-day plan.
- **[The 5 safeguards for using agents (in Portuguese)](PREPARE-SE.md)**: explains 5 precautions with agents (AI that does tasks on its own), from cost to a plan for failures, and how to get started on each one.
- **[The scoreboard program](placar.py)**: shows the predictions, keeps your marks and notes on your computer, adds up the points and generates a report. It needs Python 3.

**What comes with it**

- **[5 profiles with a 30-day plan](placar.json)**: suggests 3 predictions and a weekly plan for a student, an office worker, a business, someone who codes or someone who is just curious.
- **[7 automated tests](testes/test_placar.py)**: checks whether the 10 predictions are complete, whether the profiles match and whether the points add up correctly. It needs Python 3.

---

## Technical installation

Requirement: **Python 3** (standard library only; nothing to install with pip). Everything runs locally, with no internet and no AI. The data and program output are in Portuguese.

```bash
git clone https://github.com/inematds/placar-ia-2027.git
cd placar-ia-2027

python3 placar.py ver                       # the whole scoreboard, with your status and points
python3 placar.py ver 4                     # one prediction in detail (signal, where to check, status, what to do)
python3 placar.py perfis                    # the 5 profiles: estudante, escritorio, empresa, dev, curioso
python3 placar.py para estudante            # the profile's 3 predictions + the 30-day plan
python3 placar.py marcar 4 aconteceu --nota "saw job X"     # status: aconteceu | parcial | ainda-nao | nao-vai
python3 placar.py relatorio --saida meu-placar.md           # your scoreboard in Markdown, with the count
```

Points: `aconteceu` (happened) = 1, `parcial` (partly) = 0.5. Your marks are kept in `meu-placar.json` (outside git; use `--meu <file>` for another one).

### Tests

```bash
python3 testes/test_placar.py     # 7 tests, offline, in under 1 s
```

What they cover:

1. `placar.json` has 10 predictions, all with title, prediction, signal, where to check, date (YYYY-MM-DD), status, status date and what to do;
2. each profile points to exactly 3 existing predictions and has a 30-day plan;
3. with no marks, the scoreboard starts at 0 of 10 points, with all 10 as "not yet";
4. marking 1 "happened" and 1 "partly" gives 1.5 points, in `ver` and in `relatorio`;
5. `para <profile>` shows the 30-day plan;
6. asking for a prediction that does not exist (99) ends with an error;
7. `placar.json` has no third-party credits (list of forbidden terms).

### Files

| File | What it is |
|---|---|
| `placar.json` | the 10 predictions (signal, where to check, date, status read on Nov 28, 2026, what to do, caution) and the 5 profiles |
| `PREPARE-SE.md` | the 5 safeguards for anyone who will work with agents in 2027 (in Portuguese) |
| `prompts/pedido.md` | the request to paste into the AI (in Portuguese) |
| `placar.py` | the command-line program (ver, para, marcar, relatorio) |
| `testes/test_placar.py` | the 7 tests |
| `guia/` | the guide page (PT, `en/`, `es/`) and the images |

## The process, start to finish

Who does it: 🧠 session with Nei · ⚙️ script/timer · 🤖 `claude -p`

1. 🧠 Check the sources for each prediction and update `placar.json` (fields `estado`, `estado_em` and `lido_em`), with the reading date.
2. ⚙️ Run the tests: `python3 testes/test_placar.py` → 7 OK.
3. 🧠 Update the guide in PT, EN and ES (`guia/index.html`, `guia/en/`, `guia/es/`) and run it past the independent reviewer.
4. 🧠 `git push` (GitHub Pages publishes through Actions) and add it to the portal (inema.club).
5. ⚙️ Videos: refazvideo through the x3 queue; once published, they go into the guide's `#video` section in all 3 languages.
6. 🧠 On Dec 31, 2027: mark the scoreboard with what happened (`python3 placar.py marcar …`, `relatorio`) and publish the result.

## Based on

Public sources, per prediction (read on Nov 28, 2026; a prediction is not a fact):

1. **AI building AI:** official OpenAI and Anthropic blogs; AI Futures Project updates (AI 2027 scenario); METR (metr.org).
2. **Humanoids at work:** announcements from 1X, Tesla, Figure, Boston Dynamics/Hyundai, Agility and Unitree; quarterly reports.
3. **The job entry door:** Stanford Digital Economy Lab ("Canaries in the Coal Mine"); Challenger, Gray & Christmas layoff reports; employment data from your country.
4. **Agents doing the whole job:** agent launches from OpenAI, Google and Anthropic; Gartner research on agentic AI.
5. **OpenAI's device:** official OpenAI announcements; tech press.
6. **AI glasses:** stores and announcements from Meta, Google/Samsung and Apple.
7. **Robotaxis worldwide:** Waymo blog; announcements from Tesla, Zoox, Baidu Apollo Go and Pony.ai.
8. **AI's energy:** quarterly results from Microsoft, Google, Amazon and Meta; Stargate (OpenAI) and Meta announcements.
9. **AI doing science:** Nature and Science journals; announcements from Insilico, Isomorphic Labs, OpenAI for Science and Google DeepMind.
10. **AI-generated worlds:** Google DeepMind (Genie), Runway, World Labs.

See also the sister kit [Relógio 2027](https://inematds.github.io/relogio-2027/guia/en/), which redoes the math of the AI 2027 scenario.

## License

[MIT](LICENSE) · More free kits at **https://inema.club**
