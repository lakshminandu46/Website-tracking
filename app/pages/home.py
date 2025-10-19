import reflex as rx
from datetime import datetime
from app.components.layout import page_layout
from app.states.auth_state import AuthState
from app.firebase_admin import db


class AnalyticsState(rx.State):
    """State to track and log page visits to Firebase Firestore."""

    @rx.event
    def log_page_visit(self, page_name: str):
        """Logs the page visit into Firebase Firestore."""
        try:
            doc_ref = db.collection("page_visits").document()
            doc_ref.set({
                "page_name": page_name,
                "username": AuthState.username or "Guest",
                "visited_at": datetime.now().isoformat()
            })
            print(f"Logged visit for {page_name}")
        except Exception as e:
            print(f" Error logging visit: {e}")


def index() -> rx.Component:
    """Home page component."""
    return page_layout(
        rx.el.div(
            rx.el.h1(
                "Welcome to Website Analytics",
                class_name="text-4xl font-bold text-gray-800 mb-4",
            ),
            rx.el.p(
                "Track and visualize your web traffic with ease.",
                class_name="text-lg text-gray-600 mb-6",
            ),
            # 🖼️ Add an image below text
            rx.el.img(
                src="https://media.licdn.com/dms/image/v2/D4D12AQGL_kpkV06aQA/article-cover_image-shrink_720_1280/B4DZbSTHNFHQAI-/0/1747284948427?e=2147483647&v=beta&t=8spLMNvmN0Bkpjsfk2S_NFLV7y4QORw_l1AiwzyiQAs",  # make sure this image exists in /assets/static/
                alt="Analytics Dashboard Preview",
                class_name="mx-auto rounded-2xl shadow-lg w-full max-w-2xl",
            ),
            class_name="text-center flex flex-col items-center justify-center min-h-[80vh]",
        ),
        on_mount=AnalyticsState.log_page_visit("Home"),
    )
