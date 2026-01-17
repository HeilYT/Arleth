from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <title>Para Arleth 🌷</title>
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <style>
        body {
            background: linear-gradient(to bottom, #ffe4ec, #ffffff);
            font-family: 'Arial', sans-serif;
            text-align: center;
            padding: 40px;
            color: #444;
        }
        h1 {
            font-size: 32px;
        }
        p {
            font-size: 18px;
            line-height: 1.6;
        }
        button {
            background-color: #ff6f9c;
            border: none;
            border-radius: 30px;
            padding: 14px 26px;
            font-size: 16px;
            margin: 12px;
            color: white;
            cursor: pointer;
            transition: transform 0.2s;
        }
        button:hover {
            transform: scale(1.05);
        }
        .seccion {
            display: none;
            margin-top: 30px;
        }
    </style>
</head>
<body>

<h1>Hola Arleth 🌷</h1>
<p>
    Hice esto pensando en ti.<br>
    Con calma… y con el corazón.
</p>

<button onclick="mostrar('s1')">Continuar 🤍</button>

<div id="s1" class="seccion">
    <p>
        Hay personas que llegan sin hacer ruido,<br>
        pero se quedan en los pensamientos.
    </p>
    <button onclick="mostrar('s2')">Siguiente ✨</button>
</div>

<div id="s2" class="seccion">
    <p>
        Desde hace un tiempo,<br>
        tú eres una de esas personas para mí.
    </p>
    <button onclick="mostrar('s3')">…</button>
</div>

<div id="s3" class="seccion">
    <p>
        Me gustas.<br><br>
        No de una forma apresurada,<br>
        sino de esa que se siente sincera,<br>
        intensa… y real.
    </p>
    <h2>¿Te gustaría intentar algo conmigo? 💕</h2>

    <button onclick="si()">Sí 🤍</button>
    <button onclick="no()">Prefiero ser honesta</button>
</div>

<script>
function mostrar(id) {
    document.getElementById(id).style.display = "block";
}

function si() {
    document.body.innerHTML = `
        <h1>🤍</h1>
        <p>
            Gracias por atreverte.<br><br>
            Prometo cuidarte,<br>
            hacerte reír<br>
            y elegirte con sinceridad.
        </p>
    `;
}

function no() {
    document.body.innerHTML = `
        <h1>🤍</h1>
        <p>
            Gracias por tu honestidad.<br><br>
            Lo importante para mí<br>
            es que estés bien.
        </p>
    `;
}
</script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

if __name__ == "__main__":
    app.run()
