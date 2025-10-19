import reflex as rx
from typing import Any
import bcrypt
from datetime import datetime, timezone
from app.firebase_admin import get_firebase_db


class AuthState(rx.State):
    is_logged_in: bool = False
    username: str = ""
    role: str = ""
    error_message: str = ""

    def _clear_error(self):
        self.error_message = ""

    def _set_user_session(self, user_data: dict[str, str]):
        self.is_logged_in = True
        self.username = user_data.get("username", "")
        self.role = user_data.get("role", "user")
        self.error_message = ""

    @rx.event
    def logout(self):
        self.is_logged_in = False
        self.username = ""
        self.role = ""
        self.error_message = ""
        return rx.redirect("/")

    @rx.event
    async def signup(self, form_data: dict):
        self._clear_error()
        username = form_data.get("username")
        password = form_data.get("password")
        confirm_password = form_data.get("confirm_password")
        if not username or not password or (not confirm_password):
            self.error_message = "All fields are required."
            return
        if password != confirm_password:
            self.error_message = "Passwords do not match."
            return
        db = get_firebase_db()
        users_ref = db.collection("users")
        query = users_ref.where("username", "==", username).limit(1).stream()
        if len(list(query)) > 0:
            self.error_message = "Username already exists."
            return
        hashed_password = bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt())
        new_user = {
            "username": username,
            "password": hashed_password.decode("utf-8"),
            "role": "user",
            "created_at": datetime.now(timezone.utc),
        }
        users_ref.add(new_user)
        self._set_user_session(new_user)
        return rx.redirect("/login")

    @rx.event
    async def login(self, form_data: dict):
        self._clear_error()
        username = form_data.get("username")
        password = form_data.get("password")
        if not username or not password:
            self.error_message = "Username and password are required."
            return
        db = get_firebase_db()
        users_ref = db.collection("users")
        query = users_ref.where("username", "==", username).limit(1).stream()
        user_list = list(query)
        if not user_list:
            self.error_message = "Invalid username or password."
            return
        user_doc = user_list[0]
        user_data = user_doc.to_dict()
        stored_password = user_data.get("password", "").encode("utf-8")
        if bcrypt.checkpw(password.encode("utf-8"), stored_password):
            self._set_user_session(user_data)
            if user_data.get("role") == "admin":
                return rx.redirect("/dashboard")
            return rx.redirect("/")
        else:
            self.error_message = "Invalid username or password."