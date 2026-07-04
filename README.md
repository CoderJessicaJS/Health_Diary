# 🩹 Digital Health Diary

Track your daily health with mood, sleep, water intake, and notes.

## Features

- 😊 Mood tracking with emojis
- 😴 Sleep hours logging
- 💧 Water intake tracking
- 📝 Personal notes
- 📖 Diary history view
- 🗑️ Delete entries

## Mood Options

| Emoji | Mood |
|-------|------|
| 😄 | Great |
| 🙂 | Good |
| 😐 | Okay |
| 😔 | Bad |
| 😭 | Terrible |

## Tech Stack

- **Backend:** Flask (Python)
- **Database:** SQLite
- **Frontend:** HTML, Tailwind CSS

## Quick Start

```bash
cd digital-health-diary
pip install -r requirements.txt
python app.py
```

Open [http://localhost:5004](http://localhost:5004)

## Project Structure

```
digital-health-diary/
├── app.py           # Flask routes
├── database.py      # DB functions
├── templates/
│   └── index.html
├── requirements.txt
└── instance/
    └── diary.db     # Auto-created
```

## What to Log

1. **How do you feel?** - Select a mood emoji
2. **Sleep hours** - How many hours did you sleep?
3. **Water (glasses)** - How many glasses did you drink?
4. **Notes** - Any additional thoughts?

## Design

- Diary-style cards
- Pastel purple/pink theme
- Mood emojis prominently displayed
- Clean, friendly interface