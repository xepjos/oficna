import flet as ft
import sqlite3

contenido = ft.Stack(
    controls=[
        ft.Text("Bienvenido al Rey de Copas", size=24, weight="bold"),
    ]
)

secciones = {
    "Inicio": {
        "icon": ft.Icons.HOME,
        "contenido": contenido
    },
}

def main(page: ft.Page):
    page.title = "Rey de Copas"

    rail = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.NONE,
        min_width=30,
        min_extended_width=60,
        group_alignment=-1.0,
        extended=False
    )

    for nombre, seccion in secciones.items():
        rail.destinations.append(
            ft.NavigationRailDestination(
                icon=seccion["icon"],
                label_content=ft.Container(
                    content=ft.Text(value=nombre, size=14),
                    width=100,
                    padding=ft.padding.only(left=10)
                )
            )
        )

    encabezado_texto = ft.Text(
        value=rail.destinations[rail.selected_index].label_content.content.value,
        size=20,
        weight=ft.FontWeight.BOLD
    )

    def toggle_rail(e):
        rail.extended = not rail.extended
        page.update()

    encabezado = ft.Container(
        content=ft.Row(
            controls=[
                ft.IconButton(icon=ft.Icons.MENU, on_click=toggle_rail),
                encabezado_texto
            ]
        )
    )

    layout_rail = ft.Row(
        controls=[rail, ft.VerticalDivider(width=1), ft.Text("Contenido dinámico aquí")],
        expand=True
    )

    layout = ft.Column(
        controls=[encabezado, ft.Divider(height=1), layout_rail],
        expand=True
    )

    page.add(layout)

ft.app(target=main)