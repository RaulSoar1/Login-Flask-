from flask import Flask, render_template, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "chave_secreta"

pratos = [
    {"id": 1, "nome": "Pizza"},
    {"id": 2, "nome": "Hambúrguer"},
    {"id": 3, "nome": "Lasanha"},
    {"id": 4, "nome": "Sushi"},
    {"id": 5, "nome": "Churrasco"},
    {"id": 6, "nome": "Sorvete"}
]

@app.route("/")
def inicio():
    return redirect(url_for("cardapio"))

@app.route("/cardapio")
def cardapio():
    favoritos = session.get("favoritos", [])

    return render_template(
        "cardapio.html",
        pratos=pratos,
        favoritos=favoritos
    )

@app.route("/favoritar/<int:id>")
def favoritar(id):
    favoritos = session.get("favoritos", [])

    if id in favoritos:
        favoritos.remove(id)
    else:
        favoritos.append(id)

    session["favoritos"] = favoritos

    return redirect(url_for("cardapio"))

@app.route("/favoritos")
def favoritos():
    favoritos_ids = session.get("favoritos", [])

    pratos_favoritos = []

    for prato in pratos:
        if prato["id"] in favoritos_ids:
            pratos_favoritos.append(prato)

    return render_template(
        "favoritos.html",
        pratos_favoritos=pratos_favoritos
    )

if __name__ == "__main__":
    app.run(debug=True)