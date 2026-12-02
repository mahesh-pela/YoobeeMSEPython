project_name = input("Enter the project name: ")
bug_id = input("Enter the bug id: ")
bug_description = input("Enter the bug description: ")
bug_severity_score = int(input("What is the bug severity score (1–5)? "))
estimated_hour = float(input("Enter the estimated hours required to fix the bug: "))
hourly_rate = float(input("Enter your hourly rate: "))
is_bug_reproducible = input("Is the bug reproducible? (Yes/No): ").strip().lower() == "yes"

fixing_cost = estimated_hour * hourly_rate
testing_hour = estimated_hour * 0.25
total_hour = estimated_hour + testing_hour

total_development_time = total_hour
total_development_cost = total_hour * hourly_rate

is_bug_critical = False
takes_more_then_8_hours = False
total_cost_exceeds_1000 = False
bug_requires_attention = False

if bug_severity_score >= 4:
    is_bug_critical = True

if estimated_hour > 8:
    takes_more_then_8_hours = True

if total_development_cost > 1000:
    total_cost_exceeds_1000 = True

if is_bug_critical and is_bug_reproducible:
    bug_requires_attention = True

print("\n========== SOFTWARE BUG REPORT ==========")
print(f"Project name: {project_name}")
print(f"Bug ID: {bug_id}")
print(f"Description: {bug_description}")
print(f"Severity: {bug_severity_score}/5")
print(f"Reproducible: {'Yes' if is_bug_reproducible else 'No'}")

print("\n--- Time and Cost Estimates ---")
print(f"Developer hourly rate: ${hourly_rate:,.2f}")
print(f"Estimated fixing time: {estimated_hour:.2f} hours")
print(f"Estimated fixing cost: ${fixing_cost:,.2f}")
print(f"Estimated testing time: {testing_hour:.2f} hours")
print(f"Total estimated development time: {total_development_time:.2f} hours")
print(f"Total estimated development cost: ${total_development_cost:,.2f}")

print("\n--- Bug Assessment ---")
print(f"Critical bug: {'Yes' if is_bug_critical else 'No'}")
print(f"Fixing takes more than 8 hours: {'Yes' if takes_more_then_8_hours else 'No'}")
print(f"Total cost exceeds $1,000: {'Yes' if total_cost_exceeds_1000 else 'No'}")
print(f"Requires urgent attention: {'Yes' if bug_requires_attention else 'No'}")

