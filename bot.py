import os
import json
import requests
from datetime import datetime, timezone

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_IDS = json.loads(os.environ["CHAT_IDS"])


def get_word_of_the_day():
    from words import WORDS
    epoch = datetime(2026, 1, 1, tzinfo=timezone.utc)
    today = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)
    day_number = (today - epoch).days
    return WORDS[day_number % len(WORDS)]


def format_message(w):
    return (
        f"📚 <b>Слово дня</b>\n\n"
        f"🇺🇸 <b>{w['word']}</b>  <i>{w['part_of_speech']}</i>\n"
        f"🇷🇺 <b>{w['translation']}</b>\n\n"
        f"📖 <b>Когда использовать:</b>\n"
        f"{w['context']}\n\n"
        f"💬 <b>Пример:</b>\n"
        f"<i>{w['example']}</i>\n\n"
        f"✍️ <b>Переведи на английский:</b>\n"
        f"<i>{w['task']}</i>"
    )


def send_message(chat_id, text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    resp = requests.post(url, json={
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
    })
    if resp.ok:
        print(f"✅ Отправлено в {chat_id}")
    else:
        print(f"❌ Ошибка для {chat_id}: {resp.text}")


def main():
    word = get_word_of_the_day()
    print(f"Слово дня: {word['word']}")
    message = format_message(word)
    for chat_id in CHAT_IDS:
        send_message(chat_id, message)


if __name__ == "__main__":
    main()
