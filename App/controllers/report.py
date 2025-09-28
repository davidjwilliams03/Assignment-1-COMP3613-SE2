from App.models import Report, Shift
from App.database import db
from datetime import datetime

from App.database import db
from App.models import Report, Roster, Shift
from datetime import datetime

def create_report(rosterId): #Create a report for a given roster ID.
    roster = Roster.query.get(rosterId)
    if not roster:
        return None

    shifts = Shift.query.filter_by(rosterId=rosterId).all()
    if not shifts:
        return None

    total_scheduled = 0
    total_worked = 0

    shift_details = []
    for s in shifts:
        scheduled_hours = (datetime.combine(s.date, s.endTime) - datetime.combine(s.date, s.startTime)).seconds / 3600
        total_scheduled += scheduled_hours

        if s.worked and s.actualStartTime and s.actualEndTime:
            worked_hours = (datetime.combine(s.date, s.actualEndTime) - datetime.combine(s.date, s.actualStartTime)).seconds / 3600
            total_worked += worked_hours
        else:
            worked_hours = 0

        shift_details.append({
            "staffId": s.staffId,
            "scheduled": f"{s.startTime}-{s.endTime}",
            "worked": f"{s.actualStartTime}-{s.actualEndTime}" if s.worked else None,
            "scheduledHours": scheduled_hours,
            "workedHours": worked_hours
        })

    overtime = max(0, total_worked - 40)

    report = Report(rosterId=rosterId, totalHours=total_scheduled, overtime=overtime)
    db.session.add(report)
    db.session.commit()

    return {
        "reportId": report.reportId,
        "rosterId": report.rosterId,
        "totalScheduledHours": total_scheduled,
        "totalWorkedHours": total_worked,
        "overtime": overtime,
        "shifts": shift_details
    }


def get_report(reportId):   #Retrieve a report by ID
    return db.session.get(Report, reportId)


def get_all_reports(): #Retrieve all reports
    return db.session.scalars(db.select(Report)).all()


def get_all_reports_json(): #Return all reports as JSON
    reports = get_all_reports()
    if not reports:
        return []
    return [r.get_json() for r in reports]


def delete_report(reportId): #Delete a report by ID
    report = get_report(reportId)
    if report:
        db.session.delete(report)
        db.session.commit()
        return True
    return False
