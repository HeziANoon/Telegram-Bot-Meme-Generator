from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
from Generator import create_meme

async def text(update, context):

    text = update.message.text
    temp_file = f"temp/meme_{update.message.id}.jpg"
    create_meme(text, temp_file)
    with open(temp_file, 'rb') as photo:
        await update.message.reply_photo(photo=photo)
    import os
    os.remove(temp_file)

app = ApplicationBuilder().token("BOT_TOKEN").build()

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text))

app.run_polling()