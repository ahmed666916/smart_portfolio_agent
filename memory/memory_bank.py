import json
import os
import threading


class MemoryBank:
    # Store memory safely in the project root
    FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "memory_bank.json")
    
    # Thread lock to avoid simultaneous writes
    _lock = threading.Lock()

    def __init__(self):
        # Ensure file exists
        if not os.path.exists(self.FILE):
            with open(self.FILE, "w") as f:
                json.dump({}, f)

    def save(self, ticker: str, report: str):
        """Safely save a report to memory."""
        with self._lock:
            data = self.load_all()

            if ticker not in data:
                data[ticker] = []

            # Limit history to last 5 reports per ticker
            data[ticker].append(report)
            data[ticker] = data[ticker][-5:]

            self._safe_write(data)

    def load_all(self):
        """Safely load JSON memory file."""
        try:
            with open(self.FILE, "r") as f:
                return json.load(f)
        except Exception:
            # Reset corrupted file
            with open(self.FILE, "w") as f:
                json.dump({}, f)
            return {}

    def _safe_write(self, data):
        """Safely write JSON file without corruption."""
        tmp_file = self.FILE + ".tmp"

        with open(tmp_file, "w") as f:
            json.dump(data, f, indent=4)

        os.replace(tmp_file, self.FILE)
