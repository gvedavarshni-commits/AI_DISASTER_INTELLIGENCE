from ml_classifier import predict_incident


reports = [
    "Huge landslide blocked the highway",
    "People are trapped in flood water",
    "Building caught fire",
    "Earthquake damaged houses",
    "Cyclone destroyed roofs",
    "Major vehicle crash"
]


for report in reports:

    result = predict_incident(report)

    print("Report:", report)
    print("Prediction:", result)
    print("--------------------------------")