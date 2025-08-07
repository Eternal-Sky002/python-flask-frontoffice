from db import db

class StatusModel(db.Model):
    __tablename__ = "status"

    id = db.Column(db.Integer, primary_key=True)
    nama_status = db.Column(db.String(255), nullable=False)
    # transactions = db.relationship("TransactionModel", back_populates = "status")