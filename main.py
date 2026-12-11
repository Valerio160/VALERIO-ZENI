
from flask import Flask, render_template, request

app = Flask(__name__)

VOCI_MENU = [
    {"titolo": "Home", "rotta": "pagina_home"},
    {"titolo": "Tagli", "rotta": "pagina_catalogo"},
    {"titolo": "Recensioni", "rotta": "pagina_feedback"},
]

FOTO_SFUMATURE = ["1.png", "3.png", "4.png", "9.png"]
FOTO_DISEGNI = ["2.png", "5.png", "6.png", "7.png", "8.png", "10.png"]

ELENCO_FEEDBACK = []

@app.route("/")
def pagina_home():
    return render_template("home.html", menu=VOCI_MENU)


@app.route("/catalogo")
def pagina_catalogo():
    return render_template(
        "catalogo.html",
        menu=VOCI_MENU,
        sfumature=FOTO_SFUMATURE,
        disegni=FOTO_DISEGNI,
    )

@app.route("/feedback", methods=["GET", "POST"])
def pagina_feedback():
    esito = None

    if request.method == "POST":
        cliente = request.form.get("nome", "").strip()
        commento = request.form.get("testo", "").strip()
        if cliente and commento:
            ELENCO_FEEDBACK.append({"cliente": cliente, "commento": commento})
            esito = "Recensione salvata con successo!"

    return render_template(
        "feedback.html",
        menu=VOCI_MENU,
        feedbacks=ELENCO_FEEDBACK,
        esito=esito,
    )

if __name__ == "__main__":
    app.run(debug=True)