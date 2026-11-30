import json
import os
from datetime import date, datetime

DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "assignments.json")

def parse_date(text):
    try:
        return datetime.strptime(text.strip(), "%Y-%m-%d").date()
    except ValueError:
        raise ValueError("Invalid date. Use the format YYYY-MM-DD.")

class AssignmentTracker:
    def __init__(self, data_file=DATA_FILE):
        self.data_file = data_file
        self.assignments = {}
        self.load()

    def load(self):
        if not os.path.exists(self.data_file):
            return
        with open(self.data_file, "r") as f:
            saved = json.load(f)
        for assignment, due_date in saved.items():
            self.assignments[assignment] = date.fromisoformat(due_date)

    def save(self):
        folder = os.path.dirname(self.data_file)
        os.makedirs(folder, exist_ok=True)
        saved = {}
        for assignment, due_date in self.assignments.items():
            saved[assignment] = due_date.isoformat()
        with open(self.data_file, "w") as f:
            json.dump(saved, f, indent=2)

    def add_assignment(self, assignment, due_date):
        self.assignments[assignment] = due_date
        self.save()

    def remove_assignment(self, assignment):
        if assignment in self.assignments:
            del self.assignments[assignment]
            self.save()
            return True
        return False

    def get_assignments(self):
        return self.assignments

    def get_assignments_due_on(self, due_date):
        due_assignments = {}
        for assignment, date_due in self.assignments.items():
            if date_due == due_date:
                due_assignments[assignment] = date_due
        return due_assignments