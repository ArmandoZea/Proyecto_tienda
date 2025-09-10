
from typing import List, Dict
import json
import os

from datetime import datetime

class Producto:
    def __init__(self, id: int, nombre: str, precio: float, stock: int, categoria: str):
        self.id = id
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        self.categoria = categoria
    
    def to_dict(self) -> Dict:
        return {
            'id': self.id,
            'nombre': self.nombre,
            'precio': self.precio,
            'stock': self.stock,
            'categoria': self.categoria
        }
    
    @classmethod
    def from_dict(cls, data: Dict):
        return cls(
            id=data['id'],
            nombre=data['nombre'],
            precio=data['precio'],
            stock=data['stock'],
            categoria=data['categoria']
        )

class Venta:
    def __init__(self, id_venta: int, fecha: str, productos: List[Dict], total: float, cliente: str = ""):
        self.id_venta = id_venta
        self.fecha = fecha
        self.productos = productos
        self.total = total
        self.cliente = cliente
    
    def to_dict(self) -> Dict:
        return {
            'id_venta': self.id_venta,
            'fecha': self.fecha,
            'productos': self.productos,
            'total': self.total,
            'cliente': self.cliente
        }

class Tienda:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos: List[Producto] = []
        self.ventas: List[Venta] = []
        self.ultimo_id_producto = 0
        self.ultimo_id_venta = 0
        self.cargar_datos()
    
    def guardar_datos(self):
        """Guarda los datos en archivos JSON"""
        datos = {
            'productos': [p.to_dict() for p in self.productos],
            'ventas': [v.to_dict() for v in self.ventas],
            'ultimo_id_producto': self.ultimo_id_producto,
            'ultimo_id_venta': self.ultimo_id_venta
        }
        
        with open('datos_tienda.json', 'w', encoding='utf-8') as f:
            json.dump(datos, f, ensure_ascii=False, indent=2)
    
    def cargar_datos(self):
        """Carga los datos desde archivos JSON"""
        try:
            if os.path.exists('datos_tienda.json'):
                with open('datos_tienda.json', 'r', encoding='utf-8') as f:
                    datos = json.load(f)
                
                self.productos = [Producto.from_dict(p) for p in datos['productos']]
                self.ventas = [Venta(**v) for v in datos['ventas']]
                self.ultimo_id_producto = datos.get('ultimo_id_producto', 0)
                self.ultimo_id_venta = datos.get('ultimo_id_venta', 0)
        except FileNotFoundError:
            print("No se encontraron datos previos. Iniciando con tienda vacía.")
        except Exception as e:
            print(f"Error al cargar datos: {e}")
    
    def agregar_producto(self, nombre: str, precio: float, stock: int, categoria: str):
        """Agrega un nuevo producto a la tienda"""
        self.ultimo_id_producto += 1
        producto = Producto(self.ultimo_id_producto, nombre, precio, stock, categoria)
        self.productos.append(producto)
        self.guardar_datos()
        return producto
    
    def buscar_producto(self, criterio: str, valor: str) -> List[Producto]:
        """Busca productos por diferentes criterios"""
        resultados = []
        for producto in self.productos:
            if criterio == 'id' and str(producto.id) == valor:
                resultados.append(producto)
            elif criterio == 'nombre' and valor.lower() in producto.nombre.lower():
                resultados.append(producto)
            elif criterio == 'categoria' and valor.lower() in producto.categoria.lower():
                resultados.append(producto)
        return resultados
    
    def realizar_venta(self, productos_venta: List[Dict], cliente: str = ""):
        """Realiza una venta de productos"""
        total = 0
        venta_detalles = []
        
        for item in productos_venta:
            producto = next((p for p in self.productos if p.id == item['id']), None)
            if producto and producto.stock >= item['cantidad']:
                subtotal = producto.precio * item['cantidad']
                total += subtotal
                producto.stock -= item['cantidad']
                venta_detalles.append({
                    'id': producto.id,
                    'nombre': producto.nombre,
                    'cantidad': item['cantidad'],
                    'precio_unitario': producto.precio,
                    'subtotal': subtotal
                })
            else:
                return False, f"No hay suficiente stock para el producto: {producto.nombre if producto else 'ID '+str(item['id'])}"
        
        self.ultimo_id_venta += 1
        venta = Venta(
            id_venta=self.ultimo_id_venta,
            fecha=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            productos=venta_detalles,
            total=total,
            cliente=cliente
        )
        self.ventas.append(venta)
        self.guardar_datos()
        return True, f"Venta realizada con éxito. Total: ${total:.2f}"
    
    def obtener_estadisticas(self):
        """Obtiene estadísticas de la tienda"""
        total_ventas = sum(venta.total for venta in self.ventas)
        total_ventas_count = len(self.ventas)
        total_productos = len(self.productos)
        productos_bajo_stock = [p for p in self.productos if p.stock < 5]
        
        # Ventas por categoría
        ventas_por_categoria = {}
        for venta in self.ventas:
            for producto in venta.productos:
                prod = next((p for p in self.productos if p.id == producto['id']), None)
                if prod:
                    if prod.categoria not in ventas_por_categoria:
                        ventas_por_categoria[prod.categoria] = 0
                    ventas_por_categoria[prod.categoria] += producto['subtotal']
        
        return {
            'total_ventas': total_ventas,
            'total_ventas_count': total_ventas_count,
            'total_productos': total_productos,
            'productos_bajo_stock': productos_bajo_stock,
            'ventas_por_categoria': ventas_por_categoria
        }