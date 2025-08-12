from db import db
from datetime import datetime

class TransactionModel(db.Model):
    __tablename__ = "transactions"

    id = db.Column(db.Integer, primary_key=True)
    transaction_time = db.Column(db.DateTime(timezone=True), default=datetime.now, nullable=False)
    qty = db.Column(db.Integer, nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), unique = False, nullable = False)
    item_id = db.Column(db.Integer, db.ForeignKey("items.id"), unique = False, nullable = False)
    status = db.Column(db.Integer, db.ForeignKey("status.id"), unique = False, nullable = False)
    user = db.relationship("UserModel", back_populates="transactions")
    item = db.relationship("ItemModel", back_populates = "transactions")
    transaction_status = db.relationship("StatusModel", back_populates = "transactions")
