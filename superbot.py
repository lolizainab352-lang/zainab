from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes
from openai import OpenAI

TELEGRAM_TOKEN = "8798555482:AAGvJrJq0zb9OM8ApsnMUY9SVglgLXKvkus"

# هنا تضعين المفتاح المجاني تماماً الذي سنأخذه من موقع Groq
GROQ_API_KEY  = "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"

client = OpenAI(
    api_key=GROQ_API_KEY,
    base_url="https://api.groq.com/openai/v1"
)

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # نموذج لاما 3 الخارق والسريع جداً من ميتا
            messages=[
                {"role": "system", "content": "أنت مساعد ذكي ومفيد وتتحدث باللغة العربية."},
                {"role": "user", "content": user_text}
            ]
        )
        reply = response.choices[0].message.content
    except Exception as e:
        reply = "عذراً، واجهت مشكلة في الاتصال بالذكاء الاصطناعي."
        print(f"حدث خطأ: {e}")

    await update.message.reply_text(reply)

if __name__== '__main__':
    app = ApplicationBuilder().token(TELEGRAM_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("🚀 بوت Groq المجاني يعمل الآن بنجاح خارق...")
    app.run_polling()