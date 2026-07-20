from datetime import datetime

# Fetch the current local date and time
current_dateTime = datetime.now()

# Print the raw date and time object
print("Raw Date and Time:")
print(current_dateTime)

# Print a cleanly formatted version (YYYY-MM-DD HH:MM:SS)
formatted_dateTime = current_dateTime.strftime("%Y-%m-%d %H:%M:%S")
print("\nFormatted Date and Time:")
print(formatted_dateTime)
