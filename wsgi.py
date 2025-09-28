import click, pytest, sys
from flask.cli import with_appcontext, AppGroup
from datetime import datetime
from App.database import db, get_migrate
from App.models import User
from App.main import create_app
from App.controllers import ( create_user, get_all_users_json, get_all_users, initialize )
from App.controllers.roster import (create_roster, get_all_rosters_json)
from App.controllers.shift import (create_shift, get_shifts_for_staff, get_all_shifts_json)
from App.controllers.report import (create_report, get_all_reports_json)
from App.controllers.seed import seed_data
from App.controllers import initialize
# This commands file allow you to create convenient CLI commands for testing controllers

app = create_app()
migrate = get_migrate(app)

# This command creates and initializes the database
@app.cli.command("init", help="Creates and initializes the database")
def init():
    initialize()
    print('database intialized')


@app.cli.command("seed", help="Insert sample data into the database")
def seed():
    seed_data()


@app.cli.command("drop-all", help="Drops all database tables")
def drop_all_command():
    db.drop_all()
    click.echo("Database tables dropped successfully.")


'''
 User Commands 
'''
# Commands can be organized using groups

# create a group, it would be the first argument of the comand
# eg : flask user <command>

#---------------------------------------------------------------------------------------------------------------------
user_cli = AppGroup('user', help='User object commands') 

# Then define the command and any parameters and annotate it with the group (@)
@user_cli.command("create", help="Creates a user")  # create user command
@click.argument("username", default="rob")
@click.argument("password", default="robpass")
@click.argument("usertype", default="Admin")
def create_user_command(username, password, usertype):
    create_user(username, password, usertype)
    print(f'{username} created!')

# this command will be : flask user create bob bobpass

@user_cli.command("login", help="Simulate login for a user")  # login user command
@click.argument("username")
@click.argument("password")
def login_user_command(username, password):
    """
    Test login by checking username/password combination.
    """
    from App.models import User
    user = User.query.filter_by(username=username).first()
    if not user:
        print(f" No user found with username '{username}'")
        return
    if user.check_password(password):
        print(f" Login successful! Welcome {user.username} ({user.userType})")
        print(f" ID: {user.id}")
    else:
        print(f" Invalid password for {username}")


@user_cli.command("list", help="Lists users in the database")   # list users command
def list_user_command():
    from App.models import User
    users = User.query.all()
    if not users:
        print("[]")
        return

    output = []
    for u in users:
        output.append({
            "id": u.id,
            "username": u.username,
            "userType": u.userType
        })

    import json
    print(json.dumps(output, indent=2))


app.cli.add_command(user_cli) # add the group to the cli
#---------------------------------------------------------------------------------------------------------------------

#---------------------------------------------------------------------------------------------------------------------
roster_cli = AppGroup("roster", help="Roster management commands")    # ROSTER CLI COMMANDS

@roster_cli.command("create")  # create roster command
@click.argument("week_start")
@click.argument("week_end")
@click.argument("admin_id", type=int)
def create_roster_command(week_start, week_end, admin_id):
    week_start = datetime.strptime(week_start, "%Y-%m-%d").date()
    week_end = datetime.strptime(week_end, "%Y-%m-%d").date()
    roster = create_roster(week_start, week_end, admin_id)
    print(f" Created roster: {roster}")

@roster_cli.command("list")  # list rosters command
def list_rosters_command():
    from App.models import Roster, Shift
    rosters = Roster.query.all()
    if not rosters:
        print("[]")  # empty JSON array
        return

    output = []
    for r in rosters:
        roster_dict = {
            "rosterId": r.rosterId,
            "adminId": r.adminId,
            "weekStartDate": str(r.weekStartDate),
            "weekEndDate": str(r.weekEndDate),
            "shifts": []
        }

        shifts = Shift.query.filter_by(rosterId=r.rosterId).all()
        for s in shifts:
            roster_dict["shifts"].append({
                "shiftId": s.shiftId,
                "staffId": s.staffId,
                "date": str(s.date),
                "startTime": str(s.startTime),
                "endTime": str(s.endTime),
                "worked": s.worked,
                "actualStartTime": str(s.actualStartTime) if s.actualStartTime else None,
                "actualEndTime": str(s.actualEndTime) if s.actualEndTime else None
            })

        output.append(roster_dict)

    import json
    print(json.dumps(output, indent=2))


@roster_cli.command("edit", help="Edit an existing roster's dates")  # edit roster command
@click.argument("roster_id", type=int)
@click.argument("week_start")
@click.argument("week_end")
def edit_roster_command(roster_id, week_start, week_end):
    from App.models import Roster
    roster = Roster.query.get(roster_id)
    if not roster:
        print(f" No roster found with ID {roster_id}")
        return
    roster.weekStartDate = datetime.strptime(week_start, "%Y-%m-%d").date()
    roster.weekEndDate = datetime.strptime(week_end, "%Y-%m-%d").date()
    db.session.commit()
    print(f" Roster {roster_id} updated → {roster.weekStartDate} to {roster.weekEndDate}")


@roster_cli.command("delete", help="Delete a roster")  # delete roster command
@click.argument("roster_id", type=int)
def delete_roster_command(roster_id):
    from App.models import Roster
    roster = Roster.query.get(roster_id)
    if not roster:
        print(f" No roster found with ID {roster_id}")
        return
    db.session.delete(roster)
    db.session.commit()
    print(f" Roster {roster_id} deleted successfully")

app.cli.add_command(roster_cli)

#---------------------------------------------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------------------------------------
shift_cli = AppGroup("shift", help="Shift management commands")    # SHIFT CLI COMMANDS

@shift_cli.command("create")  # create shift command
@click.argument("roster_id", type=int)
@click.argument("staff_id", type=int)
@click.argument("date")
@click.argument("start_time")
@click.argument("end_time")
def create_shift_command(roster_id, staff_id, date, start_time, end_time):
    date = datetime.strptime(date, "%Y-%m-%d").date()
    start_time = datetime.strptime(start_time, "%H:%M").time()
    end_time = datetime.strptime(end_time, "%H:%M").time()
    shift = create_shift(roster_id, staff_id, date, start_time, end_time)
    print(f" Created shift: {shift}")

@shift_cli.command("list")  # list shifts command
def list_shifts_command():
    from App.models import Shift
    shifts = Shift.query.all()
    if not shifts:
        print("[]")
        return

    output = []
    for s in shifts:
        output.append({
            "shiftId": s.shiftId,
            "rosterId": s.rosterId,
            "staffId": s.staffId,
            "date": str(s.date),
            "startTime": str(s.startTime),
            "endTime": str(s.endTime),
            })

    import json
    print(json.dumps(output, indent=2))

@shift_cli.command("staff")   # list shifts for a specific staff member
@click.argument("staff_id", type=int)
def list_shifts_for_staff(staff_id):
    """
    Show all shifts assigned to a specific staff member.
    """
    from App.controllers.shift import get_shifts_for_staff
    shifts = get_shifts_for_staff(staff_id)
    if not shifts:
        print("[]")
        return

    output = []
    for s in shifts:
        output.append({
            "shiftId": s.shiftId,
            "rosterId": s.rosterId,
            "staffId": s.staffId,
            "date": str(s.date),
            "startTime": str(s.startTime),
            "endTime": str(s.endTime),
            "worked": s.worked,
            "actualStartTime": str(s.actualStartTime) if s.actualStartTime else None,
            "actualEndTime": str(s.actualEndTime) if s.actualEndTime else None
        })

    import json
    print(json.dumps(output, indent=2))


@shift_cli.command("staffweek")  # list shifts for a specific staff member in a specific roster/week
@click.argument("staff_id", type=int)
@click.argument("roster_id", type=int)
def list_shifts_for_staff_in_roster(staff_id, roster_id):
    """
    Show shifts for a staff member in a specific roster/week.
    """
    from App.controllers.shift import get_shifts_for_staff_in_roster
    shifts = get_shifts_for_staff_in_roster(staff_id, roster_id)
    if not shifts:
        print("[]")
        return

    output = []
    for s in shifts:
        output.append({
            "shiftId": s.shiftId,
            "rosterId": s.rosterId,
            "staffId": s.staffId,
            "date": str(s.date),
            "startTime": str(s.startTime),
            "endTime": str(s.endTime),
            "worked": s.worked,
            "actualStartTime": str(s.actualStartTime) if s.actualStartTime else None,
            "actualEndTime": str(s.actualEndTime) if s.actualEndTime else None
        })

    import json
    print(json.dumps(output, indent=2))


app.cli.add_command(shift_cli)

#---------------------------------------------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------------------------------------
report_cli = AppGroup("report", help="Report management commands")    # REPORT CLI COMMANDS

@report_cli.command("create")  # create report command
@click.argument("roster_id", type=int)
def create_report_command(roster_id):
    from App.models import Shift
    import json

    report = create_report(roster_id)
    if not report:
        print(json.dumps({"error": f"No report could be created for roster {roster_id}"}, indent=2))
        return

    # if create_report already returns a dict (like in your controller rewrite)
    if isinstance(report, dict):
        print(json.dumps(report, indent=2))
    else:
        # fallback if it's a Report model instance
        report_dict = report.get_json() if hasattr(report, "get_json") else {
            "reportId": report.reportId,
            "rosterId": report.rosterId,
            "totalHours": report.totalHours,
            "overtime": report.overtime
        }
        # also attach shifts for that roster
        shifts = Shift.query.filter_by(rosterId=report.rosterId).all()
        report_dict["shifts"] = [
            {
                "shiftId": s.shiftId,
                "staffId": s.staffId,
                "date": str(s.date),
                "scheduledStart": str(s.startTime),
                "scheduledEnd": str(s.endTime),
                "worked": s.worked,
                "actualStart": str(s.actualStartTime) if s.actualStartTime else None,
                "actualEnd": str(s.actualEndTime) if s.actualEndTime else None
            }
            for s in shifts
        ]

        print(json.dumps(report_dict, indent=2))


@report_cli.command("list")  # list reports command
def list_reports_command():
    from App.models import Report, Shift
    reports = Report.query.all()
    if not reports:
        print("[]")  # empty JSON array
        return

    output = []
    for r in reports:
        report_dict = {
            "reportId": r.reportId,
            "rosterId": r.rosterId,
            "totalHours": r.totalHours,
            "overtime": r.overtime,
            "shifts": []
        }

        shifts = Shift.query.filter_by(rosterId=r.rosterId).all()
        for s in shifts:
            report_dict["shifts"].append({
                "shiftId": s.shiftId,
                "staffId": s.staffId,
                "date": str(s.date),
                "scheduledStart": str(s.startTime),
                "scheduledEnd": str(s.endTime),
                "worked": s.worked,
                "actualStart": str(s.actualStartTime) if s.actualStartTime else None,
                "actualEnd": str(s.actualEndTime) if s.actualEndTime else None
            })

        output.append(report_dict)

    import json
    print(json.dumps(output, indent=2))


app.cli.add_command(report_cli)
#---------------------------------------------------------------------------------------------------------------------


#---------------------------------------------------------------------------------------------------------------------
staff_cli = AppGroup("staff", help="Staff-specific commands")

@staff_cli.command("work-shift", help="Mark a shift as worked by a staff member")
@click.argument("username")
@click.argument("password")
@click.argument("shift_id", type=int)
@click.argument("actual_start")
@click.argument("actual_end")
def work_shift(username, password, shift_id, actual_start, actual_end):
    """
    Staff marks their assigned shift as worked, with actual times.
    Example:
        flask staff work-shift carol carolpass 3 09:05 16:55
    """
    from App.models import User, Shift
    from App.database import db
    from datetime import datetime

    # authenticate
    user = User.query.filter_by(username=username).first()
    if not user:
        print(f" No user found with username '{username}'")
        return
    if not user.check_password(password):
        print(f" Invalid password for {username}")
        return
    if user.userType.lower() != "staff":
        print(f" Only staff can record worked shifts. '{username}' is {user.userType}")
        return

    # find shift
    shift = Shift.query.get(shift_id)
    if not shift:
        print(f" Shift {shift_id} not found")
        return
    if shift.staffId != user.id:
        print(f" Shift {shift_id} does not belong to staff {username}")
        return

    # update shift
    shift.worked = True
    shift.actualStartTime = datetime.strptime(actual_start, "%H:%M").time()
    shift.actualEndTime = datetime.strptime(actual_end, "%H:%M").time()
    db.session.commit()

    print(f" Shift {shift.shiftId} updated: {username} worked {shift.date} {shift.actualStartTime}-{shift.actualEndTime}")

app.cli.add_command(staff_cli)
#---------------------------------------------------------------------------------------------------------------------


'''
Test Commands
'''

test = AppGroup('test', help='Testing commands') 

@test.command("user", help="Run User tests")
@click.argument("type", default="all")
def user_tests_command(type):
    if type == "unit":
        sys.exit(pytest.main(["-k", "UserUnitTests"]))
    elif type == "int":
        sys.exit(pytest.main(["-k", "UserIntegrationTests"]))
    else:
        sys.exit(pytest.main(["-k", "App"]))
    

app.cli.add_command(test)










