
# Funciones:
# 1. Detecta presión en la alfombra (vía Processing)
# 2. Toma una foto con la cámara
# 3. Guarda el evento en SQLite
# 4. Envía mensaje con foto a Telegram

# ⏔⏔⏔⏔⏔⏔⏔⏔⏔⏔ ꒰ ᧔ෆ᧓ ꒱ ⏔⏔⏔⏔⏔⏔⏔⏔⏔⏔
# SISTEMA DE SEGURIDAD CON ALERTAS TELEGRAM

import os
import time
import asyncio
import sqlite3
import cv2
from datetime import datetime
from telegram import Bot
from telegram.error import TelegramError


# ───.✦ Telegram
TOKEN = "8819257465:AAE-9MyQh2DoTQHBKTAcrJVeW3Q6ySQvedg"
CHAT_ID = "6488062372"

# ───.✦ Rutas
CARPETA_PROYECTO = r"C:\Users\HP\Documents\XD\Security Project"
ARCHIVO_ALERTA = os.path.join(CARPETA_PROYECTO, "alerta.txt")
CARPETA_FOTOS = os.path.join(CARPETA_PROYECTO, "fotos")
BASE_DATOS = os.path.join(CARPETA_PROYECTO, "alertas.db")

# ───.✦ Cámara
CAMARA_ID = 0  # 0 = integrada, 1 = USB


# ───.✦ Carpeta de fotos
if not os.path.exists(CARPETA_FOTOS):
    os.makedirs(CARPETA_FOTOS)
    print(f"📁 Carpeta de fotos creada: {CARPETA_FOTOS}")

# ───.✦ Base de datos SQLite
def crear_base_datos():
    conn = sqlite3.connect(BASE_DATOS)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS eventos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            fecha TEXT,
            hora TEXT,
            valor_sensor INTEGER,
            foto TEXT,
            estado TEXT
        )
    ''')
    conn.commit()
    conn.close()
    print("📊 Base de datos SQLite lista ٩(ˊᗜˋ*)و")

# ───.✦ Llamar a la función para crear la BD
crear_base_datos()


# ───.✦ FUNCIONES
# Guarda un evento en la base de datos SQLite
def guardar_evento(valor_sensor, ruta_foto=None):
    try:
        conn = sqlite3.connect(BASE_DATOS)
        c = conn.cursor()

        fecha = datetime.now().strftime("%Y-%m-%d")
        hora = datetime.now().strftime("%H:%M:%S")

        c.execute('''
            INSERT INTO eventos (fecha, hora, valor_sensor, foto, estado)
            VALUES (?, ?, ?, ?, ?)
        ''', (fecha, hora, valor_sensor, ruta_foto, "ALERTA"))

        conn.commit()
        conn.close()
        print("💾 Evento guardado en la base de datos ദ്ദി◝ ⩊ ◜.ᐟ")
        return True
    except Exception as e:
        print(f"❌ Error al guardar en BD: {e} (｡•́︿•̀｡)")
        return False

def tomar_foto():
    try:
        cam = cv2.VideoCapture(CAMARA_ID)

        if not cam.isOpened():
            print(f"❌ No se pudo abrir la cámara {CAMARA_ID}")
            print("🔄 Intentando con cámara 0...")
            cam = cv2.VideoCapture(0)
            if not cam.isOpened():
                print("❌ No hay cámara disponible (｡•́︿•̀｡)")
                return None

        time.sleep(0.5)
        ret, frame = cam.read()
        cam.release()

        if ret:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nombre_archivo = f"alerta_{timestamp}.jpg"
            ruta_completa = os.path.join(CARPETA_FOTOS, nombre_archivo)
            cv2.imwrite(ruta_completa, frame)
            print(f"📸 Foto guardada: {ruta_completa}")
            return ruta_completa
        else:
            print("❌ No se pudo capturar la foto (｡•́︿•̀｡)")
            return None

    except Exception as e:
        print(f"❌ Error al tomar foto: {e} (｡•́︿•̀｡)")
        return None


# ───.✦ TELEGRAM
bot = Bot(token=TOKEN)
# Envía un mensaje a Telegram y opcionalmente una foto
async def enviar_mensaje_con_foto(mensaje, ruta_foto=None):
    try:
        if ruta_foto and os.path.exists(ruta_foto):
            with open(ruta_foto, 'rb') as foto:
                await bot.send_photo(
                    chat_id=CHAT_ID,
                    photo=foto,
                    caption=mensaje
                )
            print("✅ Mensaje con foto enviado a Telegram ദ്ദി◝ ⩊ ◜.ᐟ")
        else:
            await bot.send_message(chat_id=CHAT_ID, text=mensaje)
            print("✅ Mensaje enviado a Telegram ദ്ദി◝ ⩊ ◜.ᐟ")
        return True
    except TelegramError as e:
        print(f"❌(ᵕ—ᴗ—) Error de Telegram: {e}")
        return False


# ───.✦ VIGILAR ARCHIVO DE ALERTA
# Vigila si existe el archivo alerta.txt y activa la alerta
async def vigilar_archivo():
    print("(っ- ‸ - ς) Vigilando carpeta:", CARPETA_PROYECTO)
    print("📁₊ ⊹ Fotos guardadas en:", CARPETA_FOTOS)
    print("📊₊ ⊹ Base de datos:", BASE_DATOS)
    print("📱₊ ⊹ Enviando mensajes a CHAT_ID:", CHAT_ID)
    print("=" * 50)

    ultimo_envio = 0

    while True:
        try:
            if os.path.exists(ARCHIVO_ALERTA):
                print("📂 Archivo de alerta detectado")

                with open(ARCHIVO_ALERTA, "r") as f:
                    contenido = f.read().strip()
                print(f"📄 Contenido: '{contenido}'")

                if contenido == "ALERTA" and (time.time() - ultimo_envio > 30):
                    # 1. Tomar foto
                    print("📸 Tomando foto...")
                    ruta_foto = tomar_foto()

                    # 2. Guardar en base de datos
                    valor_sensor = 0
                    guardar_evento(valor_sensor, ruta_foto)

                    # 3. Preparar mensaje
                    mensaje = f"""🚨 ¡ALERTA DE SEGURIDAD! ( ˶°ㅁ°) !!

Se ha detectado presión en la alfombra de la entrada.

📅 Hora: {datetime.now().strftime("%d/%m/%Y %H:%M:%S")}
📍 Ubicación: Entrada principal
⚠️ Estado: Posible intruso o paquete detectado

ദ്ദി◝ ⩊ ◜📸.ᐟ Adjunto foto de la escena."""

                    # 4. Enviar a Telegram
                    if await enviar_mensaje_con_foto(mensaje, ruta_foto):
                        ultimo_envio = time.time()

                # Borrar archivo
                os.remove(ARCHIVO_ALERTA)
                print("🗑️(｡•́︿•̀｡) Archivo eliminado\n")

            await asyncio.sleep(0.5)

        except KeyboardInterrupt:
            print("\n∘ ∘ ∘ ( °ヮ° )  Programa detenido por el usuario")
            break
        except Exception as e:
            print(f"⚠️(ó﹏ò｡) Error: {e}")
            await asyncio.sleep(1)

# ───.✦ MAIN
async def main():
    print("=" * 50)
    print("・・・・ SISTEMA DE ALERTAS TELEGRAM CON CÁMARA Y BD ・・・・")
    print("=" * 50)

    try:
        me = await bot.get_me()
        print(f"◝(ᵔᗜᵔ)◜ Bot: @{me.username}")
        print(f"📱 Chat ID configurado: {CHAT_ID}")
    except Exception as e:
        print(f"⚠️(ó﹏ò｡) No se pudo conectar con el bot: {e}")
        return

    print("=" * 50)
    await vigilar_archivo()

if __name__ == "__main__":
    asyncio.run(main())