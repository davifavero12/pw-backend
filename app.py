from flask import Flask

app = Flask(__name__)

menu = """
<nav>
    <a href="/">inicio</a> |
    <a href="/sobre">sobre</a> |
    <a href="/contado">contado</a>
</nav>
<hr>
"""

@app.route("/")
def inicio():
    return menu + "<h1>pagina inicial!</h1><p>bem-vindo(a) ao meu site!</h1>"

@app.route("/sobre")
def sobre():
    return menu + "<h1>sobre</h1><p>site feito com python e flask</p>"

@app.route("/contado")
def contato():
    return menu + (
        "<h1>contado</h1>"
        "<p>email: contato@meusite.com</p>"
        "<p>tel: (51) 99999-9999</p>"
    )

if __name__ == "__main__":
    app.run(debug=True)