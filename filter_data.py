import csv
import json
import os

# Make sure output folder exists
os.makedirs("output", exist_ok=True)

# 1. Read and filter CSV employee records
filtered_employees = []
total_salary = 0

with open("data/employees.csv", "r", encoding="utf-8") as csv_file:
    reader = csv.DictReader(csv_file)
    for row in reader:
        salary = int(row["salary"])
        status = row["status"]

        # Filter: Active employees with salary >= 40000
        if status == "Active" and salary >= 40000:
            transformed = {
                "id": row["id"],
                "name": row["name"].upper(),
                "department": row["department"],
                "city": row["city"],
                "monthly_salary": salary,
                "annual_salary": salary * 12
            }
            filtered_employees.append(transformed)
            total_salary = total_salary + salary

# Save filtered employees to CSV
output_csv = "output/active_employees_audit.csv"
with open(output_csv, "w", newline="", encoding="utf-8") as out_file:
    columns = ["id", "name", "department", "city", "monthly_salary", "annual_salary"]
    writer = csv.DictWriter(out_file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(filtered_employees)

# 2. Read and filter nested JSON project records
filtered_projects = []
total_budget = 0

with open("data/projects.json", "r", encoding="utf-8") as json_file:
    data = json.load(json_file)
    company_name = data["company"]
    quarter = data["quarter"]

    for project in data["projects"]:
        if project["status"] == "active":
            transformed_project = {
                "project_id": project["project_id"],
                "title": project["title"],
                "department": project["department"],
                "lead_name": project["lead"]["name"],
                "budget": project["budget"],
                "tag_count": len(project["tags"])
            }
            filtered_projects.append(transformed_project)
            total_budget = total_budget + project["budget"]

# 3. Write summary audit report to JSON
summary = {
    "company": company_name,
    "quarter": quarter,
    "active_high_salary_employees": len(filtered_employees),
    "total_monthly_salary": total_salary,
    "active_projects_count": len(filtered_projects),
    "total_active_project_budget": total_budget,
    "employees": filtered_employees,
    "projects": filtered_projects
}

output_json = "output/summary_audit.json"
with open(output_json, "w", encoding="utf-8") as summary_file:
    json.dump(summary, summary_file, indent=2)

# Print simple summary on screen
print("=== Data Structure Filtering Audit ===")
print("Company:", company_name, "(" + quarter + ")")
print("Filtered Employees:", len(filtered_employees))
for emp in filtered_employees:
    print(" ", emp["id"], "-", emp["name"], "|", emp["department"], "| Monthly: Rs.", emp["monthly_salary"], "| Annual: Rs.", emp["annual_salary"])

print()
print("Active Projects:", len(filtered_projects))
for proj in filtered_projects:
    print(" ", proj["project_id"], "-", proj["title"], "| Lead:", proj["lead_name"], "| Budget: Rs.", proj["budget"])

print()
print("Audit files saved:")
print(" -", output_csv)
print(" -", output_json)
