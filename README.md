# 🏏 Captain Cool — Multi-Agent IPL Match Strategist

> *Think like Dhoni. Debate like a dugout. Decide like a champion.*

Captain Cool is a multi-agent AI system that acts as a virtual IPL captain — analyzing live match state, debating internally, and delivering tactical decisions the way real captains do. Built entirely on **Google Gemini**.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Gemini](https://img.shields.io/badge/Google-Gemini_2.5-orange?style=flat-square&logo=google)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
![Status](https://img.shields.io/badge/Status-Working-brightgreen?style=flat-square)

---

## 🎬 What It Does

You give it a match state — score, overs, pitch, bowlers, batters, dew factor — and it gives you back:

1. **The Decision** — who bowls next, batting order change, when to use Impact Player
2. **The Reasoning** — in real cricket language, not ML jargon
3. **The Internal Debate** — what the dissenting agent said before the final call

---

## 🏗️ Architecture

```
User Input (match state)
        ↓
  [Orchestrator]
        ↓
┌─────────────────────────────────────┐
│  Agent 1: Stats Analyst             │  ← Tool calls, win probability
│  Agent 2: Strategist                │  ← Proposes the captain's decision
│  Agent 3: Devil's Advocate          │  ← Challenges the decision
│  Agent 4: Match Commentator         │  ← Harsha Bhogle-style final output
└─────────────────────────────────────┘
        ↓
  Final Decision + Full Debate
```

### The Multi-Turn Debate Loop
```
Strategist proposes → Devil's Advocate challenges → Strategist defends/revises → Commentator presents
```

This is what makes it genuinely agentic — **the captain can actually change their mind.**

---

## 📁 Project Structure

```
captain-cool/
├── main.py                  ← Entry point, define your match state here
├── orchestrator.py          ← Wires all 4 agents together
├── agents/
│   ├── stats_analyst.py     ← Data analysis + tool calls
│   ├── strategist.py        ← Tactical decision making
│   ├── devil_advocate.py    ← Challenges the strategy
│   └── commentator.py       ← Cricket-language final output
├── tools/
│   └── cricket_api.py       ← Win probability + match context tools
├── .env.example             ← Environment variable template
├── requirements.txt
└── README.md
```

---

## ⚡ Quick Start

### 1. Clone the repo
```bash
git clone https://github.com/piyushlabde/captain-cool.git
cd captain-cool
```

### 2. Install dependencies
```bash
pip install google-genai python-dotenv requests
```

### 3. Set up your API key
Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com)

```bash
# Create .env file
echo GEMINI_API_KEY=your_key_here > .env
```

### 4. Define your match state in main.py
```python
match_state = {
    "innings": 2,
    "over": 15,
    "ball": 2,
    "batting_team": "Mumbai Indians",
    "bowling_team": "Chennai Super Kings",
    "score": "142/4",
    "target": 185,
    "runs_needed": 43,
    "balls_remaining": 29,
    "wickets_remaining": 6,
    "striker": "Hardik Pandya",
    "non_striker": "Tim David",
    "pitch": "flat with dew setting in",
    "venue": "Wankhede Stadium",
    "impact_player_available": True,
    "strategic_timeout_used": False,
    "bowlers": {
        "Deepak Chahar": {"overs_used": 3},
        "Pathirana": {"overs_used": 3},
        "Jadeja": {"overs_used": 3},
        "Theekshana": {"overs_used": 2},
        "Simarjeet": {"overs_used": 2}
    }
}
```

### 5. Run
```bash
py main.py
```

---

## 🎙️ Sample Output

**Match:** MI vs CSK | Over 15.2 | MI need 43 off 29 | Hardik + Tim David at crease

```
🔍 Stats Analyst working...
🧠 Strategist proposing decision...
😈 Devil's Advocate challenging...
🔄 Strategist defending / revising...
🎙️ Commentator presenting...
```

**Stats Analyst →** Win Probability 55% (Gettable). RRR 8.9. Dew hurts spinners. CSK death economy 10.1.

**Strategist →** Bowl Simarjeet Singh. Pacers less affected by dew. Hold Chahar for later.

**Devil's Advocate →** *"Simarjeet is predictable fodder for Hardik and Tim David on a flat Wankhede track. Bowl Chahar NOW before the game slips."*

**Strategist (revised) →** You're right. Too conservative. **Final call: Deepak Chahar bowls now.**

**Commentator →**
> *"Ladies and gentlemen, what a moment this is here at the Wankhede! The captain listened to his coaching staff and revised his call in real time. It will be DEEPAK CHAHAR to bowl the next over — this is captaincy in the heat of battle, this is why we love this game!"*

---

## 🤖 The Four Agents

| Agent | Model | Role |
|---|---|---|
| Stats Analyst | gemini-2.5-flash | Crunches numbers, calls tools, win probability |
| Strategist | gemini-2.5-flash | Makes the tactical call, thinks like Dhoni |
| Devil's Advocate | gemini-2.5-flash | Finds the flaw, suggests the alternative |
| Commentator | gemini-2.5-pro | Translates everything into cricket drama |

---

## 🛠️ Tools Used

| Tool | Purpose |
|---|---|
| `calculate_win_probability()` | Real-time win % based on runs, balls, wickets |
| `get_live_match_context()` | Venue avg score, dew factor, H2H stats, death economy |

---

## 📦 Requirements

```
google-genai
python-dotenv
requests
```

```bash
pip install -r requirements.txt
```

---

## 🔮 Roadmap

- [ ] Live Cricbuzz URL scraping — paste match URL, system reads state itself
- [ ] Simple web UI for non-technical cricket fans
- [ ] Voice output using Web Speech API
- [ ] Confidence score + counterfactual (*"if you'd bowled X instead, win prob drops 8%"*)
- [ ] Memory across overs using Gemini context caching

---

## 🧠 Key Design Decisions

**Why 4 separate agents instead of one big prompt?**
Each agent has a focused role and system prompt. A Stats Analyst that only outputs numbers stays honest. A Devil's Advocate that only challenges stays sharp. Mixing roles produces mediocre output across all of them.

**Why does the Strategist get to revise?**
Because real captains don't make decisions in isolation. The multi-turn loop where the Strategist genuinely changes its call based on the challenge — that's what makes this feel like a real dugout and not a chatbot.

**Why Gemini 2.5 Pro only for the Commentator?**
The Commentator needs the highest creative quality output. Flash handles analysis and reasoning efficiently. Pro handles the final drama. Right model for the right job.

---

## 👤 Author

**Piyush Labde**
- GitHub: [@piyushlabde](https://github.com/piyushlabde)

Built as a personal learning project — exploring multi-agent AI systems, Google Gemini, and agentic design patterns.

---

## 📄 License

MIT License — use it, learn from it, build on it.

---

*Cricket is a captain's game. Built on Gemini. 🏆*
