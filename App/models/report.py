from App.database import db

class Report(db.Model):
    __tablename__ = 'reports'

    reportId = db.Column(db.Integer, primary_key=True)
    rosterId = db.Column(db.Integer, db.ForeignKey('rosters.rosterId'), nullable=False)
    totalHours = db.Column(db.Float, default=0)
    overtime = db.Column(db.Float, default=0)

    def __init__(self, rosterId, totalHours=0, overtime=0):
        self.rosterId = rosterId
        self.totalHours = totalHours
        self.overtime = overtime

    def get_json(self):
        return {
            "reportId": self.reportId,
            "rosterId": self.rosterId,
            "totalHours": self.totalHours,
            "overtime": self.overtime
        }

    def __repr__(self):
        return f"<Report {self.reportId} | Roster {self.rosterId} | Hours {self.totalHours}>"
