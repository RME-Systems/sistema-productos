from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/")
def DarBienvenida():
    return "Bienvenido al sistema de productos"

@app.route("/acerca")
def acerca_de():
    return jsonify({
        "aplicacion": "Gestión de Productos",
        "version": 1.0,
        "autor": "Rodrigo Condori Flores" 
    })


productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

@app.route("/productos", methods=['GET'])
def ObtenerProductos():
    return jsonify(productos)

@app.route("/productos/<int:id>", methods=['GET'])
def ProductoPorId(id):
    ProductoEncontrado = None
    for producto in productos:
        if producto['id'] == id:
            ProductoEncontrado = producto
            break
    
    if ProductoEncontrado:
        return jsonify(ProductoEncontrado)
    else:
        return jsonify({"error": "Producto no encontrado"}), 404

@app.route("/productos", methods=['POST'])
def AgregarProducto():
    NuevoProducto = {
        "id": len(productos) + 1,
        "nombre": request.json['nombre'],
        "precio": request.json['precio']
    }
    productos.append(NuevoProducto)
    return jsonify({"mensaje": "Producto agregado correctamente"}), 201

@app.route("/productos/<int:id>", methods=['DELETE'])
def EliminarProducto(id):
    ProductoAEliminar = None
    for producto in productos:
        if producto['id'] == id:
            ProductoAEliminar = producto
            break
    
    if not ProductoAEliminar:
        return jsonify({"error": "Producto no encontrado"}), 404
    
    productos.remove(ProductoAEliminar)
    return jsonify({"mensaje": "Producto eliminado correctamente"})

if __name__ == "__main__":
    app.run(debug=True)