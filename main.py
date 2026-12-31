import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import requests

BOT_TOKEN = os.getenv("BOT_TOKEN")
SOLANA_WALLET = os.getenv("SOLANA_WALLET", "GubCYE2obCu4kjP3Ypx2BuRSCswKqQLBjpDynFjujhuE")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💳 Tarjetas de Regalo", callback_data="tarjetas")],
        [InlineKeyboardButton("💰 Precio Crypto", callback_data="crypto")],
    ]
    await update.message.reply_text("Qué onda bura! 🔥 ¿Qué querés?", reply_markup=InlineKeyboardMarkup(keyboard))

async def tarjetas_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("💳 Tarjeta $150 - $27", callback_data="card150")],
        [InlineKeyboardButton("💳 Tarjeta $250 - $37", callback_data="card250")],
    ]
    await update.message.reply_text("Elegí tu tarjeta 💳:", reply_markup=InlineKeyboardMarkup(keyboard))

async def crypto_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        r = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd", timeout=10).json()
        texto = f"💰 PRECIOS EN VIVO:\nBTC: ${r['bitcoin']['usd']}\nETH: ${r['ethereum']['usd']}\nSOL: ${r['solana']['usd']}"
    except:
        texto = "No pude traer los precios ahora, intentá de nuevo."
    await update.message.reply_text(texto)

async def botones(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "tarjetas":
        keyboard = [
            [InlineKeyboardButton("💳 Tarjeta $150 - $27", callback_data="card150")],
            [InlineKeyboardButton("💳 Tarjeta $250 - $37", callback_data="card250")],
        ]
        await query.edit_message_text("Elegí tu tarjeta 💳:", reply_markup=InlineKeyboardMarkup(keyboard))
    elif query.data in ["card150", "card250"]:
        precio = "$27" if query.data == "card150" else "$37"
        monto = "$150" if query.data == "card150" else "$250"
        await query.edit_message_text(f"💳 Tarjeta de Regalo {monto}\nPrecio: {precio}\n\nMandá el pago en Solana a:\n`{SOLANA_WALLET}`\n\nDespués mandame el comprobante por acá y te doy tu tarjeta 🔥", parse_mode="Markdown")
    elif query.data == "crypto":
        try:
            r = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum,solana&vs_currencies=usd", timeout=10).json()
            texto = f"💰 PRECIOS EN VIVO:\nBTC: ${r['bitcoin']['usd']}\nETH: ${r['ethereum']['usd']}\nSOL: ${r['solana']['usd']}"
        except:
            texto = "No pude traer los precios ahora."
        await query.edit_message_text(texto)

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("tarjetas", tarjetas_cmd))
    app.add_handler(CommandHandler("crypto", crypto_cmd))
    app.add_handler(CallbackQueryHandler(botones))
    app.run_polling()

if __name__ == "__main__":
    main()
