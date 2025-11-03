from flask import Flask, render_template, request, redirect
from models import init_db, agregar_reserva, obtener_productos

app = Flask(__name__)
init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/reserva', methods=['GET', 'POST'])
def reserva():
    if request.method == 'POST':
        nombre = request.form['nombre']
        fecha = request.form['fecha']
        agregar_reserva(nombre, fecha)
        return redirect('/')
    return render_template('reserva.html')

@app.route('/productos')
def productos():
    items = obtener_productos()
    return render_template('productos.html', productos=items)

if __name__ == '__main__':
    app.run(debug=True)

from models import obtener_reservas

@app.route('/admin')
def admin():
    reservas = obtener_reservas()
    productos = obtener_productos()
    return render_template('admin.html', reservas=reservas, productos=productos)

