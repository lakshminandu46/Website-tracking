import reflex as rx
from app.components.layout import page_layout
from app.states.analytics_state import track_page_visit

def about_page() -> rx.Component:
    """About page with automatic visit tracking."""
    return page_layout(
        rx.el.section(
            rx.el.div(
                rx.el.h1(
                    "About website Analytics",
                    class_name="text-5xl font-bold text-gray-800 mb-6",
                ),
                rx.el.p(
                    "Our platform integrates Firebase Firestore with Reflex to deliver real-time analytics, user authentication, and powerful insights for developers and businesses alike.",
                    class_name="text-lg text-gray-700 mb-6 max-w-3xl mx-auto",
                ),
                rx.el.p(
                    "Easily track user activity across pages, understand engagement trends, and visualize your web traffic through an admin dashboard enriched with charts and statistics. Designed to be simple, scalable, and secure — all powered by Firebase.",
                    class_name="text-lg text-gray-600 max-w-3xl mx-auto",
                ),
                class_name="text-center py-16 px-6",
            ),
            class_name="bg-white rounded-2xl shadow-md mx-auto mt-10 max-w-5xl",
        ),
        on_mount=track_page_visit("About"),  
    )
