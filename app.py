from flask import Flask, jsonify, request

app = Flask(__name__)


usuarios = [
    {
        "id": 1,
        "nome": "Ana Souza",
        "cargo": "Analista Financeiro",
        "departamento": "Financeiro"
    },
    {
        "id": 2,
        "nome": "Carlos Lima",
        "cargo": "Analista de Dados",
        "departamento": "TI"
    },
    {
        "id": 3,
        "nome": "Mariana Alves",
        "cargo": "Assistente Administrativo",
        "departamento": "Operações"
    }
]


@app.route("/")
def home():
    return jsonify({
        "status": "API online",
        "mensagem": "Sistema de gestão de colaboradores funcionando"
    })


@app.route("/usuarios", methods=["GET"])
def listar_usuarios():
    return jsonify(usuarios)


@app.route("/usuarios", methods=["POST"])
def criar_usuario():
    dados = request.json

    novo_usuario = {
        "id": len(usuarios) + 1,
        "nome": dados["nome"],
        "cargo": dados.get("cargo", "Não informado"),
        "departamento": dados.get("departamento", "Não informado")
    }

    usuarios.append(novo_usuario)

    return jsonify({
        "mensagem": "Usuário criado com sucesso",
        "usuario": novo_usuario
    })


@app.route("/usuarios/<int:id>", methods=["GET"])
def buscar_usuario(id):
    for usuario in usuarios:
        if usuario["id"] == id:
            return jsonify(usuario)

    return jsonify({"erro": "Usuário não encontrado"}), 404


if __name__ == "__main__":
    app.run(debug=True)