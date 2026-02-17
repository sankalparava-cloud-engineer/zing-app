from flask import Flask, jsonify, request, send_from_directory
import sqlite3

app = Flask(__name__)
DB = 'hr.db'

def init_db():
    conn = sqlite3.connect(DB)
    conn.execute('''CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        department TEXT NOT NULL,
        salary REAL NOT NULL
    )''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/api/employees', methods=['GET', 'POST'])
def employees():
    conn = sqlite3.connect(DB)
    if request.method == 'POST':
        data = request.json
        conn.execute('INSERT INTO employees (name, email, department, salary) VALUES (?, ?, ?, ?)',
                    (data['name'], data['email'], data['department'], data['salary']))
        conn.commit()
        conn.close()
        return jsonify({'status': 'success'}), 201
    
    cursor = conn.execute('SELECT * FROM employees')
    employees = [{'id': r[0], 'name': r[1], 'email': r[2], 'department': r[3], 'salary': r[4]} 
                 for r in cursor.fetchall()]
    conn.close()
    return jsonify(employees)

@app.route('/api/employees/<int:id>', methods=['DELETE'])
def delete_employee(id):
    conn = sqlite3.connect(DB)
    conn.execute('DELETE FROM employees WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
