
import flet as ft

from pages.home import HomePage
from pages.start_menu import StartMenuPage


def setup_navigation(page: ft.Page, app_state):

    def route_change(e=None):

        current_route = page.route

        # Rebuild the navigation stack
        page.views.clear()

        # Root page is always present
        page.views.append(
            HomePage(app_state)
        )

        # Difficulty selection
        if current_route == "/difficulty":
            page.views.append(
                StartMenuPage(app_state)
            )

        page.update()

    async def view_pop(e: ft.ViewPopEvent):

        if e.view is not None and len(page.views) > 1:

            page.views.remove(e.view)

            await page.push_route(
                page.views[-1].route
            )

    page.on_route_change = route_change
    page.on_view_pop = view_pop

    # Build the initial page
    route_change()
