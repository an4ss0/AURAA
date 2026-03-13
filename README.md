# AURA — AI Chatbot Project 🤖

A multilingual AI chatbot supporting **English, Kurdish Sorani (کوردی سۆرانی), and Arabic**.
Built with Python (Flask) + HTML/CSS/JS, powered by Claude AI.

---

## Project Structure

```
aura-chatbot/
├── app.py               ← Flask backend (run this)
├── requirements.txt     ← Python dependencies
├── README.md            ← This file
└── templates/
    └── index.html       ← Chat UI
```

---

## Setup Instructions

### Step 1 — Get your API key
1. Go to https://console.anthropic.com
2. Sign up / log in → API Keys → Create new key → Copy it

### Step 2 — Set your API key

**Windows (Command Prompt):**
```
set ANTHROPIC_API_KEY=your_key_here
```
**Mac / Linux:**
```
export ANTHROPIC_API_KEY=your_key_here
```

### Step 3 — Install dependencies
```
pip install -r requirements.txt
```

### Step 4 — Move your HTML file
```
mkdir templates
move index.html templates\    (Windows)
mv index.html templates/      (Mac/Linux)
```

### Step 5 — Run the app
```
python app.py
```

### Step 6 — Open in browser
👉 http://localhost:5000

---

## Features

### 💬 Chat
- Full multi-turn conversation memory
- Copy, delete, regenerate any message
- Stop generation mid-response
- Typing indicator

### 🌍 Multilingual Support
| Language | Button | Notes |
|---|---|---|
| 🌐 Auto | Auto | Detects language automatically |
| 🟡 Kurdish Sorani | کوردی | Full RTL support, Sorani responses |
| 🟢 Arabic | عربی | Full RTL support |
| 🔵 English | EN | Default |

### 🎨 UI
- Dark / Light theme toggle
- Sidebar with chat history
- Quick suggestion buttons
- Toolbar shortcuts (Summarize, Translate, Code, Explain)
- Character counter + token estimator
- Export chat as .txt
- Toast notifications
- Mobile responsive

---

## How It Works

```
User types → HTML UI → Flask /chat → Claude AI API → Reply → UI
```

The language selected in the UI is sent to Flask, which builds
a matching system prompt in that language before calling Claude.

---

## Customizing the AI Personality

In `app.py`, find the `system_prompt` strings and edit them to change
how AURA behaves, its name, tone, or any restrictions.
