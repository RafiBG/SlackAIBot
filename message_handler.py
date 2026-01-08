import asyncio
import asyncio
import requests
from slack_bolt.async_app import AsyncApp

class SlackMessageHandler:
    def __init__(self, app: AsyncApp, ai_service):
        self.app = app
        self.ai_service = ai_service  # This is your AIService instance
        self._register_listeners()
    
    def _register_listeners(self):
        @self.app.event("app_mention")
        async def handle_mention(event, say):
            user_id = event.get("user")
            channel_id = event.get("channel")
            text = event.get("text")

            # We call the method on the ai_service instance we passed in __init__
            ai_response = await self.ai_service.get_ai_response(user_id, channel_id, text)
            
            await say(f"<@{user_id}> {ai_response}")

    async def get_ai_response(self, user_id: str, channel_id: str, text:str):
        payload = {
            "userId": user_id,
            "guildId": "slack_workspace",
            "channelId": channel_id,
            "transcription": text
        }

        def sync_post():
            # Matches your C# API requirements (port 7033 typically uses HTTPS)
            try:
                # verify=False allows local self-signed certificates (C# dev default)
                response = requests.post(self.endpoint, json=payload, timeout=30, verify=False)
                if response.status_code == 200:
                    return response.json().get("aiResponse", "C# returned empty.")
                return f"Error: C# Server status {response.status_code}"
            except Exception as e:
                return f"Connection Error: {str(e)}"
            
        # Run the blocking request in a background thread
        return await asyncio.to_thread(sync_post)