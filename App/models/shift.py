from App.database import db

class Shift(db.Model):
    __tablename__ = 'shifts'

    shiftId = db.Column(db.Integer, primary_key=True)
    rosterId = db.Column(db.Integer, db.ForeignKey('rosters.rosterId'), nullable=False)
    staffId = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    date = db.Column(db.Date, nullable=False)
    startTime = db.Column(db.Time, nullable=False)
    endTime = db.Column(db.Time, nullable=False)
    worked = db.Column(db.Boolean, default=False)
    actualStartTime = db.Column(db.Time, nullable=True)
    actualEndTime = db.Column(db.Time, nullable=True)

    def __init__(self, rosterId, staffId, date, startTime, endTime):
        self.rosterId = rosterId
        self.staffId = staffId
        self.date = date
        self.startTime = startTime
        self.endTime = endTime

    def get_json(self):
        return {
            "shiftId": self.shiftId,
            "rosterId": self.rosterId,
            "staffId": self.staffId,
            "date": str(self.date),
            "scheduledStart": str(self.startTime),
            "scheduledEnd": str(self.endTime),
            "worked": self.worked,
            "actualStart": str(self.actualStartTime) if self.actualStartTime else None,
            "actualEnd": str(self.actualEndTime) if self.actualEndTime else None,
        }


    def __repr__(self):
        return f"<Shift {self.shiftId} | Staff {self.staffId} | {self.date} {self.startTime}-{self.endTime}>"
