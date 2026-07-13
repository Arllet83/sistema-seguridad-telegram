from flask import Flask, render_template_string
import sqlite3
import os

app = Flask(__name__)

CARPETA_PROYECTO = r"C:\Users\HP\Documents\XD\Security Project"
BASE_DATOS = os.path.join(CARPETA_PROYECTO, "alertas.db")

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Dashboard de Seguridad</title>
    <style>
        body { font-family: Arial; background: #1a1a2e; color: white; text-align: center; }
        .alerta { background: #e94560; padding: 20px; border-radius: 10px; margin: 20px; }
        .normal { background: #0f3460; padding: 20px; border-radius: 10px; margin: 20px; }
        table { margin: 20px auto; border-collapse: collapse; }
        th, td { padding: 10px 20px; border: 1px solid #555; }
        th { background: #16213e; }
        .foto { max-width: 200px; border-radius: 5px; }
    </style>
</head>
<body>
    <h1> Sistema de Seguridad</h1>
    <div class="normal">
        <h2> Estado: Vigilando</h2>
        <p>Última alerta: {{ ultima_alerta or "Ninguna" }}</p>
    </div>

    <h2> Historial de Alertas</h2>
    <table>
        <tr>
            <th>Fecha</th>
            <th>Hora</th>
            <th>Valor</th>
            <th>Foto</th>
            <th>Estado</th>
        </tr>
        {% for evento in eventos %}
        <tr>
            <td>{{ evento[1] }}</td>
            <td>{{ evento[2] }}</td>
            <td>{{ evento[3] }}</td>
            <td>
                {% if evento[4] %}
                    <img src="/foto/{{ evento[4] }}" class="foto">
                {% else %}
                    Sin foto
                {% endif %}
            </td>
            <td>{{ evento[5] }}</td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

@app.route('/')
def dashboard():
    conn = sqlite3.connect(BASE_DATOS)
    c = conn.cursor()

    # Obtener últimos 10 eventos
    c.execute('SELECT * FROM eventos ORDER BY id DESC LIMIT 10')
    eventos = c.fetchall()

    # Obtener última alerta
    c.execute('SELECT fecha, hora FROM eventos ORDER BY id DESC LIMIT 1')
    ultima = c.fetchone()
    ultima_alerta = f"{ultima[0]} {ultima[1]}" if ultima else None

    conn.close()

    return render_template_string(HTML, eventos=eventos, ultima_alerta=ultima_alerta)

@app.route('/foto/<path:ruta>')
def ver_foto(ruta):
    from flask import send_file
    return send_file(ruta)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)