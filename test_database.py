from database.database import (
    create_database,
    add_incident,
    get_incidents
)


# Create database
create_database()


# Add sample incident
add_incident(
    "Huge landslide blocked Ooty highway",
    "Landslide",
    "Critical",
    "Ooty",
    84,
    "High"
)


# Get stored incidents
incidents = get_incidents()


print("STORED INCIDENTS")
print("------------------------------------------")


for incident in incidents:

    print("ID:", incident[0])
    print("Report:", incident[1])
    print("Type:", incident[2])
    print("Urgency:", incident[3])
    print("Location:", incident[4])
    print("Priority Score:", incident[5])
    print("Priority Level:", incident[6])
    print("Status:", incident[7])
    print("Created At:", incident[8])

    print("------------------------------------------")