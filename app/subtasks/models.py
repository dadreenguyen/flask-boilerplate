# -*- coding: utf-8 -*-
# @Author: ubuntu
# @Date:   2021-04-23 05:42:56
# @Last Modified by:   whisky
# @Last Modified time: 2021-05-03 17:57:14


from bcrypt import gensalt, hashpw
#from flask_login import UserMixin
from datetime import datetime
from sqlalchemy import (
    Integer,
    BINARY,
    DateTime,
    String,
    Text
    )
from app import db

class SubTasks(db.Model):
    """
    SubTask model
    """

    __tablename__ = 'subtasks'

    id              = db.Column(Integer, primary_key=True)
    task_id         = db.Column(Integer, nullable=False)
    user_id         = db.Column(Integer, nullable=False)
    name            = db.Column(String(100), nullable=False)
    description     = db.Column(Text, nullable=False)
    create_at       = db.Column(DateTime, default=datetime.utcnow)
    update_at       = db.Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    due_date        = db.Column(DateTime, default=datetime.utcnow, nullable=False)
    status          = db.Column(Integer, nullable=False)

    def __init__(self, subtask_data):
        for key, value in subtask_data.items():
            setattr(self, key, value)

    def __repr__(self):
        return str(self.id)


#@login_manager.user_loader
#def user_loader(id):
#    return User.query.filter_by(id=id).first()


#@login_manager.request_loader
#def request_loader(request):
#    username = request.form.get('username')
#    user = User.query.filter_by(username=username).first()
#    return user if user else None
