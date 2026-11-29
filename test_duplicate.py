from duplicate_detector import check_duplicate


old_reports = [
    "Massive fire reported near Chennai railway station",
    "Heavy flood near Tambaram",
    "Landslide blocked Ooty highway"
]


new_report = "Large fire reported near Chennai railway station"


index, score = check_duplicate(
    new_report,
    old_reports
)


print("New Report:")
print(new_report)

print()
print("Most Similar Report:")
print(old_reports[index])

print()
print("Similarity:", round(score, 2))


if score >= 0.60:
    print("⚠️ Possible Duplicate")
else:
    print("✅ New Incident")