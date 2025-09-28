from App.models import Roster
from App.database import db

def create_roster(weekStartDate, weekEndDate, adminId): #Admin creates a new roster for a given week
    new_roster = Roster(weekStartDate=weekStartDate, weekEndDate=weekEndDate, adminId=adminId)
    db.session.add(new_roster)
    db.session.commit()
    return new_roster

def get_roster(rosterId): #retrieve a single roster by ID
    return db.session.get(Roster, rosterId)

def get_all_rosters():  #retrieve all rosters
    return db.session.scalars(db.select(Roster)).all()

def get_all_rosters_json(): #return all rosters as JSON
    rosters = get_all_rosters()
    if not rosters:
        return []
    return [r.get_json() for r in rosters]  

def delete_roster(rosterId): #delete a roster by ID
    roster = get_roster(rosterId)
    if roster:
        db.session.delete(roster)
        db.session.commit()
        return True
    return False
