import asyncio
from dotenv import load_dotenv
load_dotenv()
from app.services.gemini_service import GeminiService

async def main():
    intent = await GeminiService.detect_roadmap_intent('Create a machine learning roadmap')
    print("Intent:", intent)
    content = await GeminiService.generate_roadmap({"name": "Tester"}, custom_topic=intent['title'])
    print("Roadmap Content Length:", len(content))

asyncio.run(main())
