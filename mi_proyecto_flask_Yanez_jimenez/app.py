from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

# Ejemplo de ruta adicional para tu proyecto
@app.route('/productos')
def productos():
    items = ['Laptop', 'Mouse', 'Teclado'] # Datos de ejemplo
    return render_template('productos.html', productos=items)

if __name__ == '__main__':
    app.run(debug=True)