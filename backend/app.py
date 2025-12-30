from flask import Flask, request, jsonify
from flask_mysqldb import MySQL
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# MySQL config
app.config.from_pyfile('config.py')

mysql = MySQL(app)

@app.route("/")
def home():
    return "Flask backend is running successfully!"

# 📌 Get all todos
@app.route('/todos', methods=['GET'])
def get_todos():
    cursor = mysql.connection.cursor()
    cursor.execute("SELECT id, title, completed FROM todos")
    rows = cursor.fetchall()

    todos = []
    for row in rows:
        todos.append({
            "id": row[0],
            "title": row[1],
            "completed": bool(row[2])
        })

    return jsonify(todos)


# 📌 Add new todo
@app.route('/todos', methods=['POST'])
def add_todo():
    data = request.json
    cursor = mysql.connection.cursor()
    cursor.execute(
        "INSERT INTO todos (title) VALUES (%s)",
        (data['title'],)
    )
    mysql.connection.commit()
    return jsonify({"message": "Todo added"})

# 📌 Update todo
@app.route('/todos/<int:id>', methods=['PUT'])
def update_todo(id):
    data = request.json
    cursor = mysql.connection.cursor()
    cursor.execute(
        "UPDATE todos SET completed=%s WHERE id=%s",
        (data['completed'], id)
    )
    mysql.connection.commit()
    return jsonify({"message": "Todo updated"})

# 📌 Delete todo
@app.route('/todos/<int:id>', methods=['DELETE'])
def delete_todo(id):
    cursor = mysql.connection.cursor()
    cursor.execute(
        "DELETE FROM todos WHERE id=%s",
        (id,)
    )
    mysql.connection.commit()
    return jsonify({"message": "Todo deleted"})

if __name__ == '__main__':
    app.run(debug=True)
