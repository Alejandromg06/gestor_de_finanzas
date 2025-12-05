import flet as ft
from src.controllers.ingreso_controller import IngresoController
from src.controllers.gasto_controller import GastoController
from src.controllers.deuda_controller import DeudaController
from src.controllers.ahorro_controller import AhorroController


# ============================================
# OBTENER DATOS

def obtener_datos():
    try:
        ingresos = IngresoController.listar()
        gastos = GastoController.listar()
        deudas = DeudaController.listar()
        ahorros = AhorroController.listar()
    except:
        ingresos = [{"monto": 7000}]
        gastos = [{"monto": 2400}]
        deudas = [{"monto_total": 2000, "monto_pagado": 500}]
        ahorros = [{"monto_actual": 900, "monto_meta": 6000}]

    total_ingresos = sum(i.get("monto", 0) for i in ingresos)
    total_gastos = sum(g.get("monto", 0) for g in gastos)
    total_deuda = sum(d.get("monto_total", 0) - d.get("monto_pagado", 0) for d in deudas)

    ahorro_actual = sum(a.get("monto_actual", 0) for a in ahorros)
    total_meta = sum(a.get("monto_meta", 0) for a in ahorros) or 1

    progreso_total = ahorro_actual / total_meta
    saldo_final = total_ingresos - total_gastos - total_deuda

    return {
        "total_ingresos": total_ingresos,
        "total_gastos": total_gastos,
        "total_deuda": total_deuda,
        "ahorro_actual": ahorro_actual,
        "total_meta": total_meta,
        "progreso_total": progreso_total,
        "saldo_final": saldo_final,
    }


# ============================================
# TARJETAS VISUALES

def tarjeta_principal(saldo_final):
    return ft.Container(
        height=180,
        border_radius=25,
        padding=30,
        gradient=ft.LinearGradient(
            colors=["#7F00FF", "#4A00E0"],
            begin=ft.alignment.top_left,
            end=ft.alignment.bottom_right,
        ),
        content=ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                ft.Text("Saldo Disponible", size=22, color="white70"),
                ft.Text(f"${saldo_final:,.2f}", size=48, weight="bold", color="white"),
            ],
        ),
    )


def tarjeta_indicador(nombre, valor, icono, color1, color2):
    return ft.Container(
        padding=20,
        height=140,
        border_radius=20,
        gradient=ft.LinearGradient(colors=[color1, color2]),
        content=ft.Column(
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(nombre, color="white"),
                        ft.Icon(icono, color="white"),
                    ],
                ),
                ft.Text(f"${valor:,.2f}", size=28, weight="bold", color="white"),
            ]
        ),
    )


def tarjeta_ahorro(ahorro_actual, total_meta, progreso):
    porcentaje = progreso * 100
    return ft.Container(
        bgcolor="white",
        padding=25,
        border_radius=20,
        content=ft.Column(
            controls=[
                ft.Text("Meta de Ahorro", size=22, weight="bold", color="#4A00E0"),
                ft.Text(f"{porcentaje:.1f}% completado", size=16),
                ft.ProgressBar(value=progreso, color="#4A00E0", height=10),
                ft.Text(f"${ahorro_actual:,.2f} / ${total_meta:,.2f}", size=16),
            ]
        ),
    )


def grafico_linea(total_ing, total_gas):
    return ft.LineChart(
        data_series=[
            ft.LineChartData(
                data_points=[
                    ft.LineChartDataPoint(0, total_ing),
                    ft.LineChartDataPoint(1, total_gas),
                ],
                curved=True,
                stroke_width=4,
                color="#4A00E0",
            )
        ],
        min_y=0,
        max_y=max(total_ing, total_gas) * 1.3,
        border=ft.border.all(1, "#E0E0E0"),
        height=220,
    )


# ============================================
# DASHBOARD


def dashboard_view(page: ft.Page):

    datos = obtener_datos()

    def cambiar(vista):
        page.session.set("vista_actual", vista)
        page.update()
        page.go("/" + vista)

    # -------- SIDEBAR --------
    sidebar = ft.Container(
        width=230,
        bgcolor="#4A00E0",
        padding=20,
        content=ft.Column(
            spacing=25,
            controls=[
                ft.Text("Finanzas", size=26, color="white", weight="bold"),
                ft.Divider(color="white24"),
                ft.TextButton("Dashboard", on_click=lambda e: cambiar("dashboard"), style=ft.ButtonStyle(color="white")),
                ft.TextButton("Ingresos", on_click=lambda e: cambiar("ingresos"), style=ft.ButtonStyle(color="white")),
                ft.TextButton("Gastos", on_click=lambda e: cambiar("gastos"), style=ft.ButtonStyle(color="white")),
                ft.TextButton("Deudas", on_click=lambda e: cambiar("deudas"), style=ft.ButtonStyle(color="white")),
                ft.TextButton("Ahorros", on_click=lambda e: cambiar("ahorros"), style=ft.ButtonStyle(color="white")),
                ft.TextButton("Metas", on_click=lambda e: cambiar("metas"), style=ft.ButtonStyle(color="white")),
            ],
        ),
    )

    # -------- CONTENIDO PRINCIPAL --------
    contenido = ft.Container(
        padding=30,
        expand=True,
        content=ft.Column(
            spacing=30,
            controls=[
                tarjeta_principal(datos["saldo_final"]),
                ft.ResponsiveRow(
                    spacing=20,
                    controls=[
                        ft.Container(
                            tarjeta_indicador(
                                "Ingresos",
                                datos["total_ingresos"],
                                ft.Icons.WALLET,
                                "#00C6FF",
                                "#0072FF",
                            ),
                            col={"xs": 12, "md": 4},
                        ),
                        ft.Container(
                            tarjeta_indicador(
                                "Gastos",
                                datos["total_gastos"],
                                ft.Icons.SHOPPING_CART,
                                "#FF512F",
                                "#DD2476",
                            ),
                            col={"xs": 12, "md": 4},
                        ),
                        ft.Container(
                            tarjeta_indicador(
                                "Deudas",
                                datos["total_deuda"],
                                ft.Icons.WARNING,
                                "#F7971E",
                                "#FFD200",
                            ),
                            col={"xs": 12, "md": 4},
                        ),
                    ],
                ),
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Container(
                            tarjeta_ahorro(
                                datos["ahorro_actual"],
                                datos["total_meta"],
                                datos["progreso_total"],
                            ),
                            width=450,
                        ),
                        ft.Container(
                            padding=20,
                            bgcolor="white",
                            border_radius=20,
                            content=ft.Column(
                                controls=[
                                    ft.Text("Flujo Financiero", size=20, weight="bold"),
                                    grafico_linea(
                                        datos["total_ingresos"],
                                        datos["total_gastos"],
                                    ),
                                ]
                            ),
                            width=500,
                        ),
                    ],
                ),
            ],
        ),
    )

    return ft.Row([sidebar, contenido])
