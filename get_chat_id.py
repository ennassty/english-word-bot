"""
Запусти этот скрипт один раз чтобы узнать ID твоих групп.
Шаги:
  1. python get_chat_id.py
  2. Добавь бота в группу
  3. Напиши что-нибудь в группе (например /start)
  4. Скрипт напечатает ID группы
  5. Нажми Ctrl+C когда соберёшь все ID
"""

import requests

token = input("Вставь токен бота: ").strip()
print("\nДобавь бота в группы и напиши там что-нибудь (например /start).")
print("Нажми Ctrl+C чтобы закончить.\n")

offset = 0
seen = set()

while True:
    try:
        url = f"https://api.telegram.org/bot{token}/getUpdates?offset={offset}&timeout=30"
        data = requests.get(url, timeout=35).json()
    except KeyboardInterrupt:
        break

    for update in data.get("result", []):
        offset = update["update_id"] + 1
        chat = update.get("message", {}).get("chat", {})
        chat_id = chat.get("id")
        title = chat.get("title") or chat.get("username") or "личный чат"
        if chat_id and chat_id not in seen:
            seen.add(chat_id)
            print(f"  Группа: {title}")
            print(f"  Chat ID: {chat_id}\n")

if seen:
    ids_json = str(list(seen)).replace("'", '"')
    print(f"\nЗначение для GitHub Secret CHAT_IDS:\n{ids_json}")
