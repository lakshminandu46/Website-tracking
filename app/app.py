import reflex as rx
from app.states.dashboard_state import DashboardState
from app.states.analytics_state import AnalyticsState
from app.pages.home import index
from app.pages.about import about_page
from app.pages.contact import contact_page
from app.pages.login import login_page
from app.pages.signup import signup_page
from app.pages.dashboard import dashboard_page

app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap",
            rel="stylesheet",
        ),
    ],
)
app.add_page(index, on_load=lambda: AnalyticsState.track_page_visit("home"))
app.add_page(
    about_page, route="/about", on_load=lambda: AnalyticsState.track_page_visit("about")
)
app.add_page(
    contact_page,
    route="/contact",
    on_load=lambda: AnalyticsState.track_page_visit("contact"),
)
app.add_page(login_page, route="/login")
app.add_page(signup_page, route="/signup")
app.add_page(dashboard_page, route="/dashboard", on_load=DashboardState.on_load)