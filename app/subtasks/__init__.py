# -*- coding: utf-8 -*-
# @Author: ubuntu
# @Date:   2021-04-23 05:49:40
# @Last Modified by:   whisky
# @Last Modified time: 2021-05-03 15:49:59


from flask import Blueprint


blueprint = Blueprint(
    'subtasksblueprint',
    __name__,
    url_prefix='/subtasks'
)
