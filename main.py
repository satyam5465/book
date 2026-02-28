import os
import logging
import asyncio
import aiohttp
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart, Command
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

# Load environment variables from .env file (if any)
load_dotenv()

# Configure logging for production-level monitoring
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Fetch the bot token - Hardcoded for immediate Replit testing as requested
BOT_TOKEN = "8603509113:AAEvkz_lpovkOenyH-OoTciNl7wV6R3dKbg"

# Initialize Bot and Dispatcher
# Using DefaultBotProperties to set the default parse mode to HTML for pretty formatting
bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
dp = Dispatcher()

# --- API Integration ---

async def fetch_books_from_openlibrary(query: str, limit: int = 3) -> list:
    """
    Fetches book data asynchronously from the Open Library API.
    """
    url = f"https://openlibrary.org/search.json?q={query}&limit={limit}"
    
    async with aiohttp.ClientSession() as session:
        try:
            async with session.get(url, timeout=10) as response:
                if response.status != 200:
                    logger.error(f"OpenLibrary API returned status {response.status}")
                    return []
                
                data = await response.json()
                docs = data.get("docs", [])
                
                results = []
                for doc in docs:
                    title = doc.get("title", "Unknown Title")
                    author = ", ".join(doc.get("author_name", ["Unknown Author"]))
                    year = doc.get("first_publish_year", "Unknown Year")
                    key = doc.get("key", "")
                    
                    # Generate the read/download link
                    link = f"https://openlibrary.org{key}" if key else "Link unavailable"
                    
                    results.append({
                        "title": title,
                        "author": author,
                        "year": year,
                        "link": link
                    })
                return results
        except Exception as e:
            logger.error(f"Error fetching from OpenLibrary: {e}")
            return []

# --- Telegram Handlers ---

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    """
    Handles the /start command. Greets the user and explains how to use the bot.
    """
    welcome_text = (
        f"👋 Hello, <b>{message.from_user.first_name}</b>!\n\n"
        f"Welcome to the <b>Student Library Bot</b> 📚\n\n"
        f"I can help you find open-access, public domain, and borrowable books.\n"
        f"Just type the name of the book, subject, or author you are looking for, and I will search the database for you!\n\n"
        f"<i>Example: 'Calculus', 'Shakespeare', or 'Physics'</i>"
    )
    await message.answer(welcome_text)

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    """
    Handles the /help command.
    """
    help_text = (
        "🔍 <b>How to use this bot:</b>\n\n"
        "1. Simply type the name of the book or topic.\n"
        "2. I will search legal open-access libraries.\n"
        "3. You will receive links where you can read or download the book (PDF/EPUB if available in the public domain).\n\n"
        "<i>Note: To respect copyright laws, I only provide links to authorized, legal databases like Open Library.</i>"
    )
    await message.answer(help_text)

@dp.message(F.text)
async def handle_search_query(message: types.Message):
    """
    Handles standard text messages as search queries.
    """
    query = message.text.strip()
    
    # Ignore very short queries
    if len(query) < 2:
        await message.answer("⚠️ Please provide a longer search term.")
        return

    # Send a "typing..." action so the user knows the bot is working
    await bot.send_chat_action(chat_id=message.chat.id, action="typing")
    
    # Send a temporary loading message
    loading_msg = await message.answer("⏳ Searching the library database for you...")

    # Fetch the books
    books = await fetch_books_from_openlibrary(query)

    # Delete the loading message
    await bot.delete_message(chat_id=message.chat.id, message_id=loading_msg.message_id)

    # Format and send the results
    if not books:
        await message.answer("😔 Sorry, I couldn't find any free books matching that query. Try another keyword!")
        return

    response_text = f"📚 <b>Top Results for '{query}':</b>\n\n"
    for i, book in enumerate(books, 1):
        response_text += (
            f"<b>{i}. {book['title']}</b>\n"
            f"👤 Author: {book['author']}\n"
            f"📅 Year: {book['year']}\n"
            f"📖 <a href='{book['link']}'>Read / Download Here</a>\n\n"
        )
    
    response_text += "<i>Links point to Open Library, where you can borrow or download available formats (PDF/EPUB).</i>"
    
    # Disable web page preview to keep the chat clean
    await message.answer(response_text, disable_web_page_preview=True)

# --- Main Entry Point ---

async def main():
    """
    Starts the bot polling.
    """
    logger.info("Starting bot...")
    # Drop any pending updates so the bot doesn't respond to old messages upon restarting
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Bot stopped manually.")