import uuid
import json
import os
import time
import threading


class SessionService:
    FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "sessions.json")
    EXPIRATION_SECONDS = 3600 * 24  # 24 hours
    MAX_SESSIONS = 50  # avoid uncontrolled memory growth

    _lock = threading.Lock()

    def __init__(self):
        # Ensure sessions file exists
        if not os.path.exists(self.FILE):
            with open(self.FILE, "w") as f:
                json.dump({}, f)

    # ------------------------------------------------------
    # Create or load session
    # ------------------------------------------------------
    def create_or_load_session(self, session_id=None):
        with self._lock:
            sessions = self._load_sessions()

            # Load existing session
            if session_id and session_id in sessions:
                if not self._is_expired(sessions[session_id]):
                    return session_id
                else:
                    del sessions[session_id]  # remove expired session

            # Create new session
            new_id = str(uuid.uuid4())
            sessions[new_id] = {
                "created_at": time.time(),
                "data": {}
            }

            # Enforce max sessions
            if len(sessions) > self.MAX_SESSIONS:
                self._remove_oldest(sessions)

            self._save_sessions(sessions)
            return new_id

    # ------------------------------------------------------
    # Session Data Management
    # ------------------------------------------------------
    def save_session_data(self, session_id, key, value):
        with self._lock:
            sessions = self._load_sessions()
            if session_id not in sessions:
                return False
            sessions[session_id]["data"][key] = value
            self._save_sessions(sessions)
            return True

    def get_session_data(self, session_id):
        sessions = self._load_sessions()
        return sessions.get(session_id, {}).get("data", {})

    # ------------------------------------------------------
    # Helpers
    # ------------------------------------------------------
    def _is_expired(self, session):
        return (time.time() - session["created_at"]) > self.EXPIRATION_SECONDS

    def _remove_oldest(self, sessions):
        oldest = sorted(sessions.items(), key=lambda x: x[1]["created_at"])[0][0]
        del sessions[oldest]

    def _load_sessions(self):
        try:
            with open(self.FILE, "r") as f:
                return json.load(f)
        except:
            with open(self.FILE, "w") as f:
                json.dump({}, f)
            return {}

    def _save_sessions(self, sessions):
        tmp = self.FILE + ".tmp"
        with open(tmp, "w") as f:
            json.dump(sessions, f, indent=4)
        os.replace(tmp, self.FILE)
