from flask.views import MethodView
from flask_smorest import Blueprint, abort
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from flask_jwt_extended import jwt_required

from db import db
from models import StoreModel
from schemas import StoreSchema, StoreUpdateSchema


blp = Blueprint("Stores", __name__, description="Operations on stores")


@blp.route("/stores/<string:store_id>")
class Store(MethodView):
    @jwt_required()
    @blp.response(200, StoreSchema)
    @blp.doc(security=[{"bearerAuth": []}])
    def get(self, store_id):
        store = StoreModel.query.get_or_404(store_id)
        return store