import flet as ft
import asyncio
from src.database import verificar_bd
from src.config import APP_TITLE, get_theme, log

# vistas
from src.views.dashboard_view import dashboard_view
from src.views.ingresos_view import ingresos_view
from src.views.gastos_view import gastos_view
from src.views.deudas_view import deudas_view
from src.views.ahorros_view import ahorros_view
from src.views.metas_view import metas_view

def main(page: ft.Page):

    verificar_bd()

    page.title = APP_TITLE
    page.theme = get_theme()
    page.window.icon = "icon.png"

    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO

    log("Iniciando aplicación Finanzas Modular...")

    # CONTENEDOR DONDE CAMBIAN LAS VISTAS
    contenido = ft.Column(expand=True)

    # ---------- SISTEMA RUTAS -------
    def route_change(route):

        contenido.controls.clear()

        if page.route == "/dashboard":
            contenido.controls.append(dashboard_view(page))

        elif page.route == "/ingresos":
            contenido.controls.append(ingresos_view(page))

        elif page.route == "/gastos":
            contenido.controls.append(gastos_view(page))

        elif page.route == "/deudas":
            contenido.controls.append(deudas_view(page))

        elif page.route == "/ahorros":
            contenido.controls.append(ahorros_view(page))

        elif page.route == "/metas":
            contenido.controls.append(metas_view(page))

        page.update()

    page.on_route_change = route_change

    # -------- SPLASH SCREEN ----------
    page.splash = ft.Container(
        bgcolor="black",
        alignment=ft.alignment.center,
        content=ft.Image("splash.png", width=260, height=260)
    )

    page.add(contenido)

    async def cargar_dashboard():
        await asyncio.sleep(1.6)
        page.splash = None
        page.go("/dashboard")
        page.update()

    page.run_task(cargar_dashboard)

    log("Aplicación iniciada correctamente.")


if __name__ == "__main__":
    ft.app(target=main, assets_dir="src/assets")
