# from flask import Flask, jsonify, request

# app = Flask(__name__)

# alunos=["{\"id\": 1, \"nome\": \"João\", \"idade\": 20}", "{\"id\": 2, \"nome\": \"Amora\", \"idade\": 21}"]


# @app.route('/alunos', methods=['GET'])
# def listar_alunos():
#     return jsonify(alunos), 200 


# # @app.route('/alunos', methods=['POST'])
# # def adicionar_aluno():
# #     novo_aluno = request.get_json()
# #     if not all(k in novo_aluno for k in ("id", "nome", "idade")):
# #         return jsonify({"erro": "Dados incompletos"}), 400
# #     if any(aluno['id'] == novo_aluno['id'] for aluno in alunos):
# #         return jsonify({"erro": "Aluno com esse ID já existe"}), 400
# #     alunos.append(novo_aluno)
# #     return jsonify(novo_aluno), 201

# @app.route('/alunos/<int:id>', methods=['PUT'])
# def atualizar_aluno(id):
#     dados = request.get_json()
#     for aluno in alunos:
#         if aluno['id'] == id:
#             aluno.update(dados)
#             return jsonify(aluno), 200
#     return jsonify({"erro": "Aluno não encontrado"}), 404

# app.run(debug=True)



from flask import Flask, request, jsonify

app = Flask(__name__)


alunos = {}


@app.route('/alunos', methods=['GET'])
def listar_alunos():
    return jsonify(list(alunos.values())), 200


@app.route('/alunos', methods=['POST'])
def adicionar_aluno():
    dados = request.get_json()

    if not dados or 'id' not in dados or 'nome' not in dados or 'idade' not in dados:
        return jsonify({'erro': 'Dados inválidos'}), 400

    aluno_id = str(dados['id'])

    if aluno_id in alunos:
        return jsonify({'erro': 'Aluno com esse ID já existe'}), 400

    alunos[aluno_id] = {
        'id': aluno_id,
        'nome': dados['nome'],
        'idade': dados['idade']
    }
    return jsonify(alunos[aluno_id]), 201

@app.route('/alunos/<id>', methods=['PUT'])
def atualizar_aluno(id):
    if id not in alunos:
        return jsonify({'erro': 'Aluno não encontrado'}), 404

    dados = request.get_json()
    if not dados:
        return jsonify({'erro': 'Dados inválidos'}), 400

    aluno = alunos[id]
    aluno['nome'] = dados.get('nome', aluno['nome'])
    aluno['idade'] = dados.get('idade', aluno['idade'])

    return jsonify(aluno), 200


@app.route('/alunos/<id>', methods=['DELETE'])
def remover_aluno(id):
    if id not in alunos:
        return jsonify({'erro': 'Aluno não encontrado'}), 404

    del alunos[id]
    return jsonify({'mensagem': f'Aluno {id} removido com sucesso'}), 200

if __name__ == '__main__':
    app.run(debug=True)
