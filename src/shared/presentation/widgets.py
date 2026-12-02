"""Utilidades de presentación reutilizables."""

from __future__ import annotations

from datetime import date, datetime

import flet as ft

from src.domains.tareas.models.value_objects import Prioridad
from src.shared.presentation.theme import (
    COLOR_ACENTO,
    COLOR_ACENTO_2,
    COLOR_BORDE,
    COLOR_EXITO,
    COLOR_EXITO_SUAVE,
    COLOR_PELIGRO,
    COLOR_SUPERFICIE,
    COLOR_SUPERFICIE_ALT,
    COLOR_TEXTO,
    COLOR_TEXTO_SUAVE,
)

MESES = (
    "enero",
    "febrero",
    "marzo",
    "abril",
    "mayo",
    "junio",
    "julio",
    "agosto",
    "septiembre",
    "octubre",
    "noviembre",
    "diciembre",
)
DIAS = (
    "lunes",
    "martes",
    "miércoles",
    "jueves",
    "viernes",
    "sábado",
    "domingo",
)

COLORES_PRIORIDAD = {
    Prioridad.IMPORTANTE_URGENTE: "#C3445C",
    Prioridad.IMPORTANTE_NO_URGENTE: "#A77900",
    Prioridad.NO_IMPORTANTE_URGENTE: "#2477A8",
    Prioridad.NO_IMPORTANTE_NO_URGENTE: "#5E6572",
}

# Cada prioridad tiene su propio fondo pastel, borde y resplandor. El color de
# borde es más saturado que el fondo para que el glow se lea sobre el tema claro.
COLORES_FONDO_PRIORIDAD = {
    Prioridad.IMPORTANTE_URGENTE: "#FFD1D8",
    Prioridad.IMPORTANTE_NO_URGENTE: "#FFF2B8",
    Prioridad.NO_IMPORTANTE_URGENTE: "#CFEAFF",
    Prioridad.NO_IMPORTANTE_NO_URGENTE: "#E9EAEE",
}
COLORES_BORDE_PRIORIDAD = {
    Prioridad.IMPORTANTE_URGENTE: "#F29AAC",
    Prioridad.IMPORTANTE_NO_URGENTE: "#E5C45C",
    Prioridad.NO_IMPORTANTE_URGENTE: "#82C7EF",
    Prioridad.NO_IMPORTANTE_NO_URGENTE: "#BFC3CD",
}
COLORES_RESPLANDOR_PRIORIDAD = {
    Prioridad.IMPORTANTE_URGENTE: "#F49AB0",
    Prioridad.IMPORTANTE_NO_URGENTE: "#EFD16A",
    Prioridad.NO_IMPORTANTE_URGENTE: "#83CBF3",
    Prioridad.NO_IMPORTANTE_NO_URGENTE: "#C5C9D4",
}


def estilo_tarjeta_prioridad(prioridad: Prioridad) -> tuple[str, str, str]:
    """Devuelve ``(fondo, borde, resplandor)`` para la tarjeta de una tarea."""
    return (
        COLORES_FONDO_PRIORIDAD[prioridad],
        COLORES_BORDE_PRIORIDAD[prioridad],
        COLORES_RESPLANDOR_PRIORIDAD[prioridad],
    )


def fecha_larga(dia: date | None = None) -> str:
    dia = dia or date.today()
    return f"{DIAS[dia.weekday()]}, {dia.day} de {MESES[dia.month - 1]}"


def fecha_corta(dia: date) -> str:
    return f"{dia.day:02d}/{dia.month:02d}/{dia.year}"


def hace_cuanto(momento: datetime) -> str:
    delta = datetime.now(momento.tzinfo) - momento
    segundos = int(delta.total_seconds())
    if segundos < 60:
        return "ahora"
    if segundos < 3600:
        return f"hace {segundos // 60} min"
    if segundos < 86400:
        return f"hace {segundos // 3600} h"
    return f"hace {segundos // 86400} d"


def avisar(page: ft.Page, mensaje: str, *, error: bool = False) -> None:
    page.show_dialog(
        ft.SnackBar(
            content=ft.Text(
                mensaje,
                color=ft.Colors.WHITE if error else COLOR_TEXTO,
                weight=ft.FontWeight.W_600,
            ),
            bgcolor=COLOR_PELIGRO if error else COLOR_SUPERFICIE_ALT,
            duration=2600,
        )
    )


def encabezado(
    titulo: str, subtitulo: str, acciones: list[ft.Control] | None = None
) -> ft.Row:
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Column(
                spacing=2,
                expand=True,
                controls=[
                    ft.Text(
                        titulo, size=26, weight=ft.FontWeight.W_800, color=COLOR_TEXTO
                    ),
                    ft.Text(subtitulo, size=12.5, color=COLOR_TEXTO_SUAVE),
                ],
            ),
            ft.Row(spacing=2, controls=acciones or []),
        ],
    )


def pill_prioridad(prioridad: Prioridad) -> ft.Container:
    color = COLORES_PRIORIDAD[prioridad]
    return ft.Container(
        bgcolor=ft.Colors.with_opacity(0.16, color),
        border=ft.Border.all(1, ft.Colors.with_opacity(0.35, color)),
        border_radius=20,
        padding=ft.Padding.symmetric(horizontal=9, vertical=3),
        tooltip=f"{prioridad.codigo} · {prioridad.etiqueta} ({prioridad.descripcion})",
        content=ft.Text(
            f"{prioridad.codigo} · {prioridad.descripcion}",
            size=10.5,
            weight=ft.FontWeight.W_800,
            font_family="JetBrains Mono",
            color=color,
        ),
    )


def chip(
    texto: str, *, icono: ft.IconData | None = None, color: str = COLOR_ACENTO
) -> ft.Container:
    controles: list[ft.Control] = []
    if icono:
        controles.append(ft.Icon(icono, size=12, color=color))
    controles.append(ft.Text(texto, size=11, color=color, weight=ft.FontWeight.W_500, font_family="JetBrains Mono"))
    return ft.Container(
        bgcolor=ft.Colors.with_opacity(0.12, color),
        border_radius=20,
        padding=ft.Padding.symmetric(horizontal=8, vertical=3),
        content=ft.Row(controls=controles, spacing=4, tight=True),
    )


def estado_vacio(icono: ft.IconData, titulo: str, subtitulo: str) -> ft.Container:
    return ft.Container(
        padding=ft.Padding.symmetric(vertical=44, horizontal=20),
        alignment=ft.Alignment.CENTER,
        content=ft.Column(
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=8,
            controls=[
                ft.Icon(
                    icono, size=44, color=ft.Colors.with_opacity(0.35, COLOR_ACENTO_2)
                ),
                ft.Text(titulo, size=16, weight=ft.FontWeight.W_600, color=COLOR_TEXTO),
                ft.Text(
                    subtitulo,
                    size=12.5,
                    color=COLOR_TEXTO_SUAVE,
                    text_align=ft.TextAlign.CENTER,
                ),
            ],
        ),
    )


def tarjeta(
    contenido: ft.Control,
    *,
    padding: int = 14,
    fondo: str = COLOR_SUPERFICIE,
    borde: str = COLOR_BORDE,
    resplandor: str | None = None,
) -> ft.Container:
    """Tarjeta base con sombra suave; con ``resplandor`` brilla en su color."""
    if resplandor:
        sombra = [
            ft.BoxShadow(
                blur_radius=22,
                spread_radius=2,
                color=ft.Colors.with_opacity(0.34, resplandor),
                offset=(0, 5),
            ),
            ft.BoxShadow(
                blur_radius=7,
                spread_radius=0,
                color=ft.Colors.with_opacity(0.22, resplandor),
                offset=(0, 2),
            ),
        ]
        grosor = 1.4
    else:
        sombra = [
            ft.BoxShadow(
                blur_radius=14,
                spread_radius=0,
                color=ft.Colors.with_opacity(0.08, COLOR_TEXTO),
                offset=(0, 4),
            )
        ]
        grosor = 1

    return ft.Container(
        bgcolor=fondo,
        border_radius=18,
        padding=padding,
        border=ft.Border.all(grosor, borde),
        shadow=sombra,
        content=contenido,
    )


class DeslizarCompletar(ft.Container):
    """Barra que se desliza para completar una tarea.

    El ancho real se mide con ``on_size_change``; el pulsador se limita a ese
    ancho. Si se suelta pasando el 80 % del recorrido, se ejecuta
    ``on_complete``. Cuando la tarea ya está completada, el pulsador arranca a
    la derecha y hay que deslizarlo al extremo izquierdo para reabrirla.
    """

    ALTO = 48
    PADDING = 5
    UMBRAL = 0.8

    def __init__(
        self,
        *,
        completada: bool = False,
        texto: str = "Desliza para completar",
        on_complete=None,
        on_reabrir=None,
    ) -> None:
        super().__init__()
        self._completada = completada
        self._texto = texto
        self._on_complete = on_complete
        self._on_reabrir = on_reabrir
        self._ancho = 0
        self._max_desplazamiento = 0
        self._tamano_control = self.ALTO - self.PADDING * 2

        self._label = ft.Text(
            texto,
            size=11.5,
            weight=ft.FontWeight.W_600,
            color=COLOR_TEXTO_SUAVE,
            max_lines=1,
            overflow=ft.TextOverflow.ELLIPSIS,
        )
        self._icono = ft.Icon(
            ft.Icons.CHEVRON_RIGHT, size=18, color=ft.Colors.WHITE
        )
        self._boton = ft.Container(
            width=self._tamano_control,
            height=self._tamano_control,
            border_radius=self._tamano_control / 2,
            bgcolor=COLOR_ACENTO,
            alignment=ft.Alignment.CENTER,
            content=self._icono,
        )
        self._control = ft.GestureDetector(
            left=self.PADDING,
            top=self.PADDING,
            on_horizontal_drag_update=self._al_arrastrar,
            on_horizontal_drag_end=self._al_soltar,
            content=self._boton,
        )

        self.expand = True
        self.height = self.ALTO
        self.border_radius = self.ALTO / 2
        self.clip_behavior = ft.ClipBehavior.ANTI_ALIAS
        self.animate = ft.Animation(250, ft.AnimationCurve.EASE_OUT)
        self.on_size_change = self._al_cambiar_tamano
        self.content = ft.Stack(
            controls=[
                ft.Container(
                    left=0,
                    right=0,
                    top=0,
                    bottom=0,
                    padding=ft.Padding.only(left=42, right=10),
                    alignment=ft.Alignment.CENTER,
                    content=self._label,
                ),
                self._control,
            ]
        )
        self._aplicar_estado(completada)

    def _aplicar_estado(self, completada: bool) -> None:
        self._completada = completada
        if completada:
            self.bgcolor = COLOR_EXITO_SUAVE
            self.border = ft.Border.all(
                1, ft.Colors.with_opacity(0.45, COLOR_EXITO)
            )
            self.tooltip = "Desliza el pulsador a la izquierda para reabrir"
            self._label.value = "Completada · desliza para reabrir"
            self._label.color = COLOR_EXITO
            self._label.opacity = 1.0
            self._icono.icon = ft.Icons.CHECK
            self._boton.bgcolor = COLOR_EXITO
            self._control.left = self.PADDING + self._max_desplazamiento
        else:
            self.bgcolor = COLOR_SUPERFICIE_ALT
            self.border = ft.Border.all(1, COLOR_BORDE)
            self.tooltip = "Desliza el botón hasta el final"
            self._label.value = self._texto
            self._label.color = COLOR_TEXTO_SUAVE
            self._label.opacity = 1.0
            self._icono.icon = ft.Icons.CHEVRON_RIGHT
            self._boton.bgcolor = COLOR_ACENTO
            self._control.left = self.PADDING

    def _al_cambiar_tamano(self, e: ft.LayoutSizeChangeEvent) -> None:
        ancho = float(e.width or 0)
        if ancho <= 0:
            return
        maximo = max(0.0, ancho - self._tamano_control - self.PADDING * 2)
        if self._completada:
            destino = self.PADDING + maximo
        else:
            destino = min(self._control.left, self.PADDING + maximo)
        cambio = maximo != self._max_desplazamiento or destino != self._control.left
        self._ancho = ancho
        self._max_desplazamiento = maximo
        self._control.left = destino
        if cambio:
            try:
                self.update()
            except Exception:  # pragma: no cover - el control puede no estar montado
                pass

    def _al_arrastrar(self, e: ft.DragUpdateEvent) -> None:
        if self._max_desplazamiento <= 0:
            return
        delta = e.local_delta.x if e.local_delta is not None else 0
        nueva_x = self._control.left + delta
        nueva_x = max(
            self.PADDING,
            min(nueva_x, self.PADDING + self._max_desplazamiento),
        )
        self._control.left = nueva_x
        progreso = (nueva_x - self.PADDING) / self._max_desplazamiento
        if self._completada:
            self._label.opacity = min(1.0, progreso * 1.5)
        else:
            self._label.opacity = max(0.0, 1.0 - progreso * 1.5)
        self.update()

    def _al_soltar(self, _e: ft.DragEndEvent) -> None:
        if self._max_desplazamiento <= 0:
            return
        progreso = (
            self._control.left - self.PADDING
        ) / self._max_desplazamiento
        if self._completada:
            if progreso <= 1 - self.UMBRAL:
                self._aplicar_estado(False)
                self.update()
                if self._on_reabrir:
                    self._on_reabrir()
            else:
                self._control.left = self.PADDING + self._max_desplazamiento
                self._label.opacity = 1.0
                self.update()
        elif progreso >= self.UMBRAL:
            self._aplicar_estado(True)
            self.update()
            if self._on_complete:
                self._on_complete()
        else:
            self._control.left = self.PADDING
            self._label.opacity = 1.0
            self.update()


def campo_texto(
    *,
    etiqueta: str,
    valor: str = "",
    pista: str | None = None,
    multilinea: bool = False,
    lineas: int = 1,
    on_change=None,
    on_submit=None,
    es_nota: bool = False,
) -> ft.TextField:
    return ft.TextField(
        label=etiqueta,
        value=valor,
        hint_text=pista,
        multiline=multilinea,
        min_lines=lineas if multilinea else 1,
        max_lines=max(lineas, 4) if multilinea else 1,
        filled=True,
        bgcolor=COLOR_SUPERFICIE_ALT,
        border={
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(
                border_radius=12,
                side=ft.BorderSide(width=1, color="transparent"),
            ),
            ft.ControlState.FOCUSED: ft.OutlineInputBorder(
                border_radius=12,
                side=ft.BorderSide(width=1, color=COLOR_ACENTO),
            ),
        },
        color=COLOR_TEXTO,
        label_style=ft.TextStyle(color=COLOR_TEXTO_SUAVE, size=12),
        on_change=on_change,
        on_submit=on_submit,
        expand=es_nota
    )


def selector(
    *,
    etiqueta: str,
    opciones: list[tuple[str, str]],
    valor: str | None = None,
    on_change=None,
) -> ft.Dropdown:
    return ft.Dropdown(
        label=etiqueta,
        value=valor,
        options=[ft.DropdownOption(key=k, text=v) for k, v in opciones],
        filled=True,
        bgcolor=COLOR_SUPERFICIE_ALT,
        border={
            ft.ControlState.DEFAULT: ft.OutlineInputBorder(
                border_radius=12,
                side=ft.BorderSide(width=1, color="transparent"),
            ),
            ft.ControlState.FOCUSED: ft.OutlineInputBorder(
                border_radius=12,
                side=ft.BorderSide(width=1, color=COLOR_ACENTO),
            ),
        },
        text_style=ft.TextStyle(color=COLOR_TEXTO, size=14),
        label_style=ft.TextStyle(color=COLOR_TEXTO_SUAVE, size=12),
        on_select=on_change,
    )


def selector_fecha(
    page: ft.Page,
    *,
    etiqueta: str,
    holder: dict[str, date | None],
    ayuda: str = "Elige la fecha",
) -> ft.Row:
    """Campo de solo lectura con botones para elegir o quitar una fecha.

    El valor vive en ``holder["valor"]`` para que el diálogo lo lea al guardar,
    igual que en el resto de formularios del proyecto.
    """
    campo = campo_texto(
        etiqueta=etiqueta,
        valor=fecha_corta(holder["valor"]) if holder["valor"] else "",
        pista="DD/MM/AAAA",
    )
    campo.read_only = True

    def elegir(_e) -> None:
        def al_cambiar(ev: ft.Event[ft.DatePicker]) -> None:
            valor = ev.control.value
            if valor is None:
                return
            if isinstance(valor, datetime):
                valor = valor.date()
            holder["valor"] = valor
            campo.value = fecha_corta(valor)
            campo.update()

        page.show_dialog(
            ft.DatePicker(
                value=holder["valor"],
                first_date=date(2000, 1, 1),
                last_date=date(2100, 12, 31),
                help_text=ayuda,
                cancel_text="Cancelar",
                confirm_text="Aceptar",
                on_change=al_cambiar,
            )
        )

    def quitar(_e) -> None:
        holder["valor"] = None
        campo.value = ""
        campo.update()

    return ft.Row(
        spacing=6,
        controls=[
            ft.Container(expand=True, content=campo),
            ft.IconButton(
                icon=ft.Icons.CALENDAR_MONTH,
                tooltip="Elegir fecha",
                icon_color=COLOR_ACENTO,
                on_click=elegir,
            ),
            ft.IconButton(
                icon=ft.Icons.CLEAR,
                tooltip="Quitar fecha",
                icon_color=COLOR_TEXTO_SUAVE,
                on_click=quitar,
            ),
        ],
    )


def selector_periodo(
    *,
    on_change,
    valor: str = "todas",
    opciones: list[tuple[str, str]] | None = None,
) -> ft.PopupMenuButton:
    """Filtro de vista por fecha como menú vertical desplegable."""
    items = opciones or [
        ("todas", "Todas"),
        ("diario", "Diario"),
        ("semanal", "Semanal"),
        ("mensual", "Mensual"),
    ]
    etiquetas = dict(items)
    etiqueta = ft.Text(
        etiquetas.get(valor, "Todas"),
        size=13,
        weight=ft.FontWeight.W_500,
        color=COLOR_TEXTO,
        max_lines=1,
        overflow=ft.TextOverflow.ELLIPSIS,
    )

    def _elegir(nuevo: str) -> None:
        etiqueta.value = etiquetas.get(nuevo, "Todas")
        try:
            etiqueta.update()
        except Exception:  # pragma: no cover
            pass
        on_change(nuevo)

    selector = ft.PopupMenuButton(
        tooltip="Filtrar por fecha",
        menu_position=ft.PopupMenuPosition.UNDER,
        content=ft.Container(
            padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            border_radius=12,
            bgcolor=COLOR_SUPERFICIE_ALT,
            border=ft.Border.all(1, COLOR_BORDE),
            content=ft.Row(
                spacing=6,
                tight=True,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    etiqueta,
                    ft.Icon(
                        ft.Icons.KEYBOARD_ARROW_DOWN,
                        size=18,
                        color=COLOR_TEXTO_SUAVE,
                    ),
                ],
            ),
        ),
        items=[
            ft.PopupMenuItem(
                content=ft.Text(texto_opcion, size=13, color=COLOR_TEXTO),
                on_click=lambda _e, v=val: _elegir(v),
            )
            for val, texto_opcion in items
        ],
    )
    selector.data = {"etiqueta": etiqueta, "etiquetas": etiquetas}
    return selector


def actualizar_selector_periodo(
    selector: ft.PopupMenuButton, valor: str, *, texto: str | None = None
) -> None:
    """Sincroniza la etiqueta visible del selector con el periodo activo."""
    datos = selector.data if isinstance(selector.data, dict) else {}
    etiqueta = datos.get("etiqueta")
    etiquetas = datos.get("etiquetas", {})
    if etiqueta is not None:
        etiqueta.value = texto if texto is not None else etiquetas.get(valor, "Todas")
    try:
        if selector.page is not None:
            selector.update()
    except Exception:  # pragma: no cover
        pass


def abrir_selector_rango(
    page: ft.Page,
    *,
    desde: date | None,
    hasta: date | None,
    on_rango,
) -> None:
    """Abre un ``DateRangePicker`` y pasa ``(desde, hasta)`` a ``on_rango``."""

    def _a_fecha(valor) -> date | None:
        if valor is None:
            return None
        if isinstance(valor, datetime):
            return valor.date()
        return valor

    def al_cambiar(ev: ft.Event[ft.DateRangePicker]) -> None:
        inicio = _a_fecha(ev.control.start_value)
        fin = _a_fecha(ev.control.end_value)
        if inicio is None and fin is None:
            return
        on_rango(inicio or fin, fin or inicio)

    page.show_dialog(
        ft.DateRangePicker(
            start_value=desde,
            end_value=hasta,
            first_date=date(2000, 1, 1),
            last_date=date(2100, 12, 31),
            help_text="Elige un plazo de fechas",
            cancel_text="Cancelar",
            confirm_text="Aceptar",
            save_text="Aceptar",
            on_change=al_cambiar,
        )
    )
