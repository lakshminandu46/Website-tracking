import reflex as rx
from app.states.auth_state import AuthState
from app.components.layout import page_layout


def signup_page() -> rx.Component:
    return page_layout(
        rx.el.div(
            rx.el.h2(
                "Sign Up",
                class_name="text-2xl font-bold text-center mb-6 text-gray-800",
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.input(
                        placeholder="Username",
                        name="username",
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-violet-500",
                    ),
                    rx.el.input(
                        placeholder="Password",
                        name="password",
                        type="password",
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-violet-500",
                    ),
                    rx.el.input(
                        placeholder="Confirm Password",
                        name="confirm_password",
                        type="password",
                        class_name="w-full px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-violet-500",
                    ),
                    rx.cond(
                        AuthState.error_message != "",
                        rx.el.p(
                            AuthState.error_message, class_name="text-red-500 text-sm"
                        ),
                        rx.fragment(""),
                    ),
                    rx.el.button(
                        "Sign Up",
                        type="submit",
                        class_name="w-full bg-violet-500 text-white py-2 rounded-lg hover:bg-violet-600 transition-colors font-medium",
                    ),
                    rx.el.p(
                        "Already have an account? ",
                        rx.el.a(
                            "Login",
                            href="/login",
                            class_name="text-violet-500 hover:underline",
                        ),
                        class_name="text-center text-sm text-gray-600 mt-4",
                    ),
                    class_name="space-y-4",
                ),
                on_submit=AuthState.signup,
                reset_on_submit=True,
            ),
            class_name="max-w-md mx-auto bg-white p-8 rounded-xl shadow-md border border-gray-200",
        )
    )