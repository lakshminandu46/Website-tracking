import reflex as rx
from app.states.dashboard_state import DashboardState


def metric_card(title: str, value: rx.Var, icon: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(icon, class_name="size-6 text-gray-500"),
            class_name="p-3 bg-gray-100 rounded-lg",
        ),
        rx.el.div(
            rx.el.p(title, class_name="text-sm font-medium text-gray-500"),
            rx.el.p(value, class_name="text-3xl font-bold text-gray-800"),
        ),
        class_name="flex items-center gap-4 bg-white p-6 rounded-xl shadow-sm border border-gray-200",
    )


def total_visits_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Total Visits Per Page",
            class_name="text-lg font-semibold text-gray-700 mb-4",
        ),
        rx.recharts.bar_chart(
            rx.recharts.bar(data_key="visits", fill="#6366f1"),
            rx.recharts.x_axis(data_key="name"),
            rx.recharts.y_axis(),
            rx.recharts.tooltip(),
            data=DashboardState.total_visits_by_page,
            height=300,
        ),
        class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-200",
    )


def unique_vs_returning_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Unique vs. Returning Visitors",
            class_name="text-lg font-semibold text-gray-700 mb-4",
        ),
        rx.recharts.pie_chart(
            rx.recharts.pie(
                data=DashboardState.unique_vs_returning,
                data_key="value",
                name_key="name",
                cx="50%",
                cy="50%",
                outer_radius=80,
                label=True,
            ),
            rx.recharts.legend(),
            rx.recharts.tooltip(),
            height=300,
        ),
        class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-200 flex flex-col items-center",
    )


def daily_visits_chart() -> rx.Component:
    return rx.el.div(
        rx.el.h3(
            "Daily Visit Trends", class_name="text-lg font-semibold text-gray-700 mb-4"
        ),
        rx.recharts.line_chart(
            rx.recharts.line(data_key="visits", stroke="#6366f1", type_="monotone"),
            rx.recharts.x_axis(data_key="name"),
            rx.recharts.y_axis(),
            rx.recharts.tooltip(),
            data=DashboardState.daily_visits,
            height=300,
        ),
        class_name="bg-white p-6 rounded-xl shadow-sm border border-gray-200",
    )