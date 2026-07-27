import asyncio
from app.services.gemini_service import GeminiService

async def run():
    print(await GeminiService.classify_document('Some text here'))

if __name__ == "__main__":
    asyncio.run(run())
