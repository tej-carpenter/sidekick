import asyncio
from dotenv import load_dotenv
load_dotenv()
from app.services.gemini_service import GeminiService

async def main():
    intent = await GeminiService.detect_roadmap_intent('Create a machine learning roadmap')
    with open('intent_result.txt', 'w') as f:
        f.write(f"Intent Result: {intent}")

asyncio.run(main())
