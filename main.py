
from telethon import TelegramClient, events
import time

# ==================================
# 1. Telegram API credentials
# ==================================

api_id = YOUR_API_ID
api_hash = "YOUR_API_HASH"

client = TelegramClient(
    "jarvis_session",
    api_id,
    api_hash
)

# ==================================
# 2. Predefined responses
# ==================================

responses = {
    "hello": "Hey! How are you?",
    "hi": "Hello! What's up?",
    "سلام": "سلام! خوبی؟",
    "چطوری؟": "ممنون، خوبم!",
    "کجایی؟": "فعلاً مشغولم.",
}

# ==================================
# 3. Auto-reply settings
# ==================================

AUTO_REPLY = True

# Avoid replying repeatedly to the same person
last_reply = {}
COOLDOWN = 30  # seconds


# ==================================
# 4. Message handler
# ==================================

@client.on(events.NewMessage(incoming=True))
async def auto_reply(event):

    if not AUTO_REPLY:
        return

    if not event.is_private:
        return

    message = event.raw_text.strip().casefold()

    # Find a predefined response
    reply = responses.get(message)

    # Ignore messages without a matching response
    if reply is None:
        return

    sender_id = event.sender_id
    current_time = time.time()

    if sender_id in last_reply:
        if current_time - last_reply[sender_id] < COOLDOWN:
            return

    await event.reply(reply)

    last_reply[sender_id] = current_time

    print(f"Jarvis replied to {sender_id}")


# ==================================
# 5. Start Jarvis
# ==================================

print("Starting Jarvis...")

client.start()

print("Jarvis is online!")

client.run_until_disconnected()

