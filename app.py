from flask import Flask, render_template_string, request
import requests
from datetime import datetime, timedelta

app = Flask(__name__)

API_KEY = "b935722dccb55559b1e6da782bfdbdc4"

CAPITALES = [
    "Bogota", "Madrid", "Paris", "London", "Berlin", "Rome",
    "Tokyo", "Beijing", "Washington", "Ottawa", "Buenos Aires",
    "Mexico City", "Lima", "Caracas", "Santiago", "Brasilia"
]

html_template = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>App del Clima</title>
    <style>
        body {
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            flex-direction: column;
            font-family: Arial, sans-serif;
            background-image: url('/static/imagen_app.jpg'); /* tu imagen */
            background-size: cover;
            background-position: center;
            margin: 0;
            color: white;
        }
        h1 {
            font-size: 2em;
            margin-bottom: 20px;
            padding: 10px 20px;
            background-color: rgba(0,0,0,0.5);
            border-radius: 8px;
        }
        p {
            font-size: 1.2em;
            background-color: rgba(0,0,0,0.4);
            padding: 8px;
            border-radius: 6px;
        }
        form {
            margin-bottom: 20px;
        }
    </style>
</head>
<body>
    <h1>Consulta el clima</h1>
    <form method="post">
        <select name="ciudad" required>
            {% for capital in capitales %}
                <option value="{{ capital }}">{{ capital }}</option>
            {% endfor %}
        </select>
        <button type="submit">Consultar</button>
    </form>

    {% if clima %}
        <p><strong>Clima en {{ ciudad }}:</strong> {{ clima }}</p>
        <p><strong>Hora local:</strong> {{ hora_local }}</p>
        <p><strong>Zona horaria:</strong> UTC {{ zona_horaria }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    clima = None
    ciudad = None
    hora_local = None
    zona_horaria = None

    if request.method == "POST":
        ciudad = request.form["ciudad"]
        url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"
        respuesta = requests.get(url)
        datos = respuesta.json()

        if datos.get("cod") == 200:
            clima = datos["weather"][0]["description"]
            timezone_offset = datos.get("timezone", 0)
            zona_horaria = timezone_offset // 3600
            utc_now = datetime.utcnow()
            hora_local = (utc_now + timedelta(seconds=timezone_offset)).strftime("%Y-%m-%d %H:%M:%S")
        else:
            clima = f"Error: {datos.get('message')}"

    return render_template_string(
        html_template,
        ciudad=ciudad,
        clima=clima,
        hora_local=hora_local,
        zona_horaria=zona_horaria,
        capitales=CAPITALES
    )

if __name__ == "__main__":
    app.run(debug=True)
