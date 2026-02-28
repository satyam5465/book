Student Library Telegram Bot 📚

This is an industry-ready, asynchronous Telegram bot built with Python and aiogram 3.x. It searches the Open Library API for books and provides students with links to read, borrow, or download open-access and public domain books.

🛠️ Features

Fully Asynchronous: Uses aiohttp and asyncio to handle multiple users simultaneously without blocking.

Legal & Safe: Connects to authorized open-access databases, ensuring compliance with copyright laws.

Production Ready: Implements environment variables, robust logging, and error handling.

🚀 Local Setup Instructions

Get a Telegram Bot Token:

Open Telegram and search for the @BotFather.

Send /newbot and follow the prompts to create your bot.

Copy the API Token provided by BotFather.

Clone/Create the Project:
Place the main.py and requirements.txt files in a new directory.

Create a Virtual Environment (Recommended):

python -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate


Install Dependencies:

pip install -r requirements.txt


Set up Environment Variables:
Create a file named .env in the same folder as main.py and add your bot token:

TELEGRAM_BOT_TOKEN=your_bot_token_here


Run the Bot:

python main.py


Your bot is now live! Go to Telegram and send it a message.

☁️ Industry Deployment (Publishing)

To make this bot "industry level" and run it 24/7, you should not run it on your personal computer. Deploy it to a cloud provider:

Option A: Railway / Render (Easiest)

Upload this code to a GitHub repository.

Sign up for Railway.app or Render.com.

Create a new project from your GitHub repository.

Go to the project settings and add your TELEGRAM_BOT_TOKEN to the Environment Variables.

Set the Start Command to python main.py.

Option B: VPS (DigitalOcean, AWS, Linode) - Advanced

Rent a Linux server (e.g., Ubuntu).

SSH into your server, install Python 3, and clone your code.

Install dependencies.

Use systemd to create a background service for your bot so it runs continuously and restarts automatically if it crashes.