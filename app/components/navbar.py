import reflex as rx
from app.states.auth_state import AuthState


def navbar() -> rx.Component:
    return rx.el.nav(
        rx.el.div(
            rx.el.a(
                rx.el.div(
                    rx.el.image(
                        src="/pic.png", class_name="h-8 w-8"
                    ),
                    rx.el.h1("Website Analytics", class_name="text-xl font-bold"),
                    class_name="flex items-center space-x-2",
                ),
                href="/",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.a("Home", href="/", class_name="hover:text-violet-700"),
                    rx.el.a("About", href="/about", class_name="hover:text-violet-700"),
                    rx.el.a(
                        "Contact", href="/contact", class_name="hover:text-violet-700"
                    ),
                    rx.cond(
                        AuthState.role == "admin",
                        rx.el.a(
                            "Dashboard",
                            href="/dashboard",
                            class_name="hover:text-violet-700",
                        ),
                        rx.fragment(""),
                    ),
                    rx.cond(
                        ~AuthState.is_logged_in,
                        rx.el.a(
                            "Login",
                            href="/login",
                            class_name="bg-violet-500 text-white px-4 py-2 rounded-lg hover:bg-violet-600 transition-colors font-medium",
                        ),
                        rx.fragment(""),
                    ),
                    class_name="hidden md:flex items-center space-x-6 font-medium text-gray-600",
                ),
                rx.el.div(
                    rx.cond(
                        AuthState.is_logged_in,
                        rx.el.div(
                            rx.el.span(
                                f"Welcome, {AuthState.username}", class_name="mr-4"
                            ),
                            rx.el.button(
                                "Logout",
                                on_click=AuthState.logout,
                                class_name="bg-red-500 text-white px-4 py-2 rounded-lg hover:bg-red-600 transition-colors font-medium",
                            ),
                            class_name="flex items-center",
                        ),
                        rx.fragment(""),
                    ),
                    class_name="flex items-center space-x-4",
                ),
            ),
            class_name="container mx-auto flex items-center justify-between",
        ),
        class_name="bg-white border-b border-gray-200 py-4 px-6 fixed top-0 left-0 right-0 z-50",
    )