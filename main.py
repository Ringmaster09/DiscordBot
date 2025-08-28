import threading
import uvicorn
from bot import run_bot

BOT_TOKEN = "YOUR_DISCORD_BOT_TOKEN"

def start_api():
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=False)

if __name__ == "__main__":
    threading.Thread(target=start_api).start()
    run_bot(BOT_TOKEN)
