from werkzeug.security import check_password_hash, generate_password_hash
from App.database import db

class User(db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), nullable=False, unique=True)
    password = db.Column(db.String(256), nullable=False)
    userType = db.Column(db.String(10), nullable=False)  # "Admin" or "Staff"

    # Relationships
    rosters = db.relationship(
        'Roster', backref='admin', lazy=True,
        foreign_keys='Roster.adminId'
    )
    shifts = db.relationship(
        'Shift', backref='staff', lazy=True,
        foreign_keys='Shift.staffId'
    )

    def __init__(self, username, password, userType):
        self.username = username
        self.set_password(password)
        self.userType = userType  # must be "Admin" or "Staff"

    def set_password(self, password): #create hashed password
        self.password = generate_password_hash(password)
    
    def check_password(self, password): #check hashed password
        return check_password_hash(self.password, password)

    def get_json(self):
        return {
            'id': self.id,
            'username': self.username,
            'userType': self.userType
        }

    def __repr__(self):
        return f"<User {self.id} | {self.username} | {self.userType}>"

