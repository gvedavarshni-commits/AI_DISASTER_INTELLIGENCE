KNOWN_LOCATIONS = [
    "Chennai",
    "Tambaram",
    "Ooty",
    "Coimbatore",
    "Madurai",
    "Salem",
    "Trichy"
]


def find_location(text):

    text = text.lower()

    for location in KNOWN_LOCATIONS:

        if location.lower() in text:
            return location

    return "Unknown"