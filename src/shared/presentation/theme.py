"""Paleta y configuración visual de CAOS 3.0."""

from __future__ import annotations

import flet as ft

# ------------------------------------------------------------------ paleta
# Tema pastel: fondos lavanda/crema, superficies claras y acentos profundos
# para conservar contraste y legibilidad.
# Tema Oscuro + Pasteles (CAOS)
COLOR_FONDO = "#141418"  # Fondo principal carbón suave
COLOR_SUPERFICIE = "#1E1E26"  # Tarjetas y barras principales
COLOR_SUPERFICIE_ALT = "#262530"  # Carril del slider, selects o cajas secundarias
COLOR_BORDE = "#3A354A"  # Bordes sutiles con toque lila

COLOR_ACENTO = "#C4B5FD"  # Lila pastel (botones, íconos activos, círculo del slider)
COLOR_ACENTO_SUAVE = "#2E2742"  # Fondo pastel oscuro para pills/etiquetas moradas
COLOR_ACENTO_2 = "#6EE7B7"  # Menta pastel para acentos secundarios

COLOR_TEXTO = "#F4F2FA"  # Texto principal claro (fácil de leer)
COLOR_TEXTO_SUAVE = "#A59EB8"  # Texto secundario / subtítulos
COLOR_TEXTO_TARJETA =  "#1E1B2E"
COLOR_PELIGRO = "#FDA4AF"  # Rosa/coral pastel para borrar o alertas
COLOR_EXITO = "#6EE7B7"  # Verde menta pastel para progreso/completado
COLOR_EXITO_SUAVE = "#1B382E"  # Fondo suave oscuro para estados de éxito


def configurar_pagina(page: ft.Page) -> None:
    """Aplica el tema pastel, la tipografía de marca y tamaños multiplataforma."""
    page.title = "CAOS 3.0"
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = COLOR_FONDO
    page.padding = 0
    page.spacing = 0
    page.fonts = {
        "Orbitron": "assets/fonts/Orbitron/static/Orbitron-Bold.ttf",
        "Space Grotesk": "assets/fonts/Space_Grotesk/static/SpaceGrotesk-Regular.ttf",
        "JetBrains Mono": "assets/fonts/JetBrainsMono/static/JetBrainsMono-Regular.ttf",
    }
    page.theme = ft.Theme(
        font_family="Space Grotesk",
        color_scheme_seed=COLOR_ACENTO,
    )

    # En escritorio abre una ventana cómoda; en móvil Flet ignora estos valores.
    # Tamaño de escritorio cómodo que cabe en pantallas pequeñas (1280x720).
    page.window.width = 460
    page.window.height = 620
    page.window.min_width = 340
    page.window.min_height = 520
    page.window.maximized = False
    page.window.bgcolor = COLOR_FONDO
