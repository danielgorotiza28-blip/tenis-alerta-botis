import time
import requests
from bs4 import BeautifulSoup
from telegram import Bot

TOKEN = "7592068286:AAFvpKvNmT_rZK7VII1iduYaya6SFHTBADY"
CHAT_ID = "5172985107"
bot = Bot(token=TOKEN)

URL = "https://www.livescore.com/es/tenis/"

def obtener_partidos():
    try:
        html = requests.get(URL, timeout=10).text
        soup = BeautifulSoup(html, "html.parser")

        partidos = []
        for m in soup.select("div.MuiGrid-root"):
            texto = m.get_text(" ", strip=True)
            if "6" in texto and "5" in texto:
                partidos.append(texto)

        return partidos

    except Exception as e:
        print("Error parseando:", e)
        return []


def enviar_alerta(texto):
    bot.send_message(chat_id=CHAT_ID, text=texto)


def main():
    enviados = set()

    while True:
        partidos = obtener_partidos()

        for p in partidos:
            if p not in enviados:
                enviar_alerta(f"⚠️ Partido va 6-5 en el Segundo Set:\n\n{p}")
                enviados.add(p)

        time.sleep(30)


if __name__ == "__main__":
    main()
