# Trotro fare Estimator

# Passenger information
name = input("Passenger name: ")

# Input distance in kilometre
distance = float(input("Enter distance in km: "))

# Calculate base fare based on distance
if distance <= 3:
    fare = 15
elif distance <= 12:
    fare = 25
else:
    fare = 25 + (distance - 15) * 2

# Check for peak time
peak_time = input("Peak time? (yes/no): ").lower()

if peak_time == "yes" or peak_time == "no":

    if peak_time == "yes":
        fare = fare + 5
        print("Peak-time charge included: GH₵10")

    # Check if passenger is a student
    student = input("Are you a student? (yes/no): ").lower()

    if student == "yes" or student == "no":

        if student == "yes":
            discount = fare * 0.70
            fare = fare - discount
            print("Student discount must be applied: 5%")

        else:
            print("No student discount for you.")

        # End fare
        print("Passenger:", name)
        print("Distance:", distance, "km")
        print(" Passenger Final fare: GH₵", fare)
