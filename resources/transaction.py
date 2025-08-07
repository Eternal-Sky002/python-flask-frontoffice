from flask.views import MethodView
from flask_smorest import Blueprint, abort
from sqlalchemy.exc import SQLAlchemyError
from flask_jwt_extended import jwt_required, verify_jwt_in_request, get_jwt
from functools import wraps

from models.item import ItemModel
from schemas import TransactionSchema
from models import TransactionModel
from db import db

blp = Blueprint("transcations", __name__, description = "Operations on transactions")

def role_required(required_role):
    def wrapper(fn):
        @wraps(fn)
        def decorator(*args, **kwargs):
            verify_jwt_in_request()
            claims = get_jwt()
            if claims.get("role") != required_role:
                abort(403, message="You do not have access to this resource.")
            return fn(*args, **kwargs)
        return decorator
    return wrapper

@blp.route("/transactions")
class TransactionList(MethodView):
    @jwt_required()
    @blp.doc(security=[{"bearerAuth": []}])
    @blp.response(200, TransactionSchema(many = True))
    def get(self):
        transactions = TransactionModel.query.all()
        return transactions
    
    @jwt_required()
    @role_required("ROLE_USER")
    @blp.doc(security=[{"bearerAuth": []}])
    @blp.arguments(TransactionSchema)
    @blp.response(201, TransactionSchema)
    def post(self, transaction_data):
        transaction = TransactionModel(**transaction_data)
        transaction.status = 1

        item = ItemModel.query.get_or_404(transaction_data["item_id"])

        try:
            db.session.add(transaction)
            db.session.add(item)
            db.session.commit()
        except SQLAlchemyError:
            abort(500, message = "An error occured while inserting the transaction.")

        return transaction, 201

@blp.route("/transactions/payment/<int:transaction_id>/<int:status>")
class Payment(MethodView):

    @jwt_required()
    @role_required("ROLE_USER")
    @blp.doc(security=[{"bearerAuth": []}])
    @blp.response(201, TransactionSchema)
    def put(self, transaction_id, status):
        transaction = TransactionModel.query.get_or_404(transaction_id)

        if(status == 2):
            transaction.status = status

            item = ItemModel.query.get_or_404(transaction.item_id)
            item.qty -= transaction.qty
        else:
            transaction.status = status
            item = ItemModel.query.get_or_404(transaction.item_id)
            
        try:
            db.session.add(transaction)
            db.session.add(item)
            db.session.commit()
        except SQLAlchemyError:
            abort(500, message = "An error occured while inserting the transaction.")

        return transaction, 201