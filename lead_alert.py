#!/usr/bin/env python3
"""
Lead / Contact Form Alert - Telegram Bot
Instantly sends a Telegram message when someone submits a contact form on a website.
Great for: capturing leads the moment they arrive, so the business can respond fast.

Setup:
  1. Set your bot token and chat id below
  2. Run: python3 lead_alert.py
  3. Point your website's contact form to POST to http://YOUR_SERVER:8080/submit

Test it with:
  curl -X POST http://localhost:8080/submit -d "name=Ahmad&email=test@test.com&message=Hello"
"""

import os
import json
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
import requests

# CONFIG
BOT_TOKEN = os.environ.get("LEAD_BOT_TOKEN", "PUT_YOUR_BOT_TOKEN_HERE")
CHAT_ID = os.environ.get("LEAD_CHAT_ID", "PUT_YOUR_CHAT_ID_HERE")
PORT = 8080


def send_telegram(message):
    if "PUT_YOUR" in BOT_TOKEN or "PUT_YOUR" in CHAT_ID:
        print(f"[!] Set BOT_TOKEN and CHAT_ID first. Message:\n{message}")
        return
    try:
        requests.post(
            f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
            json={"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML"},
            timeout=10,
        )
    except Exception as e:
        print(f"[!] Telegram failed: {e}")


class FormHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/submit":
            self.send_response(404)
            self.end_headers()
            return

        length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(length).decode("utf-8", errors="ignore")
        fields = parse_qs(body)

        # Pull common form fields
        name = fields.get("name", ["(no name)"])[0]
        email = fields.get("email", ["(no email)"])[0]
        phone = fields.get("phone", ["(no phone)"])[0]
        message = fields.get("message", ["(no message)"])[0]
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        alert = (
            f"🔔 <b>NEW LEAD!</b>\n\n"
            f"👤 Name: {name}\n"
            f"📧 Email: {email}\n"
            f"📱 Phone: {phone}\n"
            f"💬 Message: {message}\n"
            f"⏰ {now}"
        )
        send_telegram(alert)
        print(f"[{now}] New lead from {name}")

        # Respond to the website
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(json.dumps({"status": "ok"}).encode())

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def log_message(self, *args):
        pass  # quiet default logging


def main():
    print("=== Lead Alert Bot Started ===")
    print(f"Listening on port {PORT} for form submissions at /submit\n")
    send_telegram("✅ <b>Lead Alert Bot Started</b>\nReady to capture new leads.")
    server = HTTPServer(("0.0.0.0", PORT), FormHandler)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
