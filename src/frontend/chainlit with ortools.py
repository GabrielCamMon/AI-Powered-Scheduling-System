import chainlit as cl
import pandas as pd
from ortools.sat.python import cp_model
import re

#dataset
employee_data = pd.read_csv("datasets\employee_dataset.csv")

# Function for scheduling with OR-Tools with employee shuffling
def create_shift_schedule():
    num_employees = len(employee_data)
    num_shifts_per_day = 3
    num_days = 7

    # Shuffle employees to get different scheduling outcomes
    shuffled_employees = employee_data.sample(frac=1).reset_index(drop=True)

    model = cp_model.CpModel()
    shifts = {}

    # Define shift variables
    for e in range(num_employees):
        for d in range(num_days):
            for s in range(num_shifts_per_day):
                shifts[(e, d, s)] = model.NewBoolVar(f'shift_e{e}_d{d}_s{s}')

    # Add constraints
    for d in range(num_days):
        for s in range(num_shifts_per_day):
            model.AddExactlyOne(shifts[(e, d, s)] for e in range(num_employees))

    for e in range(num_employees):
        availability = eval(shuffled_employees.loc[e, 'Preferred_Availability'])
        for d in range(num_days):
            for s in range(num_shifts_per_day):
                if availability[d][s] == 0:
                    model.Add(shifts[(e, d, s)] == 0)

    for e in range(num_employees):
        for d in range(num_days):
            model.AddAtMostOne(shifts[(e, d, s)] for s in range(num_shifts_per_day))

    total_shifts = sum(shifts[(e, d, s)] for e in range(num_employees)
                       for d in range(num_days) for s in range(num_shifts_per_day))
    model.Minimize(total_shifts)

    solver = cp_model.CpSolver()
    status = solver.Solve(model)

    schedule_output = []
    if status == cp_model.OPTIMAL or status == cp_model.FEASIBLE:
        for d in range(num_days):
            daily_schedule = f'Day {d + 1}:'
            for s in range(num_shifts_per_day):
                for e in range(num_employees):
                    if solver.Value(shifts[(e, d, s)]) == 1:
                        employee_name = shuffled_employees.loc[e, 'Name']
                        daily_schedule += f'\n  Shift {s + 1}: {employee_name}'
            schedule_output.append(daily_schedule)
    else:
        schedule_output = ["No feasible solution found."]

    return schedule_output

#handle prompts
def handle_prompt(message_content, schedule):
    """
    This function parses the user's message to determine if they are asking for
    a specific day's schedule or the full schedule.
    """
    # Define patterns for specific queries
    day_pattern = re.compile(r'shifts for day (\d+)', re.IGNORECASE)
    
    day_match = day_pattern.search(message_content)

    if day_match:
        #Extract  day number
        day_requested = int(day_match.group(1))
        if 1 <= day_requested <= len(schedule):
            return schedule[day_requested - 1]
        else:
            return f"No schedule available for day {day_requested}."
    else:
        
        return '\n\n'.join(schedule)

# Chainlit integration
@cl.on_message
async def main(message: cl.Message):
    """
    This function is called every time a user inputs a message in the UI.
    It triggers the employee scheduling logic and displays the result in the chat.
    """
    try:
        # Inform the user that the scheduling process has started
        intermediate_response = await cl.Message(content="Scheduling employees...").send()

        # Run the employee scheduling process
        schedule = create_shift_schedule()

        # Parse the user's message to see if they want a specific day's schedule
        final_response = handle_prompt(message.content, schedule)
        
        # Send the response back to the chat
        await cl.Message(content=final_response).send()
    except Exception as e:
        await cl.Message(content=f"An error occurred: {str(e)}").send()
        print(f"Error: {str(e)}")
