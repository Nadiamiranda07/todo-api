from flask import Flask, jsonify, request, abort

app = Flask(__name__)

todos = [
    {
        "id": 1,
        "task": "Belajar Flask",
        "done": False
    }
]

@app.route('/')
def home():
    return jsonify({
        "message": "Welcome To Todo API"
    })

@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route('/todos', methods=['GET'])
def get_todos():
    return jsonify({
        "status": "success",
        "data": todos
    })

@app.route('/todos', methods=['POST'])
def create_todo():

    if not request.json or 'task' not in request.json:
        abort(400)

    new_id = max([t['id'] for t in todos], default=0) + 1

    new_todo = {
        "id": new_id,
        "task": request.json['task'],
        "done": False
    }

    todos.append(new_todo)

    return jsonify({
        "status": "created",
        "data": new_todo
    }), 201

@app.route('/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):

    global todos

    todos = [t for t in todos if t['id'] != todo_id]

    return jsonify({
        "status": "deleted"
    })

if __name__ == '__main__':
    app.run(debug=True)