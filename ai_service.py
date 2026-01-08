import asyncio
import requests

class AIService:
    def __init__(self, endpoint_url: str):
        self.url = endpoint_url

    async def get_ai_response(self, user_id: str, channel_id: str, text: str) -> str:
        payload = {
            "userId": str(user_id),
            "guildId": "slack_workspace",
            "channelId": str(channel_id),
            "transcription": text
        }
        return await asyncio.to_thread(self._sync_request, payload)

    def _sync_request(self, payload):
        try:
            # verify=False handles local dev certificates
            response = requests.post(self.url, json=payload, timeout=30, verify=False)
            
            # Handle Success
            if response.status_code == 200:
                return response.json().get("aiResponse", "AI returned no text.")
            
            # Handle Errors (Debugging)
            if response.status_code == 400:
                print(f"DEBUG 400 ERROR: {response.text}")
            
            print(f"DEBUG: C# returned {response.status_code} - {response.text}")
            return f"C# Error: {response.status_code}"

        except Exception as e:
            return f"Connection failed: {str(e)}"