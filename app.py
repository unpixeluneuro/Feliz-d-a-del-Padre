from flask import Flask, render_template
import os

app = Flask(__name__)

# Tu lista de carpetas
categorias_fotos = [
    "Claudia", "Cuando más peque", "Hermano", 
    "Ingrid y Hugo", "Juan", "Macotas", 
    "Mamá", "Momentos graciosos", "Oliver", "Papá"
]

@app.route('/')
def inicio():
    return render_template('index.html', categorias=categorias_fotos)

@app.route('/album/<nombre_categoria>')
def album(nombre_categoria):
    # Python busca la ruta hacia la carpeta dentro de 'static'
    carpeta_ruta = os.path.join('static', nombre_categoria)
    imagenes = []
    
    # Si la carpeta existe, Python lee todos los nombres de las fotos que hay dentro
    if os.path.exists(carpeta_ruta):
        imagenes = os.listdir(carpeta_ruta)
        
    return render_template('album.html', categoria=nombre_categoria, imagenes=imagenes)

if __name__ == '__main__':
    app.run(debug=True)