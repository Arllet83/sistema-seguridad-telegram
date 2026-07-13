import sqlite3
import os

# ───.✦ Ruta de tu base de datos
CARPETA_PROYECTO = r"C:\Users\HP\Documents\XD\Security Project"
BASE_DATOS = os.path.join(CARPETA_PROYECTO, "alertas.db")

# ───.✦ Muestra todos los eventos guardados en la base de datos
def ver_eventos():
    try:
        conn = sqlite3.connect(BASE_DATOS)
        c = conn.cursor()

        # Consultar todos los eventos
        c.execute('''
            SELECT id, fecha, hora, valor_sensor, foto, estado
            FROM eventos
            ORDER BY id DESC
        ''')

        eventos = c.fetchall()
        conn.close()

        if not eventos:
            print("📭 No hay eventos guardados aún.")
            return

        print("=" * 70)
        print("📊 EVENTOS GUARDADOS EN LA BASE DE DATOS ٩(ˊᗜˋ*)و")
        print("=" * 70)
        print(f"{'ID':<5} {'Fecha':<12} {'Hora':<10} {'Valor':<8} {'Foto':<30} {'Estado':<10}")
        print("-" * 70)

        for evento in eventos:
            id, fecha, hora, valor, foto, estado = evento
            nombre_foto = os.path.basename(foto) if foto else "Sin foto"
            print(f"{id:<5} {fecha:<12} {hora:<10} {valor:<8} {nombre_foto:<30} {estado:<10}")

        print("=" * 70)
        print(f"Total de eventos: {len(eventos)}")

    except Exception as e:
        print(f"❌(ó﹏ò｡) Error al leer la base de datos: {e}")

# ───.✦ #Muestra los últimos n eventos
def ver_ultimos(n=5):
    try:
        conn = sqlite3.connect(BASE_DATOS)
        c = conn.cursor()

        c.execute('''
            SELECT id, fecha, hora, valor_sensor, foto, estado
            FROM eventos
            ORDER BY id DESC
            LIMIT ?
        ''', (n,))

        eventos = c.fetchall()
        conn.close()

        if not eventos:
            print("📭 No hay eventos guardados aún. (ᵕ—ᴗ—)")
            return

        print("=" * 70)
        print(f"📊 ÚLTIMOS {len(eventos)} EVENTOS ദ്ദി(˵ •̀ ᴗ - ˵ ) ✧")
        print("=" * 70)
        print(f"{'ID':<5} {'Fecha':<12} {'Hora':<10} {'Valor':<8} {'Foto':<30} {'Estado':<10}")
        print("-" * 70)

        for evento in eventos:
            id, fecha, hora, valor, foto, estado = evento
            nombre_foto = os.path.basename(foto) if foto else "Sin foto"
            print(f"{id:<5} {fecha:<12} {hora:<10} {valor:<8} {nombre_foto:<30} {estado:<10}")

        print("=" * 70)

    except Exception as e:
        print(f"❌ Error al leer la base de datos: {e} (｡•́︿•̀｡)")

# ───.✦ Elimina todos los eventos de la base de datos (con confirmación)
def limpiar_bd():
    confirmar = input("⚠️(｡•́︿•̀｡) ¿Seguro que quieres eliminar TODOS los eventos? (s/n): ")
    if confirmar.lower() == 's':
        try:
            conn = sqlite3.connect(BASE_DATOS)
            c = conn.cursor()
            c.execute("DELETE FROM eventos")
            conn.commit()
            conn.close()
            print("🗑️ Todos los eventos eliminados.")
        except Exception as e:
            print(f"❌(｡•́︿•̀｡) Error al limpiar la BD: {e}")
    else:
        print("❌(｡•́︿•̀｡) Operación cancelada.")

# ───.✦ Menú para ver la base de datos
def menu():
    while True:
        print("\n" + "=" * 40)
        print("📊 GESTOR DE BASE DE DATOS ── .✦")
        print("=" * 40)
        print("1. Ver todos los eventos")
        print("2. Ver últimos 5 eventos")
        print("3. Ver últimos 10 eventos")
        print("4. Limpiar todos los eventos")
        print("5. Salir")
        print("=" * 40)

        opcion = input("Selecciona una opción: ")

        if opcion == "1":
            ver_eventos()
        elif opcion == "2":
            ver_ultimos(5)
        elif opcion == "3":
            ver_ultimos(10)
        elif opcion == "4":
            limpiar_bd()
        elif opcion == "5":
            print("👋 Hasta luego!( ˶ˆ꒳ˆ˵ )")
            break
        else:
            print("❌(ó﹏ò｡) Opción no válida. Intenta de nuevo.")

if __name__ == "__main__":
    menu()