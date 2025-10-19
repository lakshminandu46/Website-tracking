import reflex as rx
from app.firebase_admin import get_firebase_db
from datetime import datetime, timedelta


class DashboardState(rx.State):
    page_visits: list[dict[str, str | int]] = []
    unique_vs_returning: list[dict[str, str | int]] = []
    daily_visits: list[dict[str, str | int]] = []
    avg_sessions_per_user: float = 0.0
    total_visits: int = 0
    unique_visitors: int = 0
    date_range: str = "7"

    @rx.var
    def total_visits_by_page(self) -> list[dict[str, str | int]]:
        page_counts = {}
        for visit in self.page_visits:
            page_name = visit["page_name"]
            page_counts[page_name] = page_counts.get(page_name, 0) + 1
        return [{"name": page, "visits": count} for page, count in page_counts.items()]

    @rx.event
    async def on_load(self):
        return DashboardState.fetch_analytics_data

    @rx.event
    async def set_date_range(self, date_range: str):
        self.date_range = date_range
        return DashboardState.fetch_analytics_data

    @rx.event
    async def fetch_analytics_data(self):
        db = get_firebase_db()
        visits_ref = db.collection("page_visits")
        today = datetime.utcnow()
        if self.date_range != "all":
            start_date = today - timedelta(days=int(self.date_range))
            query = visits_ref.where("timestamp", ">=", start_date)
        else:
            query = visits_ref
        all_visits = [doc.to_dict() for doc in query.stream()]
        self.page_visits = all_visits
        self.total_visits = len(all_visits)
        visitors = set()
        returning_visitors = 0
        for visit in all_visits:
            user_id = visit.get("user_id")
            if user_id in visitors:
                returning_visitors += 1
            else:
                visitors.add(user_id)
        self.unique_visitors = len(visitors)
        self.unique_vs_returning = [
            {"name": "Unique Visitors", "value": self.unique_visitors},
            {"name": "Returning Visitors", "value": returning_visitors},
        ]
        daily_counts = {}
        for visit in all_visits:
            visit_date = visit["timestamp"].strftime("%Y-%m-%d")
            daily_counts[visit_date] = daily_counts.get(visit_date, 0) + 1
        self.daily_visits = [
            {"name": date, "visits": count}
            for date, count in sorted(daily_counts.items())
        ]
        if self.unique_visitors > 0:
            self.avg_sessions_per_user = round(
                self.total_visits / self.unique_visitors, 2
            )
        else:
            self.avg_sessions_per_user = 0.0