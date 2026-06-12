# Lead / Contact Form Alert — Telegram Bot

Get an instant Telegram message the moment someone submits your website's contact form. Respond to leads while they're still hot — never miss a customer again.

## Features

- 🔔 Instant Telegram alert on every form submission
- 👤 Captures name, email, phone, and message
- 🌐 Works with any website contact form
- ⚡ Lightweight — runs on any server
- ⚙️ Simple setup, no database needed

## How It Works

The bot runs a small web server that listens for your contact form submissions. When someone fills out the form, you get an immediate Telegram message with their details — so you can follow up fast.

## Setup

1. **Create a Telegram bot:** Message [@BotFather](https://t.me/BotFather), send `/newbot`, copy the token.
2. **Get your chat ID:** Message [@userinfobot](https://t.me/userinfobot).
3. **Configure:** Open `lead_alert.py` and set your token and chat ID.
4. **Run:**

5. **Connect your form:** Point your website's contact form to POST to `http://YOUR_SERVER:8080/submit`

## Test It
## License

MIT — free to use and modify.

---

*Built by a freelance automation developer. Need a custom bot for your business? Get in touch.*
