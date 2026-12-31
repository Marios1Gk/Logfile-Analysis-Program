# Set everything to 0 before counting
info_count = 0
warning_count = 0
error_count = 0

# Dictionary for errors per hour
errors_per_hour = {}

#  Open the log file and check every line
with open("server.log", "r") as file:
    for line in file:

        if "INFO" in line:
            info_count += 1

        elif "WARNING" in line:
            warning_count += 1

        elif "ERROR" in line:
            error_count += 1

            # Extract the hour
            hour = line[11:13]

            # Check if the hour exists
            if hour not in errors_per_hour:
                errors_per_hour[hour] = 0

            # Count errors for that hour
            errors_per_hour[hour] += 1


# final report
print("========== LOG FILE REPORT ==========")

print("INFO:", info_count)
print("WARNING:", warning_count)
print("ERROR:", error_count)

print("\nErrors Per Hour:")

for hour, count in sorted(errors_per_hour.items()):
    print(hour + ":", count)
