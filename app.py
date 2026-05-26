import streamlit as st
import numpy as np
import pandas as pd

# Importar librerías del profesor
from libreria_funciones_proyecto1 import (
    calcular_punto_equilibrio,
    calcular_margen_neto,
    calcular_ticket_promedio,
    calcular_tasa_crecimiento_ventas,
    calcular_roi,
    calcular_valor_futuro,
)
from libreria_clases_proyecto1 import InventarioProducto

# ─────────────────────────────────────────────
# Configuración general de la app
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Proyecto 1 – Python Fundamentals",
    page_icon="🐍",
    layout="wide"
)

# ─────────────────────────────────────────────
# Menú lateral
# ─────────────────────────────────────────────
pagina = st.sidebar.selectbox(
    "Navegación",
    ["🏠 Home", "📋 Ejercicio 1", "📊 Ejercicio 2", "🔧 Ejercicio 3", "🗂️ Ejercicio 4"]
)

# ══════════════════════════════════════════════
# HOME
# ══════════════════════════════════════════════
if pagina == "🏠 Home":
    st.title("🐍 Proyecto 1 – Python Fundamentals")
    st.subheader("Especialización en Python for Analytics · Módulo 1")

    st.markdown("---")

    col1, col2 = st.columns([1, 2])
    with col1:
        st.image(
            "https://upload.wikimedia.org/wikipedia/commons/c/c3/Python-logo-notext.svg",
            width=150
        )
    with col2:
        st.markdown("""
        **Estudiante:** Klessyth Abigaith Guevara Paisig

        **Módulo:** Módulo 1 – Python Fundamentals

        **Año:** 2026

        **Docente:** MSc. Carlos Carrillo Villavicencio
        """)

    st.markdown("---")
    st.subheader("📌 Descripción del proyecto")
    st.write(
        "Esta aplicación interactiva desarrollada en Streamlit integra los conceptos "
        "fundamentales del Módulo 1: variables, estructuras de datos, control de flujo, "
        "funciones, programación funcional y programación orientada a objetos (POO). "
        "Cada ejercicio explora un concepto clave a través de una interfaz interactiva."
    )

    st.subheader("🛠️ Tecnologías utilizadas")
    col1, col2, col3, col4 = st.columns(4)
    col1.success("🐍 Python 3")
    col2.info("📊 Streamlit")
    col3.warning("🔢 NumPy")
    col4.success("🐼 Pandas")

    st.markdown("---")
    st.markdown("""
    | Sección | Tema |
    |---|---|
    | Ejercicio 1 | Flujo de caja con listas |
    | Ejercicio 2 | Registro con NumPy, arrays y DataFrame |
    | Ejercicio 3 | Uso de funciones desde librería externa |
    | Ejercicio 4 | CRUD con clases desde librería externa |
    """)


# ══════════════════════════════════════════════
# EJERCICIO 1 – Flujo de caja con listas
# ══════════════════════════════════════════════
elif pagina == "📋 Ejercicio 1":
    st.title("📋 Ejercicio 1 – Flujo de Caja con Listas")

    st.markdown("""
    **Descripción:** Registra movimientos financieros (ingresos y gastos) en una lista.
    Ingresa el concepto, el tipo y el valor de cada movimiento, luego presiona el botón
    para agregarlo. Al final verás el resumen del flujo de caja.
    """)
    st.markdown("---")

    # Inicializar la lista en session_state para que los datos persistan
    if "movimientos" not in st.session_state:
        st.session_state.movimientos = []

    # ── Formulario de ingreso ──
    col1, col2, col3 = st.columns(3)
    with col1:
        concepto = st.text_input("Concepto", placeholder="Ej: Venta de producto")
    with col2:
        tipo = st.selectbox("Tipo de movimiento", ["Ingreso", "Gasto"])
    with col3:
        valor = st.number_input("Valor (S/.)", min_value=0.01, step=0.01, format="%.2f")

    if st.button("➕ Agregar movimiento"):
        if concepto.strip() == "":
            st.warning("Por favor ingresa un concepto.")
        else:
            st.session_state.movimientos.append({
                "Concepto": concepto.strip(),
                "Tipo": tipo,
                "Valor (S/.)": round(valor, 2)
            })
            st.success(f"Movimiento '{concepto}' agregado correctamente.")

    st.markdown("---")

    # ── Tabla de movimientos ──
    if st.session_state.movimientos:
        st.subheader("📄 Lista de movimientos registrados")
        df = pd.DataFrame(st.session_state.movimientos)
        st.dataframe(df, use_container_width=True)

        # ── Cálculos ──
        total_ingresos = sum(
            m["Valor (S/.)"] for m in st.session_state.movimientos if m["Tipo"] == "Ingreso"
        )
        total_gastos = sum(
            m["Valor (S/.)"] for m in st.session_state.movimientos if m["Tipo"] == "Gasto"
        )
        saldo = total_ingresos - total_gastos

        st.markdown("---")
        st.subheader("💰 Resultado del flujo de caja")
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Ingresos", f"S/. {total_ingresos:,.2f}")
        col2.metric("Total Gastos", f"S/. {total_gastos:,.2f}")
        col3.metric("Saldo Final", f"S/. {saldo:,.2f}", delta=f"{saldo:,.2f}")

        if saldo >= 0:
            st.success(f"✅ El flujo de caja está A FAVOR con un saldo de S/. {saldo:,.2f}")
        else:
            st.error(f"❌ El flujo de caja está EN CONTRA con un déficit de S/. {abs(saldo):,.2f}")

        if st.button("🗑️ Limpiar todos los movimientos"):
            st.session_state.movimientos = []
            st.rerun()
    else:
        st.info("Aún no has agregado movimientos. Usa el formulario de arriba.")


# ══════════════════════════════════════════════
# EJERCICIO 2 – NumPy, arrays y DataFrame
# ══════════════════════════════════════════════
elif pagina == "📊 Ejercicio 2":
    st.title("📊 Ejercicio 2 – Registro con NumPy, Arrays y DataFrame")

    st.markdown("""
    **Descripción:** Registra productos usando arreglos de NumPy. Cada vez que agregues
    un producto, los datos se almacenan en arrays y se convierten a un DataFrame que
    se muestra actualizado en pantalla.
    """)
    st.markdown("---")

    # Inicializar arrays en session_state
    if "arr_nombres" not in st.session_state:
        st.session_state.arr_nombres    = np.array([], dtype=str)
        st.session_state.arr_categorias = np.array([], dtype=str)
        st.session_state.arr_precios    = np.array([], dtype=float)
        st.session_state.arr_cantidades = np.array([], dtype=int)

    # ── Formulario ──
    col1, col2 = st.columns(2)
    with col1:
        nombre_prod = st.text_input("Nombre del producto", placeholder="Ej: Laptop Lenovo")
        categoria   = st.selectbox("Categoría", ["Tecnología", "Alimentos", "Ropa", "Hogar", "Otro"])
    with col2:
        precio    = st.number_input("Precio unitario (S/.)", min_value=0.01, step=0.01, format="%.2f")
        cantidad  = st.number_input("Cantidad", min_value=1, step=1)

    if st.button("➕ Agregar producto"):
        if nombre_prod.strip() == "":
            st.warning("Por favor ingresa el nombre del producto.")
        else:
            # Agregar a los arrays de NumPy
            st.session_state.arr_nombres    = np.append(st.session_state.arr_nombres,    nombre_prod.strip())
            st.session_state.arr_categorias = np.append(st.session_state.arr_categorias, categoria)
            st.session_state.arr_precios    = np.append(st.session_state.arr_precios,    round(precio, 2))
            st.session_state.arr_cantidades = np.append(st.session_state.arr_cantidades, int(cantidad))
            st.success(f"Producto '{nombre_prod}' agregado.")

    st.markdown("---")

    # ── Mostrar DataFrame ──
    if len(st.session_state.arr_nombres) > 0:
        totales = st.session_state.arr_precios * st.session_state.arr_cantidades

        df_productos = pd.DataFrame({
            "Producto":   st.session_state.arr_nombres,
            "Categoría":  st.session_state.arr_categorias,
            "Precio (S/.)": st.session_state.arr_precios,
            "Cantidad":   st.session_state.arr_cantidades,
            "Total (S/.)": np.round(totales, 2)
        })

        st.subheader("📦 Registro de productos")
        st.dataframe(df_productos, use_container_width=True)

        col1, col2, col3 = st.columns(3)
        col1.metric("Total registros", len(df_productos))
        col2.metric("Valor total inventario", f"S/. {totales.sum():,.2f}")
        col3.metric("Precio promedio", f"S/. {st.session_state.arr_precios.mean():,.2f}")

        if st.button("🗑️ Limpiar registros"):
            st.session_state.arr_nombres    = np.array([], dtype=str)
            st.session_state.arr_categorias = np.array([], dtype=str)
            st.session_state.arr_precios    = np.array([], dtype=float)
            st.session_state.arr_cantidades = np.array([], dtype=int)
            st.rerun()
    else:
        st.info("Aún no has registrado productos. Usa el formulario de arriba.")


# ══════════════════════════════════════════════
# EJERCICIO 3 – Funciones desde librería externa
# ══════════════════════════════════════════════
elif pagina == "🔧 Ejercicio 3":
    st.title("🔧 Ejercicio 3 – Funciones desde Librería Externa")

    st.markdown("""
    **Descripción:** Selecciona una función del área de **Administración / Negocios**
    de la librería `libreria_funciones_proyecto1.py`, ingresa los parámetros y ejecuta
    el cálculo. Los resultados se guardan en un histórico.
    """)
    st.markdown("---")

    # Inicializar histórico
    if "historico" not in st.session_state:
        st.session_state.historico = []

    # ── Selector de función ──
    funcion_sel = st.selectbox("Selecciona una función", [
        "Punto de Equilibrio",
        "Margen Neto",
        "Ticket Promedio",
        "Tasa de Crecimiento de Ventas",
        "ROI (Retorno sobre Inversión)",
        "Valor Futuro (Interés Compuesto)"
    ])

    resultado = None

    # ── Parámetros según función ──
    st.subheader("📥 Parámetros de entrada")

    if funcion_sel == "Punto de Equilibrio":
        st.markdown("Calcula las unidades mínimas a vender para cubrir todos los costos.")
        col1, col2, col3 = st.columns(3)
        cf  = col1.number_input("Costos fijos (S/.)", min_value=0.01, value=5000.0, step=100.0)
        pu  = col2.number_input("Precio unitario (S/.)", min_value=0.01, value=50.0, step=1.0)
        cvu = col3.number_input("Costo variable unitario (S/.)", min_value=0.0, value=20.0, step=1.0)
        if st.button("▶ Calcular"):
            try:
                resultado = calcular_punto_equilibrio(cf, pu, cvu)
                resultado["función"] = funcion_sel
                st.session_state.historico.append(resultado)
            except ValueError as e:
                st.error(str(e))

    elif funcion_sel == "Margen Neto":
        st.markdown("Calcula la utilidad bruta, neta y el margen neto del negocio.")
        col1, col2, col3, col4 = st.columns(4)
        ing = col1.number_input("Ingresos (S/.)", min_value=0.01, value=100000.0, step=1000.0)
        cos = col2.number_input("Costos (S/.)", min_value=0.0, value=40000.0, step=1000.0)
        gas = col3.number_input("Gastos operativos (S/.)", min_value=0.0, value=20000.0, step=1000.0)
        imp = col4.number_input("Impuestos (S/.)", min_value=0.0, value=10000.0, step=1000.0)
        if st.button("▶ Calcular"):
            try:
                resultado = calcular_margen_neto(ing, cos, gas, imp)
                resultado["función"] = funcion_sel
                st.session_state.historico.append(resultado)
            except ValueError as e:
                st.error(str(e))

    elif funcion_sel == "Ticket Promedio":
        st.markdown("Calcula el gasto promedio por cliente.")
        col1, col2 = st.columns(2)
        vt = col1.number_input("Ventas totales (S/.)", min_value=0.01, value=50000.0, step=500.0)
        nc = col2.number_input("Número de clientes", min_value=1, value=200, step=1)
        if st.button("▶ Calcular"):
            try:
                resultado = calcular_ticket_promedio(vt, int(nc))
                resultado["función"] = funcion_sel
                st.session_state.historico.append(resultado)
            except ValueError as e:
                st.error(str(e))

    elif funcion_sel == "Tasa de Crecimiento de Ventas":
        st.markdown("Compara las ventas de dos períodos y calcula el crecimiento.")
        col1, col2 = st.columns(2)
        va = col1.number_input("Ventas período anterior (S/.)", min_value=0.01, value=80000.0, step=1000.0)
        vb = col2.number_input("Ventas período actual (S/.)", min_value=0.0, value=95000.0, step=1000.0)
        if st.button("▶ Calcular"):
            try:
                resultado = calcular_tasa_crecimiento_ventas(va, vb)
                resultado["función"] = funcion_sel
                st.session_state.historico.append(resultado)
            except ValueError as e:
                st.error(str(e))

    elif funcion_sel == "ROI (Retorno sobre Inversión)":
        st.markdown("Mide el rendimiento obtenido sobre una inversión realizada.")
        col1, col2 = st.columns(2)
        gn  = col1.number_input("Ganancia neta (S/.)", min_value=0.0, value=30000.0, step=1000.0)
        inv = col2.number_input("Inversión (S/.)", min_value=0.01, value=100000.0, step=1000.0)
        if st.button("▶ Calcular"):
            try:
                resultado = calcular_roi(gn, inv)
                resultado["función"] = funcion_sel
                st.session_state.historico.append(resultado)
            except ValueError as e:
                st.error(str(e))

    elif funcion_sel == "Valor Futuro (Interés Compuesto)":
        st.markdown("Calcula cuánto valdrá un capital después de un período con interés compuesto.")
        col1, col2, col3, col4 = st.columns(4)
        mi   = col1.number_input("Monto inicial (S/.)", min_value=0.01, value=10000.0, step=500.0)
        tasa = col2.number_input("Tasa anual (%)", min_value=0.0, max_value=100.0, value=8.0, step=0.5)
        ani  = col3.number_input("Años", min_value=0.1, value=5.0, step=0.5)
        cap  = col4.number_input("Capitalizaciones/año", min_value=1, value=12, step=1)
        if st.button("▶ Calcular"):
            try:
                resultado = calcular_valor_futuro(mi, tasa, ani, int(cap))
                resultado["función"] = funcion_sel
                st.session_state.historico.append(resultado)
            except ValueError as e:
                st.error(str(e))

    # ── Mostrar resultado ──
    if resultado:
        st.markdown("---")
        st.subheader("✅ Resultado")
        col_res = st.columns(len(resultado) - 1)  # excluir "función"
        idx = 0
        for k, v in resultado.items():
            if k == "función":
                continue
            col_res[idx].metric(k.replace("_", " ").title(), v)
            idx += 1

    # ── Histórico ──
    if st.session_state.historico:
        st.markdown("---")
        st.subheader("📜 Histórico de resultados")
        df_hist = pd.DataFrame(st.session_state.historico)
        st.dataframe(df_hist, use_container_width=True)
        if st.button("🗑️ Limpiar histórico"):
            st.session_state.historico = []
            st.rerun()


# ══════════════════════════════════════════════
# EJERCICIO 4 – CRUD con clase InventarioProducto
# ══════════════════════════════════════════════
elif pagina == "🗂️ Ejercicio 4":
    st.title("🗂️ Ejercicio 4 – CRUD con Clase InventarioProducto")

    st.markdown("""
    **Descripción:** Gestión de inventario usando la clase `InventarioProducto` de la
    librería `libreria_clases_proyecto1.py`. Puedes **Crear**, **Leer**, **Actualizar**
    y **Eliminar** productos del inventario.
    """)
    st.markdown("---")

    # Inicializar inventario en session_state
    if "inventario" not in st.session_state:
        st.session_state.inventario = []   # lista de dicts con los datos de cada producto

    # ── Tabs para cada operación CRUD ──
    tab_crear, tab_leer, tab_actualizar, tab_eliminar = st.tabs([
        "➕ Crear", "👁️ Leer", "✏️ Actualizar", "🗑️ Eliminar"
    ])

    # ── CREAR ──
    with tab_crear:
        st.subheader("Registrar nuevo producto")
        col1, col2 = st.columns(2)
        with col1:
            n_nombre        = st.text_input("Nombre del producto", key="c_nombre")
            n_costo         = st.number_input("Costo unitario (S/.)", min_value=0.01, value=10.0, key="c_costo")
            n_precio        = st.number_input("Precio de venta (S/.)", min_value=0.01, value=20.0, key="c_precio")
        with col2:
            n_stock_actual  = st.number_input("Stock actual (unidades)", min_value=0, value=50, key="c_stock")
            n_stock_minimo  = st.number_input("Stock mínimo (unidades)", min_value=0, value=10, key="c_smin")

        if st.button("💾 Guardar producto"):
            if n_nombre.strip() == "":
                st.warning("El nombre del producto no puede estar vacío.")
            elif any(p["nombre"] == n_nombre.strip() for p in st.session_state.inventario):
                st.warning("Ya existe un producto con ese nombre.")
            else:
                try:
                    prod = InventarioProducto(
                        nombre          = n_nombre.strip(),
                        costo_unitario  = n_costo,
                        precio_unitario = n_precio,
                        stock_actual    = n_stock_actual,
                        stock_minimo    = n_stock_minimo
                    )
                    st.session_state.inventario.append({
                        "nombre":          prod.nombre,
                        "costo_unitario":  prod.costo_unitario,
                        "precio_unitario": prod.precio_unitario,
                        "stock_actual":    prod.stock_actual,
                        "stock_minimo":    prod.stock_minimo,
                    })
                    st.success(f"Producto '{n_nombre}' registrado correctamente.")
                except ValueError as e:
                    st.error(str(e))

    # ── LEER ──
    with tab_leer:
        st.subheader("Inventario actual")
        if st.session_state.inventario:
            filas = []
            for datos in st.session_state.inventario:
                prod = InventarioProducto(**datos)
                r = prod.resumen()
                r["reposición"] = "⚠️ Sí" if r["necesita_reposicion"] else "✅ No"
                del r["necesita_reposicion"]
                filas.append(r)
            df_inv = pd.DataFrame(filas)
            st.dataframe(df_inv, use_container_width=True)

            col1, col2 = st.columns(2)
            valor_total = sum(
                InventarioProducto(**d).valor_inventario()
                for d in st.session_state.inventario
            )
            col1.metric("Productos registrados", len(st.session_state.inventario))
            col2.metric("Valor total inventario", f"S/. {valor_total:,.2f}")
        else:
            st.info("No hay productos registrados. Ve a la pestaña Crear.")

    # ── ACTUALIZAR ──
    with tab_actualizar:
        st.subheader("Actualizar producto existente")
        if st.session_state.inventario:
            nombres = [p["nombre"] for p in st.session_state.inventario]
            sel = st.selectbox("Selecciona el producto a actualizar", nombres, key="u_sel")
            idx = nombres.index(sel)
            datos_actuales = st.session_state.inventario[idx]

            col1, col2 = st.columns(2)
            with col1:
                u_costo  = col1.number_input("Costo unitario (S/.)", value=datos_actuales["costo_unitario"],  min_value=0.01, key="u_costo")
                u_precio = col1.number_input("Precio de venta (S/.)", value=datos_actuales["precio_unitario"], min_value=0.01, key="u_precio")
            with col2:
                u_stock  = col2.number_input("Stock actual", value=datos_actuales["stock_actual"],  min_value=0, key="u_stock")
                u_smin   = col2.number_input("Stock mínimo", value=datos_actuales["stock_minimo"],  min_value=0, key="u_smin")

            if st.button("💾 Guardar cambios"):
                try:
                    # Validar con la clase antes de guardar
                    InventarioProducto(sel, u_costo, u_precio, u_stock, u_smin)
                    st.session_state.inventario[idx] = {
                        "nombre":          sel,
                        "costo_unitario":  u_costo,
                        "precio_unitario": u_precio,
                        "stock_actual":    u_stock,
                        "stock_minimo":    u_smin
                    }
                    st.success(f"Producto '{sel}' actualizado correctamente.")
                except ValueError as e:
                    st.error(str(e))
        else:
            st.info("No hay productos registrados. Ve a la pestaña Crear.")

    # ── ELIMINAR ──
    with tab_eliminar:
        st.subheader("Eliminar producto")
        if st.session_state.inventario:
            nombres = [p["nombre"] for p in st.session_state.inventario]
            sel_del = st.selectbox("Selecciona el producto a eliminar", nombres, key="d_sel")
            st.warning(f"¿Estás segura de que deseas eliminar **{sel_del}**?")
            if st.button("🗑️ Confirmar eliminación"):
                st.session_state.inventario = [
                    p for p in st.session_state.inventario if p["nombre"] != sel_del
                ]
                st.success(f"Producto '{sel_del}' eliminado.")
                st.rerun()
        else:
            st.info("No hay productos registrados. Ve a la pestaña Crear.")
