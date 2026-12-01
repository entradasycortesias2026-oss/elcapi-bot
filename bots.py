import os
from http.server import BaseHTTPRequestHandler, HTTPServer
import threading
def _keep_alive():
    class H(BaseHTTPRequestHandler):
        def do_GET(self):
            self.send_response(200); self.end_headers(); self.wfile.write(b"OK")
        def log_message(self, *a): pass
    HTTPServer(("0.0.0.0", int(os.environ.get("PORT", 10000))), H).serve_forever()
threading.Thread(target=_keep_alive, daemon=True).start()

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "9238380708:AAHRC2H61hvUNaFAOIMtvAiiBN3Af5JrSVY"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("ME LLEGO UN START")
    await update.message.reply_text("Hola, soy Elcapi. Escribe /reglas")

async def reglas(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("REGLAS:\n1. Solo texto, no stickers\n2. Respeto\n3. Sin spam")

async def horario(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Horario: Lunes a Viernes 9 a 18 hrs")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("reglas", reglas))
app.add_handler(CommandHandler("horario", horario))
print("Bot prendido...")
app.run_polling()
