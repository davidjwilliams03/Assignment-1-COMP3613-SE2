from App.database import db

class Roster(db.Model):
    __tablename__ = 'rosters'

    rosterId = db.Column(db.Integer, primary_key=True)
    weekStartDate = db.Column(db.Date, nullable=False)
    weekEndDate = db.Column(db.Date, nullable=False)

    adminId = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    shifts = db.relationship('Shift', backref='roster', cascade='all, delete-orphan')
    report = db.relationship('Report', backref='roster', uselist=False, cascade='all, delete-orphan')

    def __init__(self, weekStartDate, weekEndDate, adminId):
        self.weekStartDate = weekStartDate
        self.weekEndDate = weekEndDate
        self.adminId = adminId

    def get_json(self):
        return {
            "rosterId": self.rosterId,
            "weekStartDate": str(self.weekStartDate),
            "weekEndDate": str(self.weekEndDate),
            "adminId": self.adminId
        }

    def __repr__(self):
        return f"<Roster {self.rosterId} | {self.weekStartDate} to {self.weekEndDate} | Admin {self.adminId}>"

