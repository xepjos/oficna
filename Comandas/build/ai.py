import flet as ft
import sqlite3

secciones = {
    "Usuarios": {
        "icon": "PEOPLE",
        "tabla": "usuarios",
        "componentes": [
            {
                "tipo": "form",
                "inputs": [
                    {"label": "Nombre", "campo": "nombre", "tipo": "text"},
                    {"label": "Edad", "campo": "edad", "tipo": "number"},
                    {"label": "Activo", "campo": "activo", "tipo": "checkbox"}
                ]
            },
            {
                "tipo": "datatable"
            }
        ]
    },
}

def inicializar_db():
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            edad INTEGER,
            activo BOOLEAN
        )
    """)
    conn.commit()
    conn.close()

def insertar_usuario(data):
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuarios (nombre, edad, activo) VALUES (?, ?, ?)", (
        data["nombre"],
        int(data["edad"]) if data["edad"] else None,
        int(data["activo"])
    ))
    conn.commit()
    conn.close()

def obtener_usuarios():
    conn = sqlite3.connect("app.db")
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, edad, activo FROM usuarios")
    rows = cursor.fetchall()
    conn.close()
    return rows

def generar_contenido(nombre, config, page):
    form_data = {}
    controls = [ft.Text(f"Sección: {nombre}", size=20, weight="bold")]

    for comp in config["componentes"]:
        if comp["tipo"] == "form":
            inputs = []
            for campo in comp["inputs"]:
                if campo["tipo"] == "text" or campo["tipo"] == "number":
                    tf = ft.TextField(label=campo["label"])
                    inputs.append(tf)
                    form_data[campo["campo"]] = tf
                elif campo["tipo"] == "checkbox":
                    cb = ft.Checkbox(label=campo["label"])
                    inputs.append(cb)
                    form_data[campo["campo"]] = cb

            def guardar(e):
                datos = {k: v.value for k, v in form_data.items()}
                insertar_usuario(datos)
                actualizar_tabla()

            inputs.append(ft.ElevatedButton("Agregar", icon=ft.Icons.SAVE, on_click=guardar))
            controls.extend(inputs)

        elif comp["tipo"] == "datatable":
            tabla = ft.DataTable(
                columns=[
                    ft.DataColumn(ft.Text("ID")),
                    ft.DataColumn(ft.Text("Nombre")),
                    ft.DataColumn(ft.Text("Edad")),
                    ft.DataColumn(ft.Text("Activo"))
                ],
                rows=[]
            )

            def actualizar_tabla():
                tabla.rows.clear()
                for fila in obtener_usuarios():
                    tabla.rows.append(ft.DataRow(
                        cells=[
                            ft.DataCell(ft.Text(str(fila[0]))),
                            ft.DataCell(ft.Text(fila[1])),
                            ft.DataCell(ft.Text(str(fila[2]))),
                            ft.DataCell(ft.Text("Sí" if fila[3] else "No"))
                        ]
                    ))
                page.update()

            actualizar_tabla()
            controls.append(tabla)

    return ft.Column(controls=controls)

def main(page: ft.Page):
    inicializar_db()
    page.title = "UI Dinámico con Flet + SQLite"
    nombres = list(secciones.keys())

    def cambiar_vista(index):
        page.views.clear()
        contenido = generar_contenido(nombres[index], secciones[nombres[index]], page)

        rail = ft.NavigationRail(
            label_type=ft.NavigationRailLabelType.NONE,
            min_width=30,
            min_extended_width=60,
            group_alignment=-1.0,
            extended=False,
            selected_index=index,
            on_change=lambda e: cambiar_vista(e.control.selected_index),
            expand= True,
            destinations=[
                ft.NavigationRailDestination(
                    icon=secciones[nombre]["icon"],
                    label_content=ft.Container(
                        content=ft.Text(nombre),
                        width=100,
                        padding=ft.padding.only(left=10)
                    )
                ) for nombre in nombres
            ],
        )

        layout = ft.Row(
            controls=[
                rail,
                ft.VerticalDivider(width=1),
                ft.Column(
                    controls=contenido.controls,
                    expand=True,
                )
            ],
            expand=True,
        )

        page.views.append(ft.View(f"/{nombres[index].lower()}", controls=[layout]))
        page.update()

    cambiar_vista(0)

ft.app(target=main)