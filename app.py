from flask import Flask, redirect, render_template, request, url_for
app = Flask(__name__)
recensioni_salvate = []

@app.route("/")
def home():
  return render_template("HTML_barber3.html")

@app.route("/tagli")
def tagli():
  return render_template("HTML_barber4.html")

@app.route("/recensioni", methods=["GET", "POST"])
def recensioni():
  if request.method == "POST":
    nome = request.form.get("nome", "").strip()
    testo = request.form.get("testo", "").strip()
    if nome and testo:
      recensioni_salvate.append({"nome": nome, "testo": testo})
    return redirect(url_for("recensioni"))

  return render_template("recensioni.html", recensioni=recensioni_salvate)

if __name__ == "__main__":
  app.run(debug=True)