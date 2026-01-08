from slack_bolt.async_app import AsyncApp
from ai_service import AIService

class AICommands:
    def __init__(self, app: AsyncApp, ai_service: AIService):
        self.app = app
        self.ai_service = ai_service
        self._register_commands()

    def _register_commands(self):
        @self.app.command("/ask")
        async def handle_ask(ack, respond, command):
            # Acknowledge Slack within 3 seconds
            await ack()
            
            user_id = command['user_id']
            channel_id = command['channel_id']
            prompt = command['text']

            if not prompt:
                await respond("Please provide a question after the command!")
                return

            # Inform the user we are working on it
            await respond("Thinking...") 
            
            # Get response from C#
            response = await self.ai_service.get_ai_response(user_id, channel_id, prompt)
            
            # Final answer
            await respond(response)