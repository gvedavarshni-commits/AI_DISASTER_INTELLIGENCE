# 🚨 AI Disaster Intelligence System

### AI-Powered Emergency Reporting and Disaster Monitoring

## 📌 About the Project

AI Disaster Intelligence is a Python-based application designed to support disaster reporting, monitoring, classification, and emergency prioritization.

The system uses machine learning and data processing techniques to analyze emergency reports, identify disaster locations, detect duplicate reports, and calculate emergency priority levels.

## 🎯 Key Features

- **AI Disaster Classification:** Classifies emergency reports using machine learning.
- **Emergency Reporting:** Allows users to submit disaster-related reports.
- **Location Detection:** Identifies locations mentioned in reports.
- **Duplicate Detection:** Identifies potentially similar emergency reports.
- **Risk Assessment:** Calculates emergency priority scores.
- **Disaster Dashboard:** Displays incident statistics and report information.
- **Interactive Disaster Map:** Visualizes recognized incident locations.
- **Human Verification:** Allows authorized reviewers to verify or reject reports.
- **Database Management:** Stores incident information using SQLite.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| Machine Learning | Disaster classification |
| Pandas | Data processing |
| SQLite | Database management |
| Folium | Interactive maps |
| Streamlit-Folium | Map integration |

## 📂 Project Structure

```text
AI_DISASTER_INTELLIGENCE/
│
├── app.py
├── main.py
├── alert_system.py
├── duplicate_detector.py
├── locations.py
├── map_view.py
├── ml_classifier.py
├── risk_engine.py
├── database/
├── tests/
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/gvedavarshni-commits/AI_DISASTER_INTELLIGENCE.git
```

### 2. Open the Project

```bash
cd AI_DISASTER_INTELLIGENCE
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

Install the required packages listed in your project's requirements file.

### 6. Run the Application

```bash
streamlit run app.py
```

## 🔍 Application Modules

1. Emergency Reporting
2. AI Disaster Classification
3. Duplicate Report Detection
4. Risk and Priority Assessment
5. Disaster Monitoring Dashboard
6. Interactive Disaster Map
7. Human Verification

## 🚀 Future Enhancements

- Real-time weather API integration.
- Improved disaster prediction models.
- SMS and email emergency notifications.
- Live disaster monitoring.
- Advanced geographical analysis.

## ⚠️ Disclaimer

This project is an academic prototype. Its predictions and priority assessments should not replace official emergency services, verified warnings, or professional disaster response decisions.

## 👩‍💻 Developer

**Vedavarshni G**

BSc Computer Science with Artificial Intelligence

GitHub: https://github.com/gvedavarshni-commits

---




An AI-powered disaster reporting and intelligence system designed to collect, classify, monitor, and manage disaster-related incidents.



\## Project Overview



AI Disaster Intelligence helps users submit emergency reports and enables reviewers to monitor incidents through a centralized dashboard and map.



\## Key Features



\- Emergency incident reporting

\- Machine learning-based incident classification

\- Duplicate report detection

\- Location identification

\- Risk and priority calculation

\- Interactive disaster map

\- Incident dashboard

\- Human report verification

\- SQLite database integration



\## Technologies Used



\- Python

\- Streamlit

\- Machine Learning

\- Pandas

\- SQLite

\- Folium

\- Streamlit-Folium



\## How to Run



1\. Clone the repository:



&#x20;  `git clone https://github.com/gvedavarshni-commits/AI\_DISASTER\_INTELLIGENCE.git`



2\. Open the project folder:



&#x20;  `cd AI\_DISASTER\_INTELLIGENCE`



3\. Install the required dependencies:



&#x20;  `pip install -r requirements.txt`



4\. Run the application:



&#x20;  `streamlit run app.py`



\## Future Enhancements



\- Real-time disaster alerts

\- Improved prediction models

\- Live weather information

\- Emergency response integration



\## Disclaimer



This project is developed for educational and demonstration purposes. It is not a replacement for official emergency services.

## 📸 Application Screenshots

### Home Page

![AI Disaster Intelligence Home Page](screenshots/home.png)




