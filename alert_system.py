from datetime import datetime
import json

# Response Unit Routing Directory
DISPATCH_DIRECTORY = {
    "Landslide": {
        "unit": "NDRF & Highway Rescue",
        "contact": "+91-98400-11223",
        "email": "ndrf-ops@emergency.gov.in",
    },
    "Flood": {
        "unit": "Swift Water Rescue Team",
        "contact": "+91-98400-44556",
        "email": "flood-control@emergency.gov.in",
    },
    "Fire": {
        "unit": "Fire & Rescue Services",
        "contact": "+91-98400-77889",
        "email": "fire-dispatch@emergency.gov.in",
    },
    "Medical": {
        "unit": "108 Emergency Medical Unit",
        "contact": "+91-98400-99001",
        "email": "ems-dispatch@emergency.gov.in",
    },
    "Default": {
        "unit": "District Emergency Operations Center (DEOC)",
        "contact": "+91-98400-00100",
        "email": "deoc-command@emergency.gov.in",
    },
}


def dispatch_emergency_alert(incident):
    """Triggers an automated alert payload when an incident is CRITICAL or VERIFIED."""
    inc_type = incident.get("type", "Default")
    priority = incident.get("priority", "MEDIUM")
    location = incident.get("location", "Unknown Location")
    report = incident.get("report", "")

    # Only dispatch automatically for CRITICAL or HIGH priority verified alerts
    if priority not in ["CRITICAL", "HIGH"]:
        return {
            "dispatched": False,
            "reason": "Priority below automated dispatch threshold.",
        }

    responder = DISPATCH_DIRECTORY.get(inc_type, DISPATCH_DIRECTORY["Default"])
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    alert_payload = {
        "timestamp": timestamp,
        "target_unit": responder["unit"],
        "sms_to": responder["contact"],
        "email_to": responder["email"],
        "priority": priority,
        "location": location,
        "message": f"[URGENT - {priority}] {inc_type} reported at {location}. Details: {report}",
    }

    # Log the alert to a local dispatch file (simulating SMS/API gateway)
    with open("dispatch_logs.jsonl", "a") as log_file:
        log_file.write(json.dumps(alert_payload) + "\n")

    return {"dispatched": True, "payload": alert_payload}