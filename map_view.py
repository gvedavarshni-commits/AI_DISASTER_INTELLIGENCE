import folium
import streamlit_folium


# Approximate city-centre coordinates.
# These are NOT exact emergency incident locations.

LOCATION_COORDINATES = {
    "Chennai": (13.0827, 80.2707),
    "Tambaram": (12.9249, 80.1000),
    "Ooty": (11.4064, 76.6932),
    "Coimbatore": (11.0168, 76.9558),
    "Madurai": (9.9252, 78.1198),
    "Salem": (11.6643, 78.1460),
    "Trichy": (10.7905, 78.7047)
}


def render_incident_map(incidents):

    disaster_map = folium.Map(
        location=[11.5, 78.5],
        zoom_start=7,
        tiles="OpenStreetMap"
    )

    marker_count = 0

    for incident in incidents:

        incident_id = incident[0]
        report = incident[1]
        incident_type = incident[2]
        urgency = incident[3]
        location = incident[4]
        priority_level = incident[6]

        coordinates = LOCATION_COORDINATES.get(location)

        # Skip locations we cannot identify.
        if coordinates is None:
            continue

        # Choose marker colour.
        colors = {
            "Critical": "red",
            "High": "orange",
            "Medium": "blue",
            "Low": "green"
        }

        marker_color = colors.get(
            priority_level,
            "gray"
        )

        popup_text = (
            f"Incident ID: {incident_id}\n"
            f"Type: {incident_type}\n"
            f"Urgency: {urgency}\n"
            f"Location: {location}\n"
            f"Priority: {priority_level}\n"
            f"Report: {report[:150]}"
        )

        folium.Marker(
            location=coordinates,
            popup=folium.Popup(popup_text, max_width=300),
            tooltip=f"{incident_type} - {location}",
            icon=folium.Icon(
                color=marker_color,
                icon="info-sign"
            )
        ).add_to(disaster_map)

        marker_count += 1

    if marker_count == 0:
        return 0

    streamlit_folium.st_folium(
        disaster_map,
        width=None,
        height=550,
        returned_objects=[]
    )

    return marker_count