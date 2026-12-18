
from flask import Flask, render_template, request

app = Flask(__name__)

foto_sfumature = ["1.png", "3.png", "4.png", "9.png"]
foto_disegni = ["2.png", "5.png", "6.png", "7.png", "8.png", "10.png"]

listino_prezzi = [
    {"servizio": "Taglio standard", "prezzo": "10€"},
    {"servizio": "Sfumatura + disegno", "prezzo": "12€"},
    {"servizio": "Taglio + barba", "prezzo": "15€"},
]

feedback_inseriti = []


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/catalogo")
def catalogo():
    return render_template(
        "catalogo.html",
        sfumature=foto_sfumature,
        disegni=foto_disegni,
    )


@app.route("/listino")
def listino():
    return render_template("listino.html", servizi=listino_prezzi)


@app.route("/feedback", methods=["GET", "POST"])
def feedback():
    esito = None

    if request.method == "POST":
        cliente = request.form["nome"].strip()
        commento = request.form["testo"].strip()
        if cliente and commento:
            feedback_inseriti.append({"cliente": cliente, "commento": commento})
            esito = "Recensione salvata con successo!"

    return render_template(
        "feedback.html",
        feedbacks=feedback_inseriti,
        esito=esito,
    )


if __name__ == "__main__":
    app.run(debug=True)