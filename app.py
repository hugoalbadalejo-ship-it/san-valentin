from flask import Flask, send_from_directory

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<title>Para María 🤍</title>

<style>
body {
    margin: 0;
    height: 100vh;
    background: radial-gradient(circle at bottom, #1b2735 0%, #090a0f 100%);
    overflow: hidden;
    font-family: Arial, sans-serif;
    color: white;
    text-align: center;
}

/* Estrellas */
.star {
    width: 2px;
    height: 2px;
    background: white;
    position: absolute;
    animation: moveStars 60s linear infinite;
}
@keyframes moveStars {
    from { transform: translateY(0); }
    to { transform: translateY(-2000px); }
}

/* Luna */
.moon {
    width: 120px;
    height: 120px;
    background: #f5f3ce;
    border-radius: 50%;
    position: absolute;
    top: 60px;
    right: 80px;
    box-shadow: 0 0 30px #fff;
    animation: float 6s ease-in-out infinite;
}
@keyframes float {
    0% { transform: translateY(0); }
    50% { transform: translateY(15px); }
    100% { transform: translateY(0); }
}

/* Tarjeta */
.card {
    background: rgba(255,255,255,0.12);
    padding: 35px;
    border-radius: 25px;
    max-width: 700px;
    margin: 120px auto;
    position: relative;
    z-index: 2;
}

h1 { font-size: 2.7em; }
p { font-size: 1.3em; }

/* Foto */
.foto {
    width: 250px;
    height: 250px;
    border-radius: 20px;
    object-fit: cover;
    margin: 25px 0;
    box-shadow: 0 0 20px rgba(255,255,255,0.4);
}

/* Botones */
button {
    margin: 15px;
    padding: 14px 30px;
    font-size: 1.1em;
    border: none;
    border-radius: 30px;
    cursor: pointer;
    background: #ffffff;
}
button:hover {
    background: #e6e6e6;
}

/* Corazones infinitos */
.heart {
    position: fixed;
    bottom: -30px;
    font-size: 24px;
    animation: floatHeart 8s linear forwards;
    opacity: 0.9;
}
@keyframes floatHeart {
    from { transform: translateY(0); opacity: 1; }
    to { transform: translateY(-100vh); opacity: 0; }
}
</style>

<script>
function playSong(song) {
    const audio = document.getElementById("audio");
    audio.src = song;
    audio.play();
}

// Corazones sin parar
setInterval(() => {
    const heart = document.createElement("div");
    heart.className = "heart";
    heart.innerText = "🤍";
    heart.style.left = Math.random() * 100 + "vw";
    heart.style.fontSize = (20 + Math.random() * 20) + "px";
    document.body.appendChild(heart);
    setTimeout(() => heart.remove(), 8000);
}, 350);

// Texto letra por letra
function mostrarMensaje() {
    const texto = "Te amo mucho 🤍 Eres lo mejor que tengo y quiero muchos años más contigo.";
    const contenedor = document.getElementById("mensaje");
    contenedor.innerHTML = "";
    let i = 0;
    const intervalo = setInterval(() => {
        contenedor.innerHTML += texto.charAt(i);
        i++;
        if (i >= texto.length) clearInterval(intervalo);
    }, 60);
}
</script>
</head>

<body>

<div class="moon"></div>

<script>
for (let i = 0; i < 150; i++) {
    let star = document.createElement("div");
    star.className = "star";
    star.style.left = Math.random() * window.innerWidth + "px";
    star.style.top = Math.random() * window.innerHeight + "px";
    document.body.appendChild(star);
}
</script>

<div class="card">
    <h1>🌙 María (24) & Hugo 💫</h1>

    <p>
        Gracias por cada beso, cada risa y cada abrazo.<br>
        Por esos momentos cuando dormimos juntos,<br>
        por todo el cariño que compartimos.
    </p>

    <p id="mensaje"></p>

    <button onclick="mostrarMensaje()">💌 Leer mi mensaje</button>

    <img src="/foto" class="foto">

    <p>Elige la canción 🤍</p>
    <button onclick="playSong('/luna')">🌙 Luna</button>
    <button onclick="playSong('/celine')">✨ Celine</button>
</div>

<audio id="audio" loop></audio>

</body>
</html>
"""

@app.route("/luna")
def luna():
    return send_from_directory(".", "luna.mp3")

@app.route("/celine")
def celine():
    return send_from_directory(".", "celine.mp3")

@app.route("/foto")
def foto():
    return send_from_directory(".", "foto.jpg")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
