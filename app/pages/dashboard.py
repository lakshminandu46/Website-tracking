import reflex as rx
from app.states.auth_state import AuthState
from app.states.dashboard_state import DashboardState
from app.components.layout import page_layout
from app.components.dashboard_charts import (
    metric_card,
    total_visits_chart,
    unique_vs_returning_chart,
    daily_visits_chart,
)


def dashboard_page() -> rx.Component:
    return rx.cond(
        AuthState.is_logged_in & (AuthState.role == "admin"),
        page_layout(
            rx.el.div(
                rx.el.div(
                    rx.el.h1(
                        "Admin Dashboard", class_name="text-3xl font-bold text-gray-800"
                    ),
                    rx.el.select(
                        rx.el.option("Last 7 Days", value="7"),
                        rx.el.option("Last 30 Days", value="30"),
                        rx.el.option("All Time", value="all"),
                        value=DashboardState.date_range,
                        on_change=DashboardState.set_date_range,
                        class_name="bg-white border border-gray-300 rounded-lg px-3 py-2 text-sm font-medium",
                    ),
                    class_name="flex justify-between items-center mb-6",
                ),
                rx.el.div(
                    metric_card(
                        "Total Visits",
                        DashboardState.total_visits.to_string(),
                        "activity",
                    ),
                    metric_card(
                        "Unique Visitors",
                        DashboardState.unique_visitors.to_string(),
                        "users",
                    ),
                    metric_card(
                        "Avg Sessions/User",
                        DashboardState.avg_sessions_per_user.to_string(),
                        "bar-chart-2",
                    ),
                    class_name="grid grid-cols-1 md:grid-cols-3 gap-6 mb-6",
                ),
                rx.el.div(
                    total_visits_chart(),
                    unique_vs_returning_chart(),
                    class_name="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-6",
                ),
                daily_visits_chart(),
                class_name="container mx-auto py-6",
            )
        ),
        page_layout(
            rx.el.div(
                rx.el.h1(
                    "Access Denied", class_name="text-4xl font-bold text-red-600 mb-4"
                ),
                rx.el.p(
                    "You must be an admin to view this page.",
                    class_name="text-lg text-gray-600",
                ),
                rx.el.a(
                    "Go to Home",
                    href="/",
                    class_name="text-violet-500 hover:underline mt-4",
                ),
                class_name="text-center",
            )
        ),
    )