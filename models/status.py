from db import db

class StatusModel(db.Model):
    __tablename__ = "status"

    id = db.Column(db.Integer, primary_key = True)
    nama_status = db.Column(db.String(80), unique = False, nullable = False)
    
    transactions = db.relationship("TransactionModel", back_populates = "transaction_status")