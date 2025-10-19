import reflex as rx
from datetime import datetime
from app.firebase_admin import get_firebase_db
from app.states.auth_state import AuthState

class AnalyticsState(rx.State):
    """Handles page visit tracking."""

    @rx.event
    async def track_page_visit(self, page_name: str):
        try:
            db = get_firebase_db()
            page_visits_ref = db.collection("page_visits")

            # ✅ Safely extract normal values from reactive state
            auth_state = await self.get_state(AuthState)
            username = str(await auth_state.get("username"))
            is_logged_in = bool(await auth_state.get("is_logged_in"))

            user_id = username if is_logged_in and username else "anonymous"

            visit_data = {
                "page_name": page_name,
                "timestamp": datetime.utcnow().isoformat(),
                "user_id": user_id,
            }

            page_visits_ref.add(visit_data)
            print(f"Logged visit for {page_name}")

        except Exception as e:
            print(f"Error logging visit: {e}")


# ✅ Helper to simplify usage in pages
def track_page_visit(page_name: str):
    """Attach tracking event for on_mount usage."""
    return AnalyticsState.track_page_visit(page_name)
