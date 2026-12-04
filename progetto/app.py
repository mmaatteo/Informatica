from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/Aggiungi_recensione")
def Aggiungi_recensione():
    return render_template("Aggiungi_recensione.html")

@app.route("/Elenco_libri")
def Elenco_libri():
    return render_template("Elenco_libri.html")

@app.route("/Recensione_libri")
def Recensione_libri():
    return render_template("Recensione_libri.html")

@app.route("/homepage")
def homepage():
    return render_template("homepage.html")

@app.route("/base")
def base():
    return render_template("base.html")

if __name__ == "__main__":
    app.run(debug= True)