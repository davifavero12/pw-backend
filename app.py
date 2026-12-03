from flask import Flask, request

app = Flask(__name__)

@app.route("/")
def inicio ():
    return"""
    <h1>pagina inicial</h1>
    <p>teste acessar uma rota inexistente, como <a href="/nao-existe">/nao-existe</a></p>
"""

@app.route("/erro-teste")
def erro_teste():
    resultado = 10 / 0
    return str(resultado)

@app.errorhandler(404)
def pagina_nao_encontra(erro):
    caminho_tentado = request.path
    return f"""
    <div style="font-family: arial, sans-serif; text-align: center; margin-top: 60px;">
    <h1 style="font-size: 72px; color: #d9534f; margin-bottom: 10px;">404</h1>
    <h2>ops! pagina nao encontrada</h2>
    <p>o endereço <strong><code>{caminho_tentado}</code></strong> nao existe neste servidor.</p>
    <p style="color: #666; font-size: 14px;">detalhe tecnico:{erro}</p>
    <br>
    <a href"/" style="padding: 10px 20px; background-color:#0275d8; color: white; text-decoretion: none; border-radius: 5px;"> voltar para o inicio</a>
    </div>
""", 404

@app.errorhandler(500)
def erro_interno(erro):
    return"""
        <div style="font-family: arial, sans-serif; text-align: center; margin-top: 60px;">
        <h1 style="font-size: 72px; color: #f0ad4e; margin-bottom: 10px;>500</h1>
        <h2>erro interno no servidor</h2>
        <p>
            ocorreu uma falha ao processar a solicitaçao.
            tente novamente mais tarde.
        </p>
        <br>
        <a href="/" style="padding" 10px 20px; background-color: #5bc0de; color: white; text-decoration: none; border-radius: 5px;">
            voltar para o inicio
        </a>
        </div>
""", 500

if __name__ == "__main__":
    app.run(debug=True)
    
