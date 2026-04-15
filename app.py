from flask import Flask, redirect, request, render_template, url_for
import sqlite3

app = Flask(__name__)

def init_database():
    conn = sqlite3.connect('kardex.db')
    
    conn.execute('''
        CREATE TABLE IF NOT EXISTS personas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            telefono TEXT NOT NULL,
            fecha_nacimiento TEXT NOT NULL
        )''')
    conn.commit()
    conn.close()
    
init_database()

#listado de registros
@app.route('/')
def index():
    conn = sqlite3.connect('kardex.db')
    conn
    
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM personas')
    personas = cursor.fetchall()
    conn.close()
    return render_template('index.html', personas=personas)

#nuevo registro
@app.route("/create")
def create():
    return render_template('create.html')

#guardar registro
@app.route('/save', methods=['POST'])
def save():
    nombre = request.form['nombre']
    telefono = request.form['telefono']
    fecha_nacimiento = request.form['fecha_nacimiento']
    
    conn = sqlite3.connect('kardex.db')
    cursor = conn.cursor()
    cursor.execute('''
                INSERT INTO personas (nombre, telefono, fecha_nacimiento) 
                VALUES (?, ?, ?)''', (nombre, telefono, fecha_nacimiento))
    conn.commit()
    conn.close()
    
    return redirect('/')

#editar registro
@app.route('/edit/<int:id>')
def persona_edit(id):
    conn = sqlite3.connect('kardex.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM personas WHERE id = ?', (id,))
    persona = cursor.fetchone()
    conn.close()
    
    return render_template('edit.html', persona=persona)

#guardar cambios
@app.route('/update', methods=['POST'])
def persona_update():
    id = request.form['id']
    nombre = request.form['nombre']
    telefono = request.form['telefono']
    fecha_nacimiento = request.form['fecha_nacimiento']
    
    conn = sqlite3.connect('kardex.db')
    cursor = conn.cursor()
    cursor.execute('''UPDATE personas SET nombre = ?, telefono = ?, fecha_nacimiento = ? WHERE id = ?''', (nombre, telefono, fecha_nacimiento, id))
    conn.commit()
    conn.close()
    
    return redirect('/')

#eliminar registro
@app.route('/delete/<int:id>')
def persona_delete(id):
    conn = sqlite3.connect('kardex.db')
    cursor = conn.cursor()
    cursor.execute('DELETE FROM personas WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5001)