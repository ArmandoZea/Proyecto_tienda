import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
from tkinter import scrolledtext
import matplotlib.pyplot as plt
from datetime import datetime
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from files import Tienda


class TiendaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Gestión de Tienda")
        self.root.geometry("1200x700")
        self.root.configure(bg='#f0f0f0')
        
        # Crear instancia de la tienda
        self.tienda = Tienda("Mi Tienda")
        
        # Configurar estilo
        self.setup_styles()
        
        # Crear notebook (pestañas)
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Crear pestañas
        self.crear_tab_inicio()
        self.crear_tab_productos()
        self.crear_tab_ventas()
        self.crear_tab_inventario()
        self.crear_tab_reportes()
        
        # Cargar datos iniciales
        self.actualizar_lista_productos()
        self.actualizar_estadisticas()
    
    def setup_styles(self):
        """Configurar estilos para la aplicación"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configurar colores
        style.configure('TNotebook', background='#f0f0f0')
        style.configure('TFrame', background='#f0f0f0')
        style.configure('TLabel', background='#f0f0f0', font=('Arial', 10))
        style.configure('TButton', font=('Arial', 10))
        style.configure('Header.TLabel', font=('Arial', 14, 'bold'))
        style.configure('Title.TLabel', font=('Arial', 18, 'bold'))
        
    def crear_tab_inicio(self):
        """Crear pestaña de inicio"""
        self.tab_inicio = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_inicio, text="Inicio")
        
        # Título
        title_label = ttk.Label(self.tab_inicio, text="Sistema de Gestión de Tienda", style='Title.TLabel')
        title_label.pack(pady=20)
        
        # Frame de estadísticas
        stats_frame = ttk.LabelFrame(self.tab_inicio, text="Estadísticas de la Tienda")
        stats_frame.pack(fill='x', padx=20, pady=10)
        
        # Labels para estadísticas
        self.total_ventas_label = ttk.Label(stats_frame, text="Total de Ventas: $0.00", style='Header.TLabel')
        self.total_ventas_label.pack(pady=5)
        
        self.total_ventas_count_label = ttk.Label(stats_frame, text="Número de Ventas: 0")
        self.total_ventas_count_label.pack(pady=5)
        
        self.total_productos_label = ttk.Label(stats_frame, text="Total de Productos: 0")
        self.total_productos_label.pack(pady=5)
        
        self.bajo_stock_label = ttk.Label(stats_frame, text="Productos con Stock Bajo: 0")
        self.bajo_stock_label.pack(pady=5)
        
        # Frame de acciones rápidas
        actions_frame = ttk.LabelFrame(self.tab_inicio, text="Acciones Rápidas")
        actions_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Button(actions_frame, text="Agregar Producto", command=self.mostrar_agregar_producto).pack(side='left', padx=10, pady=10)
        ttk.Button(actions_frame, text="Realizar Venta", command=self.mostrar_realizar_venta).pack(side='left', padx=10, pady=10)
        ttk.Button(actions_frame, text="Ver Inventario", command=self.mostrar_inventario).pack(side='left', padx=10, pady=10)
        
        # Últimas ventas
        ventas_frame = ttk.LabelFrame(self.tab_inicio, text="Últimas Ventas")
        ventas_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('id', 'fecha', 'cliente', 'total')
        self.ventas_tree = ttk.Treeview(ventas_frame, columns=columns, show='headings', height=8)
        
        self.ventas_tree.heading('id', text='ID')
        self.ventas_tree.heading('fecha', text='Fecha')
        self.ventas_tree.heading('cliente', text='Cliente')
        self.ventas_tree.heading('total', text='Total')
        
        self.ventas_tree.column('id', width=50)
        self.ventas_tree.column('fecha', width=150)
        self.ventas_tree.column('cliente', width=150)
        self.ventas_tree.column('total', width=100)
        
        scrollbar = ttk.Scrollbar(ventas_frame, orient=tk.VERTICAL, command=self.ventas_tree.yview)
        self.ventas_tree.configure(yscroll=scrollbar.set)
        
        self.ventas_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Cargar últimas ventas
        self.actualizar_ultimas_ventas()
    
    def crear_tab_productos(self):
        """Crear pestaña de gestión de productos"""
        self.tab_productos = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_productos, text="Productos")
        
        # Frame para formulario de producto
        form_frame = ttk.LabelFrame(self.tab_productos, text="Agregar/Editar Producto")
        form_frame.pack(fill='x', padx=20, pady=10)
        
        # Campos del formulario
        ttk.Label(form_frame, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.nombre_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.nombre_var, width=30).grid(row=0, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(form_frame, text="Precio:").grid(row=1, column=0, padx=5, pady=5, sticky='e')
        self.precio_var = tk.DoubleVar()
        ttk.Entry(form_frame, textvariable=self.precio_var, width=30).grid(row=1, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(form_frame, text="Stock:").grid(row=2, column=0, padx=5, pady=5, sticky='e')
        self.stock_var = tk.IntVar()
        ttk.Entry(form_frame, textvariable=self.stock_var, width=30).grid(row=2, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(form_frame, text="Categoría:").grid(row=3, column=0, padx=5, pady=5, sticky='e')
        self.categoria_var = tk.StringVar()
        ttk.Entry(form_frame, textvariable=self.categoria_var, width=30).grid(row=3, column=1, padx=5, pady=5, sticky='w')
        
        # Botones
        button_frame = ttk.Frame(form_frame)
        button_frame.grid(row=4, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="Agregar", command=self.agregar_producto).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Limpiar", command=self.limpiar_formulario).pack(side='left', padx=5)
        
        # Lista de productos
        list_frame = ttk.LabelFrame(self.tab_productos, text="Lista de Productos")
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('id', 'nombre', 'precio', 'stock', 'categoria')
        self.productos_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        self.productos_tree.heading('id', text='ID')
        self.productos_tree.heading('nombre', text='Nombre')
        self.productos_tree.heading('precio', text='Precio')
        self.productos_tree.heading('stock', text='Stock')
        self.productos_tree.heading('categoria', text='Categoría')
        
        self.productos_tree.column('id', width=50)
        self.productos_tree.column('nombre', width=200)
        self.productos_tree.column('precio', width=100)
        self.productos_tree.column('stock', width=80)
        self.productos_tree.column('categoria', width=150)
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.productos_tree.yview)
        self.productos_tree.configure(yscroll=scrollbar.set)
        
        self.productos_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Bind double click to edit
        self.productos_tree.bind('<Double-1>', self.editar_producto)
    
    def crear_tab_ventas(self):
        """Crear pestaña de ventas"""
        self.tab_ventas = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_ventas, text="Ventas")
        
        # Frame para información del cliente
        cliente_frame = ttk.LabelFrame(self.tab_ventas, text="Información del Cliente")
        cliente_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Label(cliente_frame, text="Nombre del Cliente:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.cliente_var = tk.StringVar()
        ttk.Entry(cliente_frame, textvariable=self.cliente_var, width=40).grid(row=0, column=1, padx=5, pady=5, sticky='w')
        
        # Frame para agregar productos a la venta
        agregar_frame = ttk.LabelFrame(self.tab_ventas, text="Agregar Producto a la Venta")
        agregar_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Label(agregar_frame, text="Producto:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.producto_venta_var = tk.StringVar()
        self.producto_venta_combo = ttk.Combobox(agregar_frame, textvariable=self.producto_venta_var, width=30, state='readonly')
        self.producto_venta_combo.grid(row=0, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(agregar_frame, text="Cantidad:").grid(row=0, column=2, padx=5, pady=5, sticky='e')
        self.cantidad_venta_var = tk.IntVar(value=1)
        ttk.Spinbox(agregar_frame, textvariable=self.cantidad_venta_var, from_=1, to=100, width=10).grid(row=0, column=3, padx=5, pady=5, sticky='w')
        
        ttk.Button(agregar_frame, text="Agregar", command=self.agregar_producto_venta).grid(row=0, column=4, padx=5, pady=5)
        
        # Lista de productos en la venta actual
        venta_frame = ttk.LabelFrame(self.tab_ventas, text="Productos en la Venta Actual")
        venta_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('id', 'nombre', 'precio', 'cantidad', 'subtotal')
        self.venta_actual_tree = ttk.Treeview(venta_frame, columns=columns, show='headings', height=10)
        
        self.venta_actual_tree.heading('id', text='ID')
        self.venta_actual_tree.heading('nombre', text='Nombre')
        self.venta_actual_tree.heading('precio', text='Precio Unit.')
        self.venta_actual_tree.heading('cantidad', text='Cantidad')
        self.venta_actual_tree.heading('subtotal', text='Subtotal')
        
        self.venta_actual_tree.column('id', width=50)
        self.venta_actual_tree.column('nombre', width=200)
        self.venta_actual_tree.column('precio', width=100)
        self.venta_actual_tree.column('cantidad', width=80)
        self.venta_actual_tree.column('subtotal', width=100)
        
        scrollbar = ttk.Scrollbar(venta_frame, orient=tk.VERTICAL, command=self.venta_actual_tree.yview)
        self.venta_actual_tree.configure(yscroll=scrollbar.set)
        
        self.venta_actual_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Total y botones
        total_frame = ttk.Frame(self.tab_ventas)
        total_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Label(total_frame, text="Total de la Venta:").pack(side='left', padx=5)
        self.total_venta_var = tk.StringVar(value="$0.00")
        ttk.Label(total_frame, textvariable=self.total_venta_var, style='Header.TLabel').pack(side='left', padx=5)
        
        ttk.Button(total_frame, text="Realizar Venta", command=self.realizar_venta).pack(side='right', padx=5)
        ttk.Button(total_frame, text="Cancelar Venta", command=self.cancelar_venta).pack(side='right', padx=5)
        
        # Inicializar lista de productos para la venta
        self.productos_venta_actual = []
        self.actualizar_combo_productos()
    
    def crear_tab_inventario(self):
        """Crear pestaña de inventario"""
        self.tab_inventario = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_inventario, text="Inventario")
        
        # Frame de búsqueda
        search_frame = ttk.LabelFrame(self.tab_inventario, text="Buscar Producto")
        search_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Label(search_frame, text="Buscar por:").grid(row=0, column=0, padx=5, pady=5, sticky='e')
        self.criterio_busqueda_var = tk.StringVar(value="nombre")
        criterio_combo = ttk.Combobox(search_frame, textvariable=self.criterio_busqueda_var, 
                                     values=["nombre", "categoria", "id"], width=15, state='readonly')
        criterio_combo.grid(row=0, column=1, padx=5, pady=5, sticky='w')
        
        ttk.Label(search_frame, text="Término:").grid(row=0, column=2, padx=5, pady=5, sticky='e')
        self.termino_busqueda_var = tk.StringVar()
        ttk.Entry(search_frame, textvariable=self.termino_busqueda_var, width=30).grid(row=0, column=3, padx=5, pady=5, sticky='w')
        
        ttk.Button(search_frame, text="Buscar", command=self.buscar_productos).grid(row=0, column=4, padx=5, pady=5)
        ttk.Button(search_frame, text="Mostrar Todos", command=self.actualizar_lista_productos).grid(row=0, column=5, padx=5, pady=5)
        
        # Lista de productos
        list_frame = ttk.LabelFrame(self.tab_inventario, text="Inventario de Productos")
        list_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        columns = ('id', 'nombre', 'precio', 'stock', 'categoria')
        self.inventario_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=15)
        
        self.inventario_tree.heading('id', text='ID')
        self.inventario_tree.heading('nombre', text='Nombre')
        self.inventario_tree.heading('precio', text='Precio')
        self.inventario_tree.heading('stock', text='Stock')
        self.inventario_tree.heading('categoria', text='Categoría')
        
        self.inventario_tree.column('id', width=50)
        self.inventario_tree.column('nombre', width=200)
        self.inventario_tree.column('precio', width=100)
        self.inventario_tree.column('stock', width=80)
        self.inventario_tree.column('categoria', width=150)
        
        # Colorear filas según stock
        self.inventario_tree.tag_configure('bajo_stock', background='#ffcccc')
        self.inventario_tree.tag_configure('stock_medio', background='#ffffcc')
        self.inventario_tree.tag_configure('stock_alto', background='#ccffcc')
        
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.inventario_tree.yview)
        self.inventario_tree.configure(yscroll=scrollbar.set)
        
        self.inventario_tree.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
        # Frame de acciones
        actions_frame = ttk.Frame(self.tab_inventario)
        actions_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Button(actions_frame, text="Actualizar Stock", command=self.mostrar_actualizar_stock).pack(side='left', padx=5)
        ttk.Button(actions_frame, text="Exportar Inventario", command=self.exportar_inventario).pack(side='left', padx=5)
    
    def crear_tab_reportes(self):
        """Crear pestaña de reportes"""
        self.tab_reportes = ttk.Frame(self.notebook)
        self.notebook.add(self.tab_reportes, text="Reportes")
        
        # Frame de controles de reporte
        controls_frame = ttk.LabelFrame(self.tab_reportes, text="Opciones de Reporte")
        controls_frame.pack(fill='x', padx=20, pady=10)
        
        ttk.Button(controls_frame, text="Generar Reporte de Ventas", command=self.generar_reporte_ventas).pack(side='left', padx=5, pady=5)
        ttk.Button(controls_frame, text="Generar Reporte de Productos", command=self.generar_reporte_productos).pack(side='left', padx=5, pady=5)
        ttk.Button(controls_frame, text="Mostrar Gráficos", command=self.mostrar_graficos).pack(side='left', padx=5, pady=5)
        
        # Área de reporte
        report_frame = ttk.LabelFrame(self.tab_reportes, text="Reporte")
        report_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        self.reporte_text = scrolledtext.ScrolledText(report_frame, wrap=tk.WORD, width=80, height=20)
        self.reporte_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Frame para gráficos (inicialmente oculto)
        self.graficos_frame = ttk.Frame(self.tab_reportes)
        
    # Métodos de funcionalidad
    def actualizar_estadisticas(self):
        """Actualizar las estadísticas en la pestaña de inicio"""
        stats = self.tienda.obtener_estadisticas()
        
        self.total_ventas_label.config(text=f"Total de Ventas: ${stats['total_ventas']:.2f}")
        self.total_ventas_count_label.config(text=f"Número de Ventas: {stats['total_ventas_count']}")
        self.total_productos_label.config(text=f"Total de Productos: {stats['total_productos']}")
        self.bajo_stock_label.config(text=f"Productos con Stock Bajo: {len(stats['productos_bajo_stock'])}")
    
    def actualizar_ultimas_ventas(self):
        """Actualizar la lista de últimas ventas"""
        # Limpiar treeview
        for item in self.ventas_tree.get_children():
            self.ventas_tree.delete(item)
        
        # Agregar últimas 10 ventas
        for venta in self.tienda.ventas[-10:]:
            self.ventas_tree.insert('', 'end', values=(
                venta.id_venta,
                venta.fecha,
                venta.cliente,
                f"${venta.total:.2f}"
            ))
    
    def actualizar_lista_productos(self):
        """Actualizar la lista de productos en todas las pestañas"""
        # Limpiar treeviews
        for tree in [self.productos_tree, self.inventario_tree]:
            for item in tree.get_children():
                tree.delete(item)
        
        # Agregar productos
        for producto in self.tienda.productos:
            # Determinar color según stock
            tags = ()
            if producto.stock < 5:
                tags = ('bajo_stock',)
            elif producto.stock < 15:
                tags = ('stock_medio',)
            else:
                tags = ('stock_alto',)
            
            # Insertar en ambos treeviews
            values = (
                producto.id,
                producto.nombre,
                f"${producto.precio:.2f}",
                producto.stock,
                producto.categoria
            )
            
            self.productos_tree.insert('', 'end', values=values)
            self.inventario_tree.insert('', 'end', values=values, tags=tags)
    
    def actualizar_combo_productos(self):
        """Actualizar el combobox de productos para ventas"""
        productos = [f"{p.id} - {p.nombre} (${p.precio:.2f})" for p in self.tienda.productos]
        self.producto_venta_combo['values'] = productos
        if productos:
            self.producto_venta_combo.current(0)
    
    def agregar_producto(self):
        """Agregar un nuevo producto"""
        try:
            nombre = self.nombre_var.get().strip()
            precio = self.precio_var.get()
            stock = self.stock_var.get()
            categoria = self.categoria_var.get().strip()
            
            if not nombre or not categoria:
                messagebox.showerror("Error", "El nombre y la categoría son obligatorios")
                return
            
            if precio <= 0 or stock < 0:
                messagebox.showerror("Error", "El precio debe ser mayor a 0 y el stock no puede ser negativo")
                return
            
            producto = self.tienda.agregar_producto(nombre, precio, stock, categoria)
            messagebox.showinfo("Éxito", f"Producto '{producto.nombre}' agregado con ID {producto.id}")
            
            self.limpiar_formulario()
            self.actualizar_lista_productos()
            self.actualizar_combo_productos()
            self.actualizar_estadisticas()
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese valores válidos")
        except Exception as e:
            messagebox.showerror("Error", f"Ocurrió un error: {e}")
    
    def limpiar_formulario(self):
        """Limpiar el formulario de producto"""
        self.nombre_var.set("")
        self.precio_var.set(0.0)
        self.stock_var.set(0)
        self.categoria_var.set("")
    
    def editar_producto(self, event):
        """Editar producto al hacer doble clic"""
        selection = self.productos_tree.selection()
        if not selection:
            return
        
        item = self.productos_tree.item(selection[0])
        product_id = item['values'][0]
        
        # Buscar producto
        producto = next((p for p in self.tienda.productos if p.id == product_id), None)
        if not producto:
            return
        
        # Llenar formulario
        self.nombre_var.set(producto.nombre)
        self.precio_var.set(producto.precio)
        self.stock_var.set(producto.stock)
        self.categoria_var.set(producto.categoria)
        
        # Crear ventana de edición
        self.mostrar_ventana_edicion(producto)
    
    def mostrar_ventana_edicion(self, producto):
        """Mostrar ventana de edición de producto"""
        edit_window = tk.Toplevel(self.root)
        edit_window.title(f"Editar Producto: {producto.nombre}")
        edit_window.geometry("400x300")
        edit_window.transient(self.root)
        edit_window.grab_set()
        
        ttk.Label(edit_window, text="Nombre:").pack(pady=5)
        nombre_edit_var = tk.StringVar(value=producto.nombre)
        ttk.Entry(edit_window, textvariable=nombre_edit_var, width=30).pack(pady=5)
        
        ttk.Label(edit_window, text="Precio:").pack(pady=5)
        precio_edit_var = tk.DoubleVar(value=producto.precio)
        ttk.Entry(edit_window, textvariable=precio_edit_var, width=30).pack(pady=5)
        
        ttk.Label(edit_window, text="Stock:").pack(pady=5)
        stock_edit_var = tk.IntVar(value=producto.stock)
        ttk.Entry(edit_window, textvariable=stock_edit_var, width=30).pack(pady=5)
        
        ttk.Label(edit_window, text="Categoría:").pack(pady=5)
        categoria_edit_var = tk.StringVar(value=producto.categoria)
        ttk.Entry(edit_window, textvariable=categoria_edit_var, width=30).pack(pady=5)
        
        def guardar_cambios():
            try:
                producto.nombre = nombre_edit_var.get().strip()
                producto.precio = precio_edit_var.get()
                producto.stock = stock_edit_var.get()
                producto.categoria = categoria_edit_var.get().strip()
                
                self.tienda.guardar_datos()
                self.actualizar_lista_productos()
                self.actualizar_combo_productos()
                edit_window.destroy()
                messagebox.showinfo("Éxito", "Producto actualizado correctamente")
                
            except ValueError:
                messagebox.showerror("Error", "Por favor ingrese valores válidos")
        
        ttk.Button(edit_window, text="Guardar Cambios", command=guardar_cambios).pack(pady=20)
        ttk.Button(edit_window, text="Cancelar", command=edit_window.destroy).pack(pady=5)
    
    def agregar_producto_venta(self):
        """Agregar producto a la venta actual"""
        seleccion = self.producto_venta_combo.get()
        if not seleccion:
            return
        
        # Obtener ID del producto
        product_id = int(seleccion.split(' - ')[0])
        cantidad = self.cantidad_venta_var.get()
        
        # Buscar producto
        producto = next((p for p in self.tienda.productos if p.id == product_id), None)
        if not producto:
            messagebox.showerror("Error", "Producto no encontrado")
            return
        
        if cantidad <= 0:
            messagebox.showerror("Error", "La cantidad debe ser mayor a 0")
            return
        
        if producto.stock < cantidad:
            messagebox.showerror("Error", f"No hay suficiente stock. Stock disponible: {producto.stock}")
            return
        
        # Verificar si el producto ya está en la venta
        for item in self.productos_venta_actual:
            if item['id'] == product_id:
                # Actualizar cantidad
                item['cantidad'] += cantidad
                break
        else:
            # Agregar nuevo producto a la venta
            self.productos_venta_actual.append({
                'id': product_id,
                'cantidad': cantidad
            })
        
        # Actualizar treeview de venta actual
        self.actualizar_venta_actual()
    
    def actualizar_venta_actual(self):
        """Actualizar la visualización de la venta actual"""
        # Limpiar treeview
        for item in self.venta_actual_tree.get_children():
            self.venta_actual_tree.delete(item)
        
        total_venta = 0
        
        # Agregar productos
        for item in self.productos_venta_actual:
            producto = next((p for p in self.tienda.productos if p.id == item['id']), None)
            if producto:
                subtotal = producto.precio * item['cantidad']
                total_venta += subtotal
                
                self.venta_actual_tree.insert('', 'end', values=(
                    producto.id,
                    producto.nombre,
                    f"${producto.precio:.2f}",
                    item['cantidad'],
                    f"${subtotal:.2f}"
                ))
        
        # Actualizar total
        self.total_venta_var.set(f"${total_venta:.2f}")
    
    def realizar_venta(self):
        """Realizar la venta actual"""
        if not self.productos_venta_actual:
            messagebox.showwarning("Advertencia", "No hay productos en la venta")
            return
        
        cliente = self.cliente_var.get().strip()
        cliente = cliente if cliente else "Cliente no identificado"
        
        success, message = self.tienda.realizar_venta(self.productos_venta_actual, cliente)
        
        if success:
            messagebox.showinfo("Éxito", message)
            self.cancelar_venta()
            self.actualizar_lista_productos()
            self.actualizar_estadisticas()
            self.actualizar_ultimas_ventas()
        else:
            messagebox.showerror("Error", message)
    
    def cancelar_venta(self):
        """Cancelar la venta actual"""
        self.productos_venta_actual = []
        self.cliente_var.set("")
        self.actualizar_venta_actual()
    
    def buscar_productos(self):
        """Buscar productos según criterios"""
        criterio = self.criterio_busqueda_var.get()
        termino = self.termino_busqueda_var.get().strip()
        
        if not termino:
            self.actualizar_lista_productos()
            return
        
        resultados = self.tienda.buscar_producto(criterio, termino)
        
        # Limpiar treeview
        for item in self.inventario_tree.get_children():
            self.inventario_tree.delete(item)
        
        # Agregar resultados
        for producto in resultados:
            # Determinar color según stock
            tags = ()
            if producto.stock < 5:
                tags = ('bajo_stock',)
            elif producto.stock < 15:
                tags = ('stock_medio',)
            else:
                tags = ('stock_alto',)
            
            self.inventario_tree.insert('', 'end', values=(
                producto.id,
                producto.nombre,
                f"${producto.precio:.2f}",
                producto.stock,
                producto.categoria
            ), tags=tags)
    
    def mostrar_actualizar_stock(self):
        """Mostrar ventana para actualizar stock"""
        selection = self.inventario_tree.selection()
        if not selection:
            messagebox.showwarning("Advertencia", "Seleccione un producto para actualizar su stock")
            return
        
        item = self.inventario_tree.item(selection[0])
        product_id = item['values'][0]
        
        # Buscar producto
        producto = next((p for p in self.tienda.productos if p.id == product_id), None)
        if not producto:
            return
        
        # Crear ventana de actualización de stock
        stock_window = tk.Toplevel(self.root)
        stock_window.title(f"Actualizar Stock: {producto.nombre}")
        stock_window.geometry("300x200")
        stock_window.transient(self.root)
        stock_window.grab_set()
        
        ttk.Label(stock_window, text=f"Producto: {producto.nombre}").pack(pady=10)
        ttk.Label(stock_window, text=f"Stock actual: {producto.stock}").pack(pady=5)
        
        ttk.Label(stock_window, text="Nuevo stock:").pack(pady=5)
        nuevo_stock_var = tk.IntVar(value=producto.stock)
        ttk.Entry(stock_window, textvariable=nuevo_stock_var, width=10).pack(pady=5)
        
        def actualizar_stock():
            try:
                nuevo_stock = nuevo_stock_var.get()
                if nuevo_stock < 0:
                    messagebox.showerror("Error", "El stock no puede ser negativo")
                    return
                
                producto.stock = nuevo_stock
                self.tienda.guardar_datos()
                self.actualizar_lista_productos()
                stock_window.destroy()
                messagebox.showinfo("Éxito", "Stock actualizado correctamente")
                
            except ValueError:
                messagebox.showerror("Error", "Por favor ingrese un valor válido")
        
        ttk.Button(stock_window, text="Actualizar", command=actualizar_stock).pack(pady=20)
        ttk.Button(stock_window, text="Cancelar", command=stock_window.destroy).pack(pady=5)
    
    def exportar_inventario(self):
        """Exportar inventario a un archivo de texto"""
        try:
            with open('inventario.txt', 'w', encoding='utf-8') as f:
                f.write(f"Inventario de {self.tienda.nombre} - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n")
                f.write("="*50 + "\n")
                f.write(f"{'ID':<5} {'Nombre':<20} {'Precio':<10} {'Stock':<10} {'Categoría':<15}\n")
                f.write("-"*50 + "\n")
                
                for producto in self.tienda.productos:
                    f.write(f"{producto.id:<5} {producto.nombre:<20} ${producto.precio:<9.2f} {producto.stock:<10} {producto.categoria:<15}\n")
                
                f.write("="*50 + "\n")
                f.write(f"Total de productos: {len(self.tienda.productos)}\n")
            
            messagebox.showinfo("Éxito", "Inventario exportado a 'inventario.txt'")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo exportar el inventario: {e}")
    
    def generar_reporte_ventas(self):
        """Generar reporte de ventas"""
        stats = self.tienda.obtener_estadisticas()
        
        reporte = f"REPORTE DE VENTAS - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        reporte += "="*50 + "\n\n"
        reporte += f"Total de ventas: {stats['total_ventas_count']}\n"
        reporte += f"Ingreso total: ${stats['total_ventas']:.2f}\n\n"
        
        reporte += "Ventas por categoría:\n"
        for categoria, total in stats['ventas_por_categoria'].items():
            reporte += f"  - {categoria}: ${total:.2f}\n"
        
        reporte += "\nÚltimas 5 ventas:\n"
        for venta in self.tienda.ventas[-5:]:
            reporte += f"\nVenta #{venta.id_venta} - {venta.fecha}\n"
            reporte += f"Cliente: {venta.cliente}\n"
            reporte += f"Total: ${venta.total:.2f}\n"
            for producto in venta.productos:
                reporte += f"  - {producto['nombre']} x{producto['cantidad']}: ${producto['subtotal']:.2f}\n"
        
        self.mostrar_reporte(reporte)
    
    def generar_reporte_productos(self):
        """Generar reporte de productos"""
        stats = self.tienda.obtener_estadisticas()
        
        reporte = f"REPORTE DE PRODUCTOS - {datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        reporte += "="*50 + "\n\n"
        reporte += f"Total de productos: {stats['total_productos']}\n"
        reporte += f"Productos con stock bajo: {len(stats['productos_bajo_stock'])}\n\n"
        
        reporte += "Productos con stock bajo:\n"
        for producto in stats['productos_bajo_stock']:
            reporte += f"  - {producto.nombre} (ID: {producto.id}): {producto.stock} unidades\n"
        
        reporte += "\nTodos los productos:\n"
        reporte += f"{'ID':<5} {'Nombre':<20} {'Precio':<10} {'Stock':<10} {'Categoría':<15}\n"
        reporte += "-"*60 + "\n"
        
        for producto in self.tienda.productos:
            reporte += f"{producto.id:<5} {producto.nombre:<20} ${producto.precio:<9.2f} {producto.stock:<10} {producto.categoria:<15}\n"
        
        self.mostrar_reporte(reporte)
    
    def mostrar_reporte(self, contenido):
        """Mostrar reporte en el área de texto"""
        self.reporte_text.delete(1.0, tk.END)
        self.reporte_text.insert(tk.END, contenido)
    
    def mostrar_graficos(self):
        """Mostrar gráficos de estadísticas"""
        stats = self.tienda.obtener_estadisticas()
        
        # Ocultar área de texto y mostrar frame de gráficos
        self.reporte_text.pack_forget()
        self.graficos_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Limpiar frame de gráficos
        for widget in self.graficos_frame.winfo_children():
            widget.destroy()
        
        # Crear figura con subgráficos
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
        
        # Gráfico 1: Ventas por categoría
        categorias = list(stats['ventas_por_categoria'].keys())
        ventas = list(stats['ventas_por_categoria'].values())
        
        ax1.pie(ventas, labels=categorias, autopct='%1.1f%%')
        ax1.set_title('Ventas por Categoría')
        
        # Gráfico 2: Productos por nivel de stock
        bajo_stock = len([p for p in self.tienda.productos if p.stock < 5])
        medio_stock = len([p for p in self.tienda.productos if 5 <= p.stock < 15])
        alto_stock = len([p for p in self.tienda.productos if p.stock >= 15])
        
        niveles = ['Bajo Stock', 'Stock Medio', 'Alto Stock']
        cantidades = [bajo_stock, medio_stock, alto_stock]
        colores = ['#ffcccc', '#ffffcc', '#ccffcc']
        
        ax2.bar(niveles, cantidades, color=colores)
        ax2.set_title('Productos por Nivel de Stock')
        ax2.set_ylabel('Cantidad de Productos')
        
        # Ajustar diseño
        plt.tight_layout()
        
        # Integrar gráfico en Tkinter
        canvas = FigureCanvasTkAgg(fig, self.graficos_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Botón para volver a los reportes de texto
        ttk.Button(self.graficos_frame, text="Volver a Reportes de Texto", 
                  command=self.mostrar_reportes_texto).pack(pady=10)
    
    def mostrar_reportes_texto(self):
        """Volver a mostrar los reportes de texto"""
        self.graficos_frame.pack_forget()
        self.reporte_text.pack(fill='both', expand=True, padx=5, pady=5)
    
    def mostrar_agregar_producto(self):
        """Mostrar la pestaña de productos"""
        self.notebook.select(self.tab_productos)
    
    def mostrar_realizar_venta(self):
        """Mostrar la pestaña de ventas"""
        self.notebook.select(self.tab_ventas)
    
    def mostrar_inventario(self):
        """Mostrar la pestaña de inventario"""
        self.notebook.select(self.tab_inventario)