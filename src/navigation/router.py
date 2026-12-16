
import flet as ft

from pages.home import HomePage
from pages.start_menu import StartMenuPage
from pages.gamepage import GamePage


def setup_navigation(page: ft.Page):

    ROUTE_BUILDERS = {
        "/": HomePage,
        "/difficulty": StartMenuPage,
        "/game": GamePage,
    }

    view_cache = {}
    resize_handlers = {}
    route_params = {}

    active_resize_handler = None

    def navigate(route: str, **params):
        route_params[route] = params
        page.navigate(route)

    def build_view(route: str):

        params = route_params.get(route, {})

        content, update_layout = ROUTE_BUILDERS[route](
            page,
            navigate,
            **params,
        )

        view_cache[route] = ft.View(
            route=route,
            controls=[content],
            padding=0,
        )

        resize_handlers[route] = update_layout

        return view_cache[route]

    def route_change(e=None):
        nonlocal active_resize_handler

        current_route = page.route

        if current_route not in ROUTE_BUILDERS:
            navigate("/")
            return

        # Reuse cached pages without new parameters
        if current_route in view_cache and not route_params.get(current_route):
            current_view = view_cache[current_route]
        else:
            current_view = build_view(current_route)

        page.views.clear()
        page.views.append(view_cache["/"] if "/" in view_cache else build_view("/"))

        if current_route != "/":
            page.views.append(current_view)

        page.update()

        active_resize_handler = resize_handlers.get(current_route)

        if active_resize_handler is not None:
            active_resize_handler()

        page.update()

        # Parameters are consumed after building the page
        route_params.pop(current_route, None)

    def handle_resize(e):
        if active_resize_handler is not None:
            active_resize_handler()

    async def view_pop(e: ft.ViewPopEvent):
        if len(page.views) > 1:
            page.views.pop()
            await page.push_route(page.views[-1].route)

    page.on_route_change = route_change
    page.on_view_pop = view_pop
    page.on_resize = handle_resize

    route_change()
