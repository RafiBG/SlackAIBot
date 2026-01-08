import asyncio
import os
from bot_instance import BotInstance
from ai_service import AIService
from message_handler import SlackMessageHandler
from ai_commands import AICommands
from slack_bolt.adapter.socket_mode.async_handler import AsyncSocketModeHandler
from dotenv import load_dotenv

# Load .env file
load_dotenv()

async def main():
    # Initialize Core
    bot_container = BotInstance()
    app = bot_container.get_app()
    
    # Initialize Service
    ai_service = AIService(os.environ.get("CSHARP_AI_ENDPOINT"))
    
    # Initialize Handlers (Events like mentions)
    SlackMessageHandler(app, ai_service)
    
    # Initialize Slash Commands
    AICommands(app, ai_service)

    # Start Bot
    handler = AsyncSocketModeHandler(app, os.environ["SLACK_APP_TOKEN"])
    print("AI Slack bot is ready!")
    await handler.start_async()

if __name__ == "__main__":
    asyncio.run(main())