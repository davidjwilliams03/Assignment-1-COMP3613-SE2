from App.models import Shift
from App.database import db

def create_shift(rosterId, staffId, date, startTime, endTime):  #create a shift for a staff member under a roster
    new_shift = Shift(rosterId=rosterId, staffId=staffId, date=date, startTime=startTime, endTime=endTime)
    db.session.add(new_shift)
    db.session.commit()
    return new_shift

def get_shift(shiftId): #retrieve a shift by ID
    return db.session.get(Shift, shiftId)

def get_all_shifts(): #retrieve all shifts
    return db.session.scalars(db.select(Shift)).all()

def get_all_shifts_json(): #return all shifts as JSON
    shifts = get_all_shifts()
    if not shifts:
        return []
    return [s.get_json() for s in shifts]

def delete_shift(shiftId): #delete a shift by ID
    shift = get_shift(shiftId)
    if shift:
        db.session.delete(shift)
        db.session.commit()
        return True
    return False

def get_shifts_for_staff(staff_id): #retrieve all shifts for a given staff member
    shifts = db.session.scalars(db.select(Shift).filter_by(staffId=staff_id)).all()
    return shifts

def get_shifts_for_staff_in_roster(staff_id, roster_id):  #retrieve all shifts for a staff member in a specific roster (week)
    shifts = db.session.scalars(
        db.select(Shift).filter_by(staffId=staff_id, rosterId=roster_id)
    ).all()
    return shifts