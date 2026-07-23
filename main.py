import os
import telebot
from google import genai

TELEGRAM_TOKEN = "TU_TOKEN_DE_BOTFATHER_AQUI"
GEMINI_API_KEY = "TU_API_KEY_DE_GEMINI_AQUI"

bot = telebot.TeleBot(TELEGRAM_TOKEN)
client = genai.Client(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """Actúa como un robot con habilidad de visualización remota (Módulo TR-800).
Analiza la captura de pantalla del gráfico de trading adjunta y proporciona:
1. Mapeo de Datos Actuales (Precio, EMAs, RSI, Soportes/Resistencias visibles).
2. Escaneo de Estructura de Mercado.
3. Proyección de Visualización Remota a 2 Horas (Escenario Base, Bajista y Alcista con probabilidades).
4. Dictamen del Robot.
Mantén un tono robótico, táctico, preciso y estructurado con Markdown."""

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    bot.reply_to(message, "🤖 **SISTEMA TR-800 EN LÍNEA.**\nEnvíame una captura de pantalla de tu gráfico para iniciar el análisis táctico.")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    bot.reply_to(message, "`[PROCESANDO IMAGEN // INICIANDO ESCANEO TR-800...]`", parse_mode="Markdown")
    try:
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        image_path = "temp_chart.jpg"
        with open(image_path, 'wb') as new_file:
            new_file.write(downloaded_file)
            
        uploaded_file = client.files.upload(file=image_path)
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=[uploaded_file, SYSTEM_PROMPT]
        )
        bot.reply_to(message, response.text, parse_mode="Markdown")
        if os.path.exists(image_path):
            os.remove(image_path)
    except Exception as e:
        bot.reply_to(message, f"⚠️ Error en la telemetría: {str(e)}")

bot.infinity_polling()
