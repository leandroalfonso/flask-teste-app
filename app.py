from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '<h1>Flask App Teste</h1><p>Aplicação de teste rodando com sucesso!</p>'

if __name__ == '__main__':
    app.run(debug=True)
