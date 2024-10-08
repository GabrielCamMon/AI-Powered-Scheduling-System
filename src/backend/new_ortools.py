from ortools.sat.python import cp_model

class ShiftScheduler:
    def __init__(self, employees, num_shifts_per_day=3, num_days=7):
        self.employees = employees
        self.num_employees = len(employees)
        self.num_shifts_per_day = num_shifts_per_day
        self.num_days = num_days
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

        # Add availability constraints
        for e, employee in enumerate(self.employees):
            for d, day_info in enumerate(employee['weekly_availability']):
                availability = day_info['shift_availability']
                for s, available in enumerate(availability):
                    if not available:
                        self.model.Add(self.shifts[(e, d, s)] == 0)

        # Constraint: An employee can have at most one shift per day
        for e in range(self.num_employees):
            for d in range(self.num_days):
                self.model.AddAtMostOne(self.shifts[(e, d, s)] for s in range(self.num_shifts_per_day))

        # Objective: Minimize the total number of assigned shifts
        total_shifts = sum(self.shifts[(e, d, s)] for e in range(self.num_employees)
                           for d in range(self.num_days) for s in range(self.num_shifts_per_day))
        self.model.Minimize(total_shifts)

        # Solve the model
        solver = cp_model.CpSolver()
        status = solver.Solve(self.model)

        # Extract and return the schedule
        schedule_output = []
        if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
            for d in range(self.num_days):
                daily_schedule = f'Day {d + 1}:'
                for s in range(self.num_shifts_per_day):
                    for e in range(self.num_employees):
                        if solver.Value(self.shifts[(e, d, s)]) == 1:
                            employee_name = self.employees[e]['name']
                            daily_schedule += f'\n  Shift {s + 1}: {employee_name}'
                schedule_output.append(daily_schedule)
        else:
            schedule_output = ["No feasible solution found."]

        return schedule_output
