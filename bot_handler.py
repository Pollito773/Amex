import json
import requests
import telebot

from config import TOKEN, CHANNEL_NAME, BANNER_URL, OWNER_LINK, REFERENCIAS_LINK

bot = telebot.TeleBot(TOKEN)
API_BASE = "https://api.telegram.org/bot" + TOKEN


def build_keyboard_json():
    return {
        "inline_keyboard": [[
            {"text": "Owner", "url": OWNER_LINK, "style": "danger"},
            {"text": "Referencias", "url": REFERENCIAS_LINK, "style": "success"}
        ]]
    }


def send_message_fallback(message, keyboard):
    """Envía solo texto si la foto falla."""
    requests.post(
        API_BASE + "/sendMessage",
        json={
            "chat_id": CHANNEL_NAME,
            "text": message,
            "parse_mode": "HTML",
            "reply_markup": keyboard
        },
        timeout=15
    )


def send_to_channel(message, _keyboard=None):
    keyboard = build_keyboard_json()

    # Intentar descargar el banner
    img_content = None
    try:
        img = requests.get(BANNER_URL, timeout=10)
        if img.status_code == 200 and len(img.content) > 0:
            img_content = img.content
    except Exception:
        pass

    # Si tenemos imagen, intentar sendPhoto
    if img_content:
        try:
            resp = requests.post(
                API_BASE + "/sendPhoto",
                data={
                    "chat_id": CHANNEL_NAME,
                    "caption": message,
                    "parse_mode": "HTML",
                    "reply_markup": json.dumps(keyboard)
                },
                files={"photo": ("banner.jpg", img_content, "image/jpeg")},
                timeout=15
            )
            result = resp.json()
            # Si Telegram rechaza la foto, caemos al fallback
            if not result.get("ok"):
                send_message_fallback(message, keyboard)
        except Exception:
            send_message_fallback(message, keyboard)
    else:
        # Sin imagen directamente al fallback
        send_message_fallback(message, keyboard)


def create_keyboard():
    return None
