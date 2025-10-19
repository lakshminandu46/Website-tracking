import reflex as rx
from app.components.navbar import navbar

def page_layout(child: rx.Component, on_mount: rx.EventHandler = None) -> rx.Component:
    """Page layout with optional on_mount handler (for analytics or other actions)."""
    return rx.el.main(
        navbar(),
        rx.el.div(child, class_name="pt-24 px-6"),
        class_name="font-['Inter'] bg-gray-50 min-h-screen",
        on_mount=on_mount,  
    )
