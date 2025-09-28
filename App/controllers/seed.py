from datetime import date, time, timedelta
from App.database import db
from App.models import User, Roster, Shift

def seed_data():   #Seed the database with initial data for testing
    # bob already created in initialize.py
    admin2 = User("alice", "alicepass", "Admin")
    staff1 = User("carol", "carolpass", "Staff")
    staff2 = User("david", "davidpass", "Staff")
    staff3 = User("eve", "evepass", "Staff")
    staff4 = User("ivan", "ivanpass", "Staff")

    db.session.add_all([admin2, staff1, staff2, staff3, staff4])
    db.session.commit()

    print(" Users created:")
    for u in User.query.all():
        print(f"   • {u.username} ({u.userType}, ID {u.id})")

    roster1 = Roster(weekStartDate=date(2025, 9, 22), weekEndDate=date(2025, 9, 28), adminId=1)  # bob
    roster2 = Roster(weekStartDate=date(2025, 9, 29), weekEndDate=date(2025, 10, 5), adminId=admin2.id) # alice

    db.session.add_all([roster1, roster2])
    db.session.commit()

    print("\n Rosters created:")
    for r in Roster.query.all():
        print(f"   • Roster {r.rosterId}: {r.weekStartDate} → {r.weekEndDate} (Admin {r.adminId})")


    def create_week_of_shifts(rosterId, staffId, start_date, worked_ratio=1.0):  #create a week of shifts mon to fri
        shifts = []
        for i in range(5):  # 5 days
            shift_date = start_date + timedelta(days=i)
            shift = Shift(
                rosterId=rosterId,
                staffId=staffId,
                date=shift_date,
                startTime=time(9, 0),
                endTime=time(17, 0)
            )
            shifts.append(shift)
        db.session.add_all(shifts)
        db.session.commit()

        # mark worked shifts
        total = len(shifts)
        worked_count = int(total * worked_ratio)
        for s in shifts[:worked_count]:
            s.worked = True
            s.actualStartTime = s.startTime
            s.actualEndTime = s.endTime
        db.session.commit()
        return shifts

    # Bob’s roster: Carol and David 
    carol_shifts = create_week_of_shifts(roster1.rosterId, staff1.id, date(2025, 9, 22), worked_ratio=1.0)
    david_shifts = create_week_of_shifts(roster1.rosterId, staff2.id, date(2025, 9, 22), worked_ratio=1.0)

    # Alice’s roster: Eve and Ivan
    eve_shifts = create_week_of_shifts(roster2.rosterId, staff3.id, date(2025, 9, 29), worked_ratio=0.75)
    ivan_shifts = create_week_of_shifts(roster2.rosterId, staff4.id, date(2025, 9, 29), worked_ratio=0.5)

    print("\n Shifts created:")
    for s in Shift.query.all():
        status = " Worked" if s.worked else " Not worked"
        print(f"   • Shift {s.shiftId}: Staff {s.staffId} on {s.date} {s.startTime}-{s.endTime} [{status}]")


    print("\n Database seeding complete!\n")
