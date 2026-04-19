# -*- coding: utf-8 -*-
# @Author: ubuntu
# @Date:   2021-04-23 05:50:17
# @Last Modified by:   whisky
# @Last Modified time: 2021-05-03 18:02:59


import secrets
from bcrypt import checkpw, hashpw, gensalt
from flask import jsonify, render_template, redirect, request, url_for
#from flask_login import (
#    current_user,
#    login_required,
#    login_user,
#    logout_user
#)

from hashlib import sha256
from app import app, db, login_manager
from app.tasks import blueprint
from app.tasks.models import Tasks
from app.utils import responses

@blueprint.route('/', methods=['POST'], strict_slashes=False)
def create_task():
    """
    Create Tasks function
    """
    task_info = {}

    try:
        data = request.json

        task_info['user_id'] = data['user_id']
        task_info['name'] = data['name']
        task_info['description'] = data['description']
        task_info['due_date'] = data['due_date']
        task_info['status'] = data['status']
    except:
        return jsonify(responses.BAD_REQUEST), 400

    try:
        task_entity = Tasks(task_info)
        db.session.add(task_entity)
        db.session.commit()

        task_info['id'] = task_entity.id
        task_info['due_date'] = task_entity.due_date
    except Exception as e:
        app.logger.error(str(e))
        return jsonify(responses.SERVER_ERR), 500

    return jsonify(responses.created(
            "Tasks created sucessfully",
            task_info
        ))

