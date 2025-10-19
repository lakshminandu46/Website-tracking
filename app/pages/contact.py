import reflex as rx
from app.components.layout import page_layout
from app.states.analytics_state import track_page_visit  # ✅ Firebase tracking

def contact_page() -> rx.Component:
    return page_layout(
        rx.el.div(
            rx.el.h1(
                "Contact Us",
                class_name="text-4xl font-bold text-gray-800 mb-10 text-center",
            ),
            rx.el.div(
                # Left Side – Contact Info
                rx.el.div(
                    rx.el.h2(
                        "Get in Touch",
                        class_name="text-2xl font-semibold text-gray-700 mb-4",
                    ),
                    rx.el.p(
                        "Have questions or feedback? We’d love to hear from you!",
                        class_name="text-gray-600 mb-4",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "📧 Email: ",
                            rx.el.a(
                                "contact@Alphanome.com",
                                href="mailto:contact@Alphanome.com",
                                class_name="text-violet-500 hover:underline",
                            ),
                        ),
                        rx.el.p("📞 Phone: +1 (555) 123-4567"),
                        rx.el.p("📍 Address: AU HUB"),
                        class_name="text-gray-700 space-y-2",
                    ),
                    class_name="flex flex-col justify-center items-start px-4",
                ),

                # Right Side – Contact Form
                rx.el.div(
                    rx.el.form(
                        rx.el.div(
                            rx.el.label(
                                "Name",
                                html_for="name",
                                class_name="block text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.input(
                                id="name",
                                type="text",
                                placeholder="Your Name",
                                class_name="w-full border border-gray-300 rounded-lg p-2 mb-4 focus:ring-2 focus:ring-violet-400",
                            ),
                            rx.el.label(
                                "Email",
                                html_for="email",
                                class_name="block text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.input(
                                id="email",
                                type="email",
                                placeholder="Your Email",
                                class_name="w-full border border-gray-300 rounded-lg p-2 mb-4 focus:ring-2 focus:ring-violet-400",
                            ),
                            rx.el.label(
                                "Message",
                                html_for="message",
                                class_name="block text-sm font-medium text-gray-700 mb-1",
                            ),
                            rx.el.textarea(
                                id="message",
                                placeholder="Write your message...",
                                class_name="w-full border border-gray-300 rounded-lg p-2 h-32 mb-4 focus:ring-2 focus:ring-violet-400",
                            ),
                            rx.el.button(
                                "Send Message",
                                type="submit",
                                class_name="bg-violet-500 text-white font-semibold py-2 px-6 rounded-lg hover:bg-violet-600 transition",
                            ),
                        ),
                        class_name="bg-white shadow-md rounded-2xl p-6 w-full max-w-md",
                    ),
                    class_name="flex justify-center items-center px-4",
                ),

                class_name="grid grid-cols-1 md:grid-cols-2 gap-10 max-w-5xl mx-auto items-center",
            ),

            class_name="py-12",
        ),
        on_mount=track_page_visit("Contact"),  
    )
