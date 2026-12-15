import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

logging.basicConfig(level=logging.INFO)
TOKEN = os.environ["BOT_TOKEN"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Bot sedia. Guna:\n"
        "/risk <balance> <risk%> <sl_pips>\n"
        "Contoh: /risk 1000 1 20"
    )

async def risk(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        args = context.args
        if len(args) != 3:
            await update.message.reply_text("Format: /risk <balance> <risk%> <sl_pips>")
            return

        balance = float(args[0])
        risk_pct = float(args[1])
        sl_pips = float(args[2])

        risk_amount = balance * (risk_pct / 100)
        # 1 standard lot = $10 per pip (approx for USD quote)
        lot = risk_amount / (sl_pips * 10)

        await update.message.reply_text(
            f"Balance: ${balance:.2f}\n"
            f"Risk: {risk_pct}% = ${risk_amount:.2f}\n"
            f"SL: {sl_pips} pips\n"
            f"➡️ Lot size: {lot:.2f} standard lot\n"
            f"(1 lot = $10/pip, adjust ikut pair)"
        )
    except ValueError:
        await update.message.reply_text("Nombor tak valid. Contoh: /risk 1000 1 20")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("risk", risk))
    app.run_polling()

if __name__ == "__main__":
    main()
