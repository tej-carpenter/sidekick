import asyncio
import sys
sys.path.append('.')
from app.services.gemini_service import GeminiService
from dotenv import load_dotenv
load_dotenv()
async def main():
    intent = await GeminiService.detect_roadmap_intent('create a roadmap')
    print('Intent:', intent)
    if intent and 'title' in intent:
        roadmap = await GeminiService.generate_roadmap({'name':'A'}, intent['title'])
        print(roadmap)
asyncio.run(main())
