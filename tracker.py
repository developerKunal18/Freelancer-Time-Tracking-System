import csv
from datetime import date
from pathlib import Path

from storage import load_data, save_data
from validators import (
    validate_text,
    validate_positive_number,
    validate_hours,
    validate_date,
    validate_status
)


BASE_DIR = Path(__file__).resolve().parent
EXPORT_DIR = BASE_DIR / "exports"


class FreelancerTracker:

    def __init__(self):
        self.data = load_data()

    def save(self):
        save_data(self.data)

    def generate_id(self, records, prefix):
        numbers = []

        for record in records:
            record_id = record.get("id", "")

            if record_id.startswith(prefix):
                try:
                    numbers.append(int(record_id[len(prefix):]))
                except ValueError:
                    continue

        next_number = max(numbers, default=0) + 1

        return f"{prefix}{next_number:03d}"

    def find_project(self, project_id):
        for project in self.data["projects"]:
            if project["id"] == project_id:
                return project

        return None

    def add_project(self, name, client, hourly_rate):
        name = validate_text(name, "Project name")
        client = validate_text(client, "Client name")

        hourly_rate = validate_positive_number(
            hourly_rate,
            "Hourly rate"
        )

        project = {
            "id": self.generate_id(
                self.data["projects"], "PRJ"
            ),
            "name": name,
            "client": client,
            "hourly_rate": hourly_rate,
            "status": "Active",
            "created_at": date.today().isoformat()
        }

        self.data["projects"].append(project)
        self.save()

        return project

    def list_projects(self):
        return self.data["projects"]

    def search_projects(self, keyword):
        keyword = keyword.strip().lower()

        if not keyword:
            return []

        return [
            project
            for project in self.data["projects"]
            if keyword in project["name"].lower()
            or keyword in project["client"].lower()
        ]

    def update_project_status(self, project_id, status):
        project = self.find_project(project_id)

        if not project:
            raise ValueError("Project not found.")

        project["status"] = validate_status(status)
        self.save()

        return project

    def log_hours(
        self,
        project_id,
        work_date,
        hours,
        description
    ):
        project = self.find_project(project_id)

        if not project:
            raise ValueError("Project not found.")

        if project["status"] != "Active":
            raise ValueError(
                "Time can only be logged for active projects."
            )

        work_date = validate_date(work_date)
        hours = validate_hours(hours)
        description = validate_text(
            description,
            "Work description"
        )

        entry = {
            "id": self.generate_id(
                self.data["entries"], "LOG"
            ),
            "project_id": project_id,
            "date": work_date,
            "hours": hours,
            "description": description,
            "hourly_rate": project["hourly_rate"],
            "amount": round(
                hours * project["hourly_rate"], 2
            )
        }

        self.data["entries"].append(entry)
        self.save()

        return entry

    def list_entries(self, project_id=None):
        entries = self.data["entries"]

        if project_id:
            entries = [
                entry
                for entry in entries
                if entry["project_id"] == project_id
            ]

        return sorted(
            entries,
            key=lambda item: (item["date"], item["id"]),
            reverse=True
        )

    def project_report(self, project_id):
        project = self.find_project(project_id)

        if not project:
            raise ValueError("Project not found.")

        entries = self.list_entries(project_id)

        total_hours = sum(
            entry["hours"] for entry in entries
        )

        total_amount = sum(
            entry["amount"] for entry in entries
        )

        return {
            "project": project,
            "entries": entries,
            "total_hours": round(total_hours, 2),
            "total_amount": round(total_amount, 2)
        }

    def overall_report(self):
        total_projects = len(self.data["projects"])
        total_entries = len(self.data["entries"])

        total_hours = sum(
            entry["hours"]
            for entry in self.data["entries"]
        )

        total_amount = sum(
            entry["amount"]
            for entry in self.data["entries"]
        )

        return {
            "total_projects": total_projects,
            "total_entries": total_entries,
            "total_hours": round(total_hours, 2),
            "total_amount": round(total_amount, 2)
        }

    def export_csv(self):
        EXPORT_DIR.mkdir(exist_ok=True)

        file_path = EXPORT_DIR / "time_entries.csv"

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Entry ID",
                "Project ID",
                "Project Name",
                "Client",
                "Date",
                "Hours",
                "Description",
                "Hourly Rate",
                "Amount"
            ])

            for entry in self.data["entries"]:
                project = self.find_project(
                    entry["project_id"]
                )

                project_name = (
                    project["name"] if project else "Unknown"
                )

                client = (
                    project["client"] if project else "Unknown"
                )

                writer.writerow([
                    entry["id"],
                    entry["project_id"],
                    project_name,
                    client,
                    entry["date"],
                    entry["hours"],
                    entry["description"],
                    entry["hourly_rate"],
                    entry["amount"]
                ])

        return file_path
