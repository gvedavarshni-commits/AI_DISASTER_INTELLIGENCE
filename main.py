from locations import find_location

print("==========================================")
print("       AI DISASTER INTELLIGENCE")
print("==========================================")

report = input("Enter emergency report: ")

text = report.lower()

# -------------------------------
# INCIDENT CLASSIFICATION
# -------------------------------

if "flood" in text or "water" in text:
    incident_type = "Flood"

elif "landslide" in text or "land slide" in text:
    incident_type = "Landslide"

elif "fire" in text:
    incident_type = "Fire"

elif "earthquake" in text:
    incident_type = "Earthquake"

elif "cyclone" in text or "storm" in text:
    incident_type = "Cyclone"

elif "accident" in text or "crash" in text:
    incident_type = "Accident"

else:
    incident_type = "Unknown"


# -------------------------------
# URGENCY DETECTION
# -------------------------------

if ("trapped" in text or
    "dead" in text or
    "collapsed" in text or
    "missing" in text):

    urgency = "Critical"

elif ("injured" in text or
      "blocked" in text or
      "destroyed" in text):

    urgency = "High"

elif ("damage" in text or
      "danger" in text or
      "heavy" in text):

    urgency = "Medium"

else:
    urgency = "Low"


# -------------------------------
# LOCATION EXTRACTION
# -------------------------------

location = find_location(report)


# -------------------------------
# DISPLAY RESULT
# -------------------------------

print()
print("REPORT RECEIVED")
print("------------------------------------------")
print(report)

print()
print("INCIDENT ANALYSIS")
print("------------------------------------------")
print("Incident Type:", incident_type)
print("Urgency      :", urgency)
print("Location     :", location)