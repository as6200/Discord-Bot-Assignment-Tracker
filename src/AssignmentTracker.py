class AssignmentTracker:
    def __init__(self):
        self.assignments = {}

    def add_assignment(self, assignment, due_date):
        self.assignments[assignment] = due_date

    def remove_assignment(self, assignment):
        if assignment in self.assignments:
            del self.assignments[assignment]

    def get_assignments(self):
        return self.assignments

    def get_assignments_due_on(self, date):
        due_assignments = {}
        for assignment, due_date in self.assignments.items():
            if due_date == date:
                due_assignments[assignment] = due_date
        return due_assignments