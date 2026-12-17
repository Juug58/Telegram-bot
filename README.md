[README_tgbot_en.md](https://github.com/user-attachments/files/36505644/README_tgbot_en.md)
# 🧠 BrainBox Quiz Bot

> A Telegram quiz game with a big built-in question base: literature, anime, space, geography, history, and everyday knowledge, all in one chat.

---

## 📖 About

**BrainBox Quiz Bot** is a Telegram bot that turns your chat into a quiz game. The bot asks questions on different topics, you pick an answer, and it tells you right away whether you got it right. All questions are stored directly in the code, so the bot works out of the box with no external database.

## ✨ Features

- ❓ **Large question base**: hundreds of questions built into the code
- 📚 **Many topics**: from classic literature to anime and space
- 🎯 **Quick answers**: pick an option and get instant feedback
- 🏆 **Score tracking**: see how many answers you got right
- 🧩 **Easy to extend**: add new questions and topics straight in the code
- 🚀 **No database required**: start the bot and play

## 🗂️ Topics

| Topic | Examples |
|---|---|
| 📖 Literature | Authors, books, characters |
| 🎌 Anime | Series, characters, studios |
| 🚀 Space | Planets, stars, space missions |
| 🌍 Geography | Countries, capitals, rivers, mountains |
| 🏛️ History | Events, dates, historical figures |
| 💡 Everyday knowledge | Simple questions like "How many days are in a week?" |

## 🕹️ How to Play

1. Open the bot in Telegram and press **Start**.
2. Choose a topic or play with random questions.
3. Read the question and tap the answer you think is right.
4. See instantly if you were correct.
5. Keep going and beat your best score!

## 🤖 Commands

| Command | Description |
|---|---|
| `/start` | Start the bot and open the main menu |
| `/quiz` | Start a new quiz |
| `/help` | Show help and the list of commands |

## 🛠️ Tech Stack

- **Language:** Python
- **Library:** `[python-telegram-bot / aiogram / pyTelegramBotAPI]`
- **Question storage:** built into the source code

## 🚀 Getting Started

### Requirements

- Python 3.9 or newer
- A Telegram account
- A bot token from [@BotFather](https://t.me/BotFather)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/Juug58/quiz-bot.git
cd quiz-bot

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set your bot token as an environment variable
export BOT_TOKEN="your-token-from-botfather"

# 4. Run the bot
python main.py
```

> 🔒 Never commit your bot token to GitHub. Keep it in an environment variable or in a `.env` file that is listed in `.gitignore`.

## ➕ Adding Your Own Questions

Questions live in the source code. To add a new one, append it to the list of its topic:

```python
{
    "question": "How many days are in a week?",
    "options": ["5", "6", "7", "8"],
    "answer": "7",
}
```

Adjust the format to match the structure used in your code.

## 📁 Project Structure

```
quiz-bot/
├── main.py            # Bot entry point and handlers
├── questions.py       # Question base by topic
├── requirements.txt   # Dependencies
└── README.md
```

## 🗺️ Roadmap

- [ ] More topics and questions
- [ ] Difficulty levels
- [ ] Global leaderboard
- [ ] Timer for each question
- [ ] Duels between players
- [ ] Hosting on a server for 24/7 work

## 🤝 Contributing

Found a bug or want to add questions? Open an [Issue](../../issues) or submit a Pull Request.

## 👤 Author

**Juug58** — [GitHub](https://github.com/Juug58)

---

⭐ If you like the project, give it a star!
