import random
from ortools.sat.python import cp_model
from datetime import datetime, timedelta

class ShiftScheduler:
    def __init__(self, employees, start_date, end_date, shift_duration_hours, total_employees, num_shifts_per_day=3):
        self.employees = employees
        self.num_employees = len(employees)
        self.total_employees = total_employees  # Add the total employees constraint
        self.start_date = start_date
        self.end_date = end_date
        self.shift_duration_hours = shift_duration_hours
        self.num_shifts_per_day = num_shifts_per_day
        self.num_days = (self.end_date - self.start_date).days + 1  # Calculate the number of days from start to end
        self.model = cp_model.CpModel()
        self.shifts = {}

    def create_shift_schedule(self):
        # Define shift variables
        for e in range(self.num_employees):
            for d in range(self.num_days):
                for s in range(self.num_shifts_per_day):
                    self.shifts[(e, d, s)] = self.model.NewBoolVar(f'shift_e{e}_d{d}_s{s}')

        # Add constraints: One employee per shift per day
        for d in range(self.num_days):
            for s in range(self.num_shifts_per_day):
                self.model.AddExactlyOne(self.shifts[(e, d, s)] for e in range(self.num_employees))

        # Add availability constraints based on the employee's availability
        for e, employee in enumerate(self.employees):
            for d, day_info in enumerate(employee['weekly_availability']):
                availability = day_info['shift_availability']
                print(f"Employee {employee['name']} - Day {day_info['day']} availability: {availability}")
                for s, available in enumerate(availability):
                    if not available:
                        self.model.Add(self.shifts[(e, d, s)] == 0)

        # Constraint: An employee can have at most one shift per day
        for e in range(self.num_employees):
            for d in range(self.num_days):
                self.model.AddAtMostOne(self.shifts[(e, d, s)] for s in range(self.num_shifts_per_day))

        # Ensure that no more than `total_employees` are scheduled in total across all days
        total_assigned_employees = sum(self.shifts[(e, d, s)] for e in range(self.num_employees)
                                       for d in range(self.num_days) for s in range(self.num_shifts_per_day))
        self.model.Add(total_assigned_employees <= self.total_employees * self.num_days * self.num_shifts_per_day)

        # Objective: Minimize the total number of assigned shifts (this can be adjusted based on your goal)
        self.model.Minimize(total_assigned_employees)

        # Solve the model
        solver = cp_model.CpSolver()
        status = solver.Solve(self.model)

        # Extract and return the schedule
        schedule_output = []
        if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
            for d in range(self.num_days):
                day_date = self.start_date + timedelta(days=d)  # Calculate the date for each day
                daily_schedule = f'{day_date.strftime("%Y-%m-%d")}:'
                for s in range(self.num_shifts_per_day):
                    shift_start_time = self.get_shift_start_time(s)
                    for e in range(self.num_employees):
                        if solver.Value(self.shifts[(e, d, s)]) == 1:
                            employee_name = self.employees[e]['name']
                            daily_schedule += f'\n  Shift {s + 1} ({shift_start_time}): {employee_name}'
                schedule_output.append(daily_schedule)
        else:
            schedule_output = ["No feasible solution found."]

        return schedule_output

    def get_shift_start_time(self, shift_index):
        # Adjust the start time of each shift based on the index and shift duration
        shift_start_time = datetime.combine(self.start_date, datetime.min.time()) + timedelta(hours=shift_index * self.shift_duration_hours)
        return shift_start_time.strftime('%H:%M')

# Example usage (Replace with actual data from your database or API)
from datetime import datetime

# Define full-week availability for each employee
def generate_full_week_availability():
    days_of_week = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    week_availability = []
    for day in days_of_week:
        availability = {
            "day": day,
            "shift_availability": [random.choice([True, False]) for _ in range(3)]  # 3 shifts per day
        }
        week_availability.append(availability)
    return week_availability

employees = [
    {
        "name": "Alice",
        "weekly_availability": generate_full_week_availability()
    },
    {
        "name": "Bob",
        "weekly_availability": generate_full_week_availability()
    }
]

start_date = datetime(2024, 10, 8)
end_date = datetime(2024, 10, 9)
shift_duration_hours = 8  # Assuming an 8-hour shift
total_employees = 1  # Assuming the total number of employees allowed in a week

scheduler = ShiftScheduler(employees, start_date, end_date, shift_duration_hours, total_employees)
schedule = scheduler.create_shift_schedule()

for day in schedule:
    print(day)
