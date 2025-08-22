import flet as ft
import sqlite3

def conectar_db(nombre_db="plantilla.db"):
    conexion = sqlite3.connect(nombre_db, check_same_thread=False)
    cursor = conexion.cursor()
    return conexion, cursor

conexion, cursor = conectar_db()

def crear_tablas(diccionario):
    for nombre, detalles in diccionario.items():
        tabla = detalles["tabla"]
        columnas = detalles["columnas"]
        columnas_sql = ", ".join([f"{col} {props[0]}" for col, props in columnas.items()])
        sql = f"CREATE TABLE IF NOT EXISTS {tabla} ({columnas_sql})"
        
        cursor.execute(sql)

    conexion.commit()

grid_config = {
    "runs_count": 5,
    "max_extent": 150,
    "child_aspect_ratio": 1.0,
    "padding": 10,
    "auto_scroll": True,
    "expand": 1,
}

gridviews = {
    "Comandas":{
        "tabla": "Mesas",
        "columnas": {
            "texto": "Texto",
            "subtexto": "Subtexto",
            "fondo": "Fondo",
            "imagen": "Imagen",
        },
        "especificaciones": dict(grid_config),
        "fab": None
    }
}



def main(page: ft.Page):
    page.title = "Diccionario de GridViews"
    page.theme_mode = ft.ThemeMode.DARK
    page.scroll = "auto"

    # Diccionario de configuraciones para cada GridView
    grid_config = {
        "Galería": {
            "columnas": 3,
            "contenido": [
                {"texto": "Imagen 1", "subtexto": "Descripción", "imagen": "https://picsum.photos/150?1", "fondo": "#FFDDDD"},
                {"texto": "Imagen 2", "subtexto": "Otra cosa", "imagen": "https://picsum.photos/150?2", "fondo": "#DDFFDD"},
                {"texto": "Imagen 3", "subtexto": "Más info", "imagen": "https://picsum.photos/150?3", "fondo": "#DDDDFF"},
            ]
        },
        "Productos": {
            "columnas": 2,
            "contenido": [
                {"texto": "Café", "subtexto": "Tostado", "imagen": "https://picsum.photos/150?4", "fondo": "#FFF0E0"},
                {"texto": "Té", "subtexto": "Verde", "imagen": "https://picsum.photos/150?5", "fondo": "#E0FFF0"},
            ]
        }
    }

    for nombre, config in grid_config.items():
        page.controls.append(ft.Text(nombre, size=20, weight="bold"))
        grid = ft.GridView(
            runs_count=config["columnas"],
            max_extent=200,
            child_aspect_ratio=1.0,
            spacing=10,
            run_spacing=10,
            expand=False
        )
        for item in config["contenido"]:
            grid.controls.append(
                ft.Container(
                    bgcolor=item["fondo"],
                    padding=10,
                    border_radius=10,
                    content=ft.Column([
                        ft.Image(src=item["imagen"], width=100, height=100),
                        ft.Text(item["texto"], weight="bold"),
                        ft.Text(item["subtexto"], size=12, italic=True)
                    ])
                )
            )
        page.controls.append(grid)

    page.update()

ft.app(target=main)