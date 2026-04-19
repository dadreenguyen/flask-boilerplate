# -*- coding: utf-8 -*-
# @Author: ubuntu
# @Date:   2021-04-23 05:50:17
# @Last Modified by:   whisky
# @Last Modified time: 2021-05-03 18:09:10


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
from app.subtasks import blueprint
from app.subtasks.models import SubTasks
from app.utils import responses


@blueprint.route('/', methods=['POST'], strict_slashes=False)
def create_subtask():
    """
    Create Tasks function
    """
    subtask_info = {}

    try:
        data = request.json

        subtask_info['name'] = data['name']
        subtask_info['description'] = data['description']
        subtask_info['due_date'] = data['due_date']
        subtask_info['status'] = data['status']
        subtask_info['user_id'] = data['user_id']
        subtask_info['task_id'] = data['task_id']
    except:
        return jsonify(responses.BAD_REQUEST), 400

    try:
        subtask_entity = SubTasks(subtask_info)
        db.session.add(subtask_entity)
        db.session.commit()

        subtask_info['id'] = subtask_entity.id
        subtask_info['due_date'] = subtask_entity.due_date
    except Exception as e:
        app.logger.error(str(e))
        return jsonify(responses.SERVER_ERR), 500

    return jsonify(responses.created(
            "Tasks created sucessfully",
            subtask_info
        ))
