import asyncio
from dotenv import load_dotenv
load_dotenv()
from app.services.gemini_service import GeminiService

async def main():
    intent = await GeminiService.detect_roadmap_intent('Create a machine learning roadmap')
    print('Intent:', intent)

asyncio.run(main())
