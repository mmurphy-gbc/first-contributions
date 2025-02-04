"""
Author: Claire Lee
Assignment: #1
"""

gym_member = "Alex Alliton" # string

preferred_weight_kg = 20.5 # float

highest_reps = 25 # integer

membership_active = True # boolean


# workout_stats is a dictionary with friend names as keys and tuples of workout minutes as values
workout_stats={
    "Sarah":(30, 50, 45), 
    "Jinny":(25, 30, 39),
    "Kaylee":(20, 45, 30)
}


# Calculate total workout minutes for each friend and store total in new dictionary
total_workout_stats = {}

for name, time in workout_stats.items():
    total_minutes = sum(time)
    total_workout_stats[f"{name}_Total"] = total_minutes  
    print(f"{name}'s total workout minutes: {total_minutes}")

print("\nTotal workout stats:", total_workout_stats)


# workout_list is a 2D list where each sublist contains workout minutes for yoga, running, and weightlifting
workout_list = [list(times) for times in workout_stats.values()]  # Convert tuples to lists
print("\nWorkout List (2D List):", workout_list)

# Slice workout_list to extract and print yoga and running minutes for all friends
yoga_running_minutes = [times[:2] for times in workout_list]
print("\nYoga and Running minutes for all friends:", yoga_running_minutes)

# Slice workout_list to extract and print weightlifting minutes for the last two friends
weightlifting_minutes_last_two = [times[2] for times in workout_list[-2:]]
print("\nWeightlifting minutes for the last two friends:", weightlifting_minutes_last_two)

# Use an if-statement within a loop to check if total minutes >= 120
for name in workout_stats:
    total = total_workout_stats[f"{name}_Total"]
    if total >= 120:
        print(f"Great job staying active, {name}!")

# Add User Input Feature and check if the name exists in the dictionar
name = input("\nEnter a friend's name to check their workout stats: ")

if name in workout_stats:
    workout_time = workout_stats[name]
    total = total_workout_stats[f"{name}_Total"]
    print(f"\n{name}'s workout minutes:")
    print(f"Yoga: {workout_time[0]} mins")
    print(f"Running: {workout_time[1]} mins")
    print(f"Weightlifting: {workout_time[2]} mins")
    print(f"Total workout minutes: {total}")
else:
    print(f"Friend {name} not found in the records.")

# Print the friend with the highest and lowest total workout minutes
max_friend = max(total_workout_stats, key=total_workout_stats.get).replace("_Total", "")
min_friend = min(total_workout_stats, key=total_workout_stats.get).replace("_Total", "")

print(f"\nFriend with the highest total workout minutes: {max_friend} ({total_workout_stats[f'{max_friend}_Total']} mins)")
print(f"Friend with the lowest total workout minutes: {min_friend} ({total_workout_stats[f'{min_friend}_Total']} mins)")