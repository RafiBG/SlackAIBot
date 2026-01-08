import os
from slack_bolt.async_app import AsyncApp
from dotenv import load_dotenv

# Load .env file
load_dotenv()

class BotInstance:
    def __init__(self):
        self.app = AsyncApp(
            token=os.environ.get("SLACK_BOT_TOKEN")
        )
        print("Bot Instance Initialized")

    def get_app(self):
        return self.app