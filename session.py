# run this separately: generate_session.py
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

API_ID   = 21752358       # ← your API_ID
API_HASH = "fb46a136fed4a4de27ab057c7027fec3"      # ← your API_HASH

with TelegramClient(StringSession(), API_ID, API_HASH) as client:
    print("Your session string:")
    print(client.session.save())
