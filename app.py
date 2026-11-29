import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium

from ml_classifier import predict_incident
from locations import find_location
from duplicate_detector import check_duplicate
from risk_engine import calculate_priority

from database.database import (
    create_database,
    add_incident,
    get_incidents,
    update_status
)


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Disaster Intelligence",
    page_icon="🚨",
    layout="wide"
)

# Create database
create_database()


# ==========================================
# REVIEWER AUTHENTICATION
# ==========================================

def is_authorized_reviewer():
    return st.session_state.get("role") in [
        "admin",
        "reviewer"
    ]


def reviewer_login():

    st.sidebar.title("🔐 Reviewer Login")

    if is_authorized_reviewer():

        st.sidebar.success(
            f"Logged in as {st.session_state.role}"
        )

        if st.sidebar.button("Logout"):

            st.session_state.role = None
            st.rerun()

    else:

        username = st.sidebar.text_input(
            "Username"
        )

        password = st.sidebar.text_input(
            "Password",
            type="password"
        )

        if st.sidebar.button("Login"):

            if username == "reviewer" and password == "1234":

                st.session_state.role = "reviewer"

                st.sidebar.success("Login successful")

                st.rerun()

            else:

                st.sidebar.error("Invalid login details")


if "role" not in st.session_state:
    st.session_state.role = None


# ==========================================
# HELPER FUNCTIONS
# ==========================================

def get_all_reports():

    incidents = get_incidents()

    if not incidents:
        return []

    return [incident[1] for incident in incidents]


def analyze_prediction(report):

    """
    Supports classifier results returned as
    a string, tuple, or dictionary.
    """

    result = predict_incident(report)

    incident_type = "Unknown"
    urgency = "Medium"
    confidence = 0.5

    if isinstance(result, dict):

        incident_type = result.get(
            "incident_type",
            result.get("prediction", "Unknown")
        )

        urgency = result.get("urgency", "Medium")

        confidence = result.get("confidence", 0.5)

    elif isinstance(result, (tuple, list)):

        if len(result) >= 1:
            incident_type = result[0]

        if len(result) >= 2:
            urgency = result[1]

        if len(result) >= 3:
            confidence = result[2]

    else:

        incident_type = result

    return incident_type, urgency, confidence


# ==========================================
# HEADER
# ==========================================

st.title("🚨 AI Disaster Intelligence System")

st.markdown(
    """
    ### AI-Powered Emergency Reporting and Monitoring

    Submit emergency reports, detect disaster types,
    identify locations, calculate priorities and
    monitor incidents in real time.
    """
)

st.divider()

reviewer_login()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📝 Submit Emergency Report",
        "📊 Dashboard",
        "🗺️ Disaster Map",
        "🔍 Verify Reports"
    ]
)


# ==========================================
# HOME PAGE
# ==========================================

if page == "🏠 Home":

    st.subheader("Welcome to AI Disaster Intelligence")

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            """
            **Emergency Reporting**

            Submit flood, fire, earthquake and
            other disaster reports.
            """
        )

    with col2:

        st.info(
            """
            **AI Analysis**

            Automatically classify disasters,
            detect locations and calculate priority.
            """
        )

    col3, col4 = st.columns(2)

    with col3:

        st.success(
            """
            **Duplicate Detection**

            Identify similar emergency reports.
            """
        )

    with col4:

        st.success(
            """
            **Human Verification**

            Authorized reviewers can verify
            or reject reports.
            """
        )

    st.divider()

    st.subheader("System Features")

    st.write("✅ Machine Learning Classification")
    st.write("✅ Location Detection")
    st.write("✅ Duplicate Report Detection")
    st.write("✅ Emergency Priority Calculation")
    st.write("✅ SQLite Database")
    st.write("✅ Interactive Disaster Map")
    st.write("✅ Human Verification")


# ==========================================
# SUBMIT EMERGENCY REPORT
# ==========================================

elif page == "📝 Submit Emergency Report":

    st.subheader("📝 Submit Emergency Report")

    with st.form("emergency_report_form"):

        report = st.text_area(
            "Describe the emergency",
            placeholder=(
                "Example: Heavy flooding reported "
                "in Chennai. Several people affected."
            ),
            height=150
        )

        people_affected = st.number_input(
            "Number of people affected",
            min_value=0,
            max_value=1000000,
            value=0,
            step=1
        )

        infrastructure_damage = st.checkbox(
            "Infrastructure damage reported"
        )

        submitted = st.form_submit_button(
            "🚨 Analyze and Submit Report",
            use_container_width=True
        )

    if submitted:

        if not report.strip():

            st.error(
                "Please enter an emergency report."
            )

        else:

            try:

                # 1. Disaster Classification

                with st.spinner("Analyzing disaster..."):

                    incident_type, urgency, confidence = (
                        analyze_prediction(report)
                    )

                # 2. Location Detection

                location = find_location(report)

                # 3. Duplicate Detection

                old_reports = get_all_reports()

                duplicate_index, similarity = check_duplicate(
                    report,
                    old_reports
                )

                # 4. Priority Calculation

                priority_score, priority_level = calculate_priority(
                    urgency=urgency,
                    people_affected=people_affected,
                    infrastructure_damage=infrastructure_damage,
                    confidence=confidence
                )

                # 5. Save to Database

                add_incident(
                    report,
                    incident_type,
                    urgency,
                    location,
                    priority_score,
                    priority_level
                )

                st.success(
                    "Emergency report submitted successfully!"
                )

                st.divider()

                st.subheader("🤖 AI Analysis Results")

                col1, col2 = st.columns(2)

                with col1:

                    st.metric(
                        "Disaster Type",
                        str(incident_type)
                    )

                    st.metric(
                        "Urgency",
                        str(urgency)
                    )

                    st.metric(
                        "Detected Location",
                        str(location)
                    )

                with col2:

                    st.metric(
                        "Priority Score",
                        str(priority_score)
                    )

                    st.metric(
                        "Priority Level",
                        str(priority_level)
                    )

                    st.metric(
                        "People Affected",
                        people_affected
                    )

                if duplicate_index is not None:

                    st.warning(
                        "⚠️ Possible duplicate report detected!"
                    )

                    st.write(
                        f"Similarity: {similarity}"
                    )

                else:

                    st.success(
                        "No possible duplicate detected."
                    )

                st.info(
                    "Report verification status: UNVERIFIED"
                )

            except Exception as e:

                st.error(
                    f"Error processing report: {e}"
                )


# ==========================================
# DASHBOARD
# ==========================================

elif page == "📊 Dashboard":

    st.subheader("📊 Disaster Monitoring Dashboard")

    incidents = get_incidents()

    if not incidents:

        st.info("No emergency reports available yet.")

    else:

        df = pd.DataFrame(
            incidents,
            columns=[
                "ID",
                "Report",
                "Disaster Type",
                "Urgency",
                "Location",
                "Priority Score",
                "Priority Level",
                "Status",
                "Created At"
            ]
        )

        total_reports = len(df)

        verified = len(
            df[df["Status"] == "VERIFIED"]
        )

        rejected = len(
            df[df["Status"] == "REJECTED"]
        )

        unverified = len(
            df[df["Status"] == "UNVERIFIED"]
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Reports", total_reports)

        col2.metric("Verified", verified)

        col3.metric("Rejected", rejected)

        col4.metric("Unverified", unverified)

        st.divider()

        st.subheader("Disaster Types")

        st.bar_chart(
            df["Disaster Type"].value_counts()
        )

        st.subheader("Priority Distribution")

        st.bar_chart(
            df["Priority Level"].value_counts()
        )

        st.subheader("All Emergency Reports")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )


# ==========================================
# DISASTER MAP
# ==========================================

elif page == "🗺️ Disaster Map":

    st.subheader("🗺️ Disaster Location Map")

    incidents = get_incidents()

    # Known city coordinates

    city_coordinates = {

        "Chennai": [13.0827, 80.2707],
        "Coimbatore": [11.0168, 76.9558],
        "Madurai": [9.9252, 78.1198],
        "Trichy": [10.7905, 78.7047],
        "Salem": [11.6643, 78.1460],
        "Tirunelveli": [8.7139, 77.7567],
        "Erode": [11.3410, 77.7172],
        "Vellore": [12.9165, 79.1325],
        "Thanjavur": [10.7870, 79.1378],
        "Tiruppur": [11.1085, 77.3411],
        "Kanchipuram": [12.8185, 79.6947],
        "Cuddalore": [11.7480, 79.7714],
        "Thoothukudi": [8.7642, 78.1348],
        "Dindigul": [10.3673, 77.9803],
        "Bangalore": [12.9716, 77.5946],
        "Mumbai": [19.0760, 72.8777],
        "Delhi": [28.6139, 77.2090],
        "Hyderabad": [17.3850, 78.4867],
        "Kolkata": [22.5726, 88.3639]

    }

    disaster_map = folium.Map(
        location=[11.1271, 78.6569],
        zoom_start=7
    )

    locations_found = 0

    for incident in incidents:

        location = incident[4]

        if location in city_coordinates:

            coordinates = city_coordinates[location]

            folium.Marker(
                location=coordinates,

                popup=f"""
                Report: {incident[1]}<br>
                Type: {incident[2]}<br>
                Priority: {incident[6]}<br>
                Status: {incident[7]}
                """,

                tooltip=f"{location} - {incident[2]}",

                icon=folium.Icon(
                    color="red",
                    icon="info-sign"
                )

            ).add_to(disaster_map)

            locations_found += 1

    st_folium(
        disaster_map,
        width=None,
        height=550
    )

    st.success(
        f"Known incident locations displayed: {locations_found}"
    )

    if locations_found == 0:

        st.info(
            "No reports with recognized locations are available."
        )


# ==========================================
# VERIFY AND REJECT REPORTS
# ==========================================

elif page == "🔍 Verify Reports":

    st.subheader("🔍 Human Verification Panel")

    if not is_authorized_reviewer():

        st.warning(
            "Please login as an authorized reviewer "
            "using the sidebar."
        )

    else:

        incidents = get_incidents()

        if not incidents:

            st.info("No reports available for verification.")

        else:

            for incident in incidents:

                with st.container(border=True):

                    st.markdown(
                        f"### Report #{incident[0]}"
                    )

                    st.write(
                        "**Description:**",
                        incident[1]
                    )

                    col1, col2 = st.columns(2)

                    with col1:

                        st.write(
                            "**Disaster:**",
                            incident[2]
                        )

                        st.write(
                            "**Urgency:**",
                            incident[3]
                        )

                        st.write(
                            "**Location:**",
                            incident[4]
                        )

                    with col2:

                        st.write(
                            "**Priority Score:**",
                            incident[5]
                        )

                        st.write(
                            "**Priority Level:**",
                            incident[6]
                        )

                        st.write(
                            "**Current Status:**",
                            incident[7]
                        )

                    if incident[7] not in [
                        "VERIFIED",
                        "REJECTED"
                    ]:

                        col_verify, col_reject = st.columns(2)

                        with col_verify:

                            if st.button(
                                "✅ Verify",
                                key=f"verify_{incident[0]}",
                                use_container_width=True
                            ):

                                update_status(
                                    incident[0],
                                    "VERIFIED"
                                )

                                st.success(
                                    "Report verified successfully!"
                                )

                                st.rerun()

                        with col_reject:

                            if st.button(
                                "❌ Reject",
                                key=f"reject_{incident[0]}",
                                use_container_width=True
                            ):

                                update_status(
                                    incident[0],
                                    "REJECTED"
                                )

                                st.warning(
                                    "Report rejected."
                                )

                                st.rerun()

                    else:

                        st.info(
                            f"Final status: {incident[7]}"
                        )


# ==========================================
# FOOTER
# ==========================================

st.sidebar.divider()

st.sidebar.caption(
    "AI Disaster Intelligence System"
)

st.sidebar.caption(
    "Hackathon Prototype | Human verification required"
)