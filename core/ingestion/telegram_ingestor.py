import os
import time
import requests
from typing import List, Dict, Any, Set

# =========================
# CONFIG
# =========================

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_API_URL = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}"

# store processed message IDs to avoid duplicates
_seen_updates: Set[int] = set()


# =========================
# CORE FETCH FUNCTION
# =========================

def fetch_telegram(offset: int = None, timeout: int = 10) -> List[Dict[str, Any]]:
    """
    Fetch latest Telegram updates via Bot API.

    Returns:
        List of normalized messages:
        [
            {
                "id": update_id,
                "chat_id": ...,
                "text": ...,
                "user": ...,
                "timestamp": ...
            }
        ]
    """

    if not TELEGRAM_BOT_TOKEN:
        print("[Telegram] Missing TELEGRAM_BOT_TOKEN")
        return []

    try:
        params = {
            "timeout": timeout,
            "offset": offset
        }

        response = requests.get(
            f"{TELEGRAM_API_URL}/getUpdates",
            params=params,
            timeout=timeout + 5
        )

        data = response.json()

        if not data.get("ok"):
            print("[Telegram] API error:", data)
            return []

        results = []

        for update in data.get("result", []):
            update_id = update.get("update_id")

            # skip duplicates
            if update_id in _seen_updates:
                continue

            _seen_updates.add(update_id)

            message = update.get("message", {})
            chat = message.get("chat", {})
            user = message.get("from", {})

            text = message.get("text", "")

            results.append({
                "id": update_id,
                "chat_id": chat.get("id"),
                "text": text,
                "user": {
                    "id": user.get("id"),
                    "name": user.get("first_name"),
                    "username": user.get("username")
                },
                "timestamp": message.get("date")
            })

        return results

    except Exception as e:
        print("[Telegram] fetch error:", str(e))
        return []


# =========================
# CONTINUOUS LOOP (OPTIONAL)
# =========================

def telegram_loop(poll_interval: int = 5):
    """
    Continuous polling loop (blocking).
    Use only if running standalone worker.
    """

    print("[Telegram] loop started...")

    offset = None

    while True:
        messages = fetch_telegram(offset=offset)

        if messages:
            # update offset to last message + 1
            offset = messages[-1]["id"] + 1

            for msg in messages:
                handle_message(msg)

        time.sleep(poll_interval)


# =========================
# MESSAGE HANDLER
# =========================

def handle_message(msg: Dict[str, Any]):
    """
    Hook into your intelligence pipeline here.
    """

    text = msg.get("text", "")

    print(f"[Telegram] {msg['user'].get('name')}: {text}")

    # 👉 CONNECT TO YOUR SYSTEM HERE
    # Example:
    # from core.intelligence.pipeline import process_signal
    # process_signal({
    #     "source": "telegram",
    #     "content": text,
    #     "meta": msg
    # })
