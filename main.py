from datetime import date

from tracker import FreelancerTracker


tracker = FreelancerTracker()


def line():
    print("-" * 65)


def show_menu():
    line()
    print("       FREELANCER TIME TRACKING SYSTEM")
    line()

    print("1. Add New Project")
    print("2. View All Projects")
    print("3. Search Projects")
    print("4. Update Project Status")
    print("5. Log Working Hours")
    print("6. View Time Entries")
    print("7. Project Report")
    print("8. Overall Report")
    print("9. Export Entries to CSV")
    print("0. Exit")

    line()


def add_project():
    print("\nADD NEW PROJECT")

    name = input("Project Name: ")
    client = input("Client Name: ")
    rate = input("Hourly Rate (₹): ")

    project = tracker.add_project(
        name,
        client,
        rate
    )

    print("\nProject added successfully!")
    print("Project ID:", project["id"])


def view_projects():
    print("\nALL PROJECTS")

    projects = tracker.list_projects()

    if not projects:
        print("No projects found.")
        return

    for project in projects:
        print(f"""
Project ID   : {project['id']}
Name         : {project['name']}
Client       : {project['client']}
Hourly Rate  : ₹{project['hourly_rate']:.2f}
Status       : {project['status']}
Created Date : {project['created_at']}
""")
        line()


def search_projects():
    keyword = input("Enter project name or client: ")

    results = tracker.search_projects(keyword)

    if not results:
        print("No matching projects found.")
        return

    for project in results:
        print(
            f"{project['id']} | "
            f"{project['name']} | "
            f"{project['client']} | "
            f"{project['status']}"
        )


def update_status():
    project_id = input("Enter Project ID: ")
    print("Available statuses: Active, Completed, On Hold")

    status = input("New Status: ")

    project = tracker.update_project_status(
        project_id,
        status
    )

    print(
        f"Project {project['id']} updated to "
        f"{project['status']}."
    )


def log_hours():
    print("\nLOG WORKING HOURS")

    project_id = input("Project ID: ")

    work_date = input(
        f"Work Date (YYYY-MM-DD, default {date.today()}): "
    ).strip()

    if not work_date:
        work_date = date.today().isoformat()

    hours = input("Hours Worked: ")
    description = input("Work Description: ")

    entry = tracker.log_hours(
        project_id,
        work_date,
        hours,
        description
    )

    print("\nWorking hours recorded successfully!")
    print("Entry ID:", entry["id"])
    print("Hours:", entry["hours"])
    print(f"Billable Amount: ₹{entry['amount']:.2f}")


def view_entries():
    project_id = input(
        "Enter Project ID (press Enter for all): "
    ).strip()

    entries = tracker.list_entries(project_id or None)

    if not entries:
        print("No time entries found.")
        return

    print("\nTIME ENTRIES")

    for entry in entries:
        print(f"""
Entry ID     : {entry['id']}
Project ID   : {entry['project_id']}
Date         : {entry['date']}
Hours        : {entry['hours']}
Description  : {entry['description']}
Hourly Rate  : ₹{entry['hourly_rate']:.2f}
Amount       : ₹{entry['amount']:.2f}
""")
        line()


def project_report():
    project_id = input("Enter Project ID: ")

    report = tracker.project_report(project_id)
    project = report["project"]

    print("\nPROJECT REPORT")
    line()

    print("Project Name:", project["name"])
    print("Client:", project["client"])
    print("Status:", project["status"])
    print("Total Entries:", len(report["entries"]))
    print("Total Hours:", report["total_hours"])
    print(f"Total Billable Amount: ₹{report['total_amount']:.2f}")

    line()


def overall_report():
    report = tracker.overall_report()

    print("\nOVERALL REPORT")
    line()

    print("Total Projects:", report["total_projects"])
    print("Total Time Entries:", report["total_entries"])
    print("Total Hours Worked:", report["total_hours"])
    print(f"Total Billable Amount: ₹{report['total_amount']:.2f}")

    line()


def export_entries():
    file_path = tracker.export_csv()

    print("\nCSV exported successfully!")
    print("File:", file_path)


def main():
    actions = {
        "1": add_project,
        "2": view_projects,
        "3": search_projects,
        "4": update_status,
        "5": log_hours,
        "6": view_entries,
        "7": project_report,
        "8": overall_report,
        "9": export_entries
    }

    while True:
        show_menu()

        choice = input("Enter your choice: ").strip()

        if choice == "0":
            print("Thank you for using Freelancer Time Tracker!")
            break

        action = actions.get(choice)

        if action:
            try:
                action()
            except (ValueError, RuntimeError) as error:
                print("\nError:", error)
            except OSError as error:
                print("\nFile operation error:", error)
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
