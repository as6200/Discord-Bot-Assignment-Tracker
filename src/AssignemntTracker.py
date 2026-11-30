#from dateTime import datetime

class AssignmentTracker:
    def __init__(self):
        self.assignments = []
        self.due_dates = []

    def add_assignment(self, assignment, due_date):
        self.assignments.append(assignment)
        self.due_dates.append(due_date)

    def remove_assignment(self, assignment):
        if assignment in self.assignments:
            index = self.assignments.index(assignment)
            self.assignments.pop(index)
            self.due_dates.pop(index)

    def get_assignments(self):
        return self.assignments

    def get_assignments_due_on(self, date):
        due_assignments = []
        for i, due_date in enumerate(self.due_dates):
            if due_date == date:
                due_assignments.append(self.assignments[i])
        return due_assignments