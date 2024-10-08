import random
from ortools.sat.python import cp_model
from datetime import datetime, timedelta

class ShiftScheduler:
    def __init__(self, employees, start_date: datetime, end_date: datetime, shift_duration_hours: int, total_employees: int):
        self.employees = employees
        self.num_employees = len(employees)
        self.total_employees = total_employees  # Add the total employees constraint
        self.start_date = start_date
        self.end_date = end_date
        self.shift_duration_hours = shift_duration_hours
        self.num_days = (self.end_date - self.start_date).days + 1  # Calculate the number of days from start to end
        self.model = cp_model.CpModel()
        self.shifts = {}

    def create_shift_schedule(self):
        # Define shift variables
        for e in range(self.num_employees):
            for d in range(self.num_days):
                self.shifts[(e, d)] = self.model.NewBoolVar(f'shift_e{e}_d{d}')

        # Add constraints: One employee per shift per day
        for d in range(self.num_days):
            self.model.AddExactlyOne(self.shifts[(e, d)] for e in range(self.num_employees))

        # Add availability constraints based on the employee's availability
        for e, employee in enumerate(self.employees):
            weekly_availability = employee['weekly_availability'][0]['availabilities']
            for d in range(self.num_days):
                day_of_week = (self.start_date + timedelta(days=d)).strftime('%A')
                day_info = next((day for day in weekly_availability if day['day'] == day_of_week), None)
                if day_info:
                    availability = day_info['shift_availability']
                    print(f"Employee {employee['name']} - Day {day_info['day']} availability: {availability}")
                    if not any(availability):
                        self.model.Add(self.shifts[(e, d)] == 0)
                else:
                    # If no availability info for this day, assume employee is not available
                    self.model.Add(self.shifts[(e, d)] == 0)

        # Constraint: An employee can have at most one shift per day
        for e in range(self.num_employees):
            for d in range(self.num_days):
                self.model.Add(self.shifts[(e, d)] <= 1)

        # Ensure that no more than `total_employees` are scheduled in total across all days
        total_assigned_employees = sum(self.shifts[(e, d)] for e in range(self.num_employees)
                                       for d in range(self.num_days))
        self.model.Add(total_assigned_employees <= self.total_employees * self.num_days)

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
                shift_start_time = self.get_shift_start_time()
                for e in range(self.num_employees):
                    if solver.Value(self.shifts[(e, d)]) == 1:
                        employee_name = self.employees[e]['name']
                        daily_schedule += f'\n  Shift ({shift_start_time}): {employee_name}'
                schedule_output.append(daily_schedule)
        else:
            schedule_output = ["No feasible solution found."]

        return schedule_output

    def get_shift_start_time(self):
        # Return the start time of the shift
        return self.start_date.strftime('%H:%M')
