from flask import Blueprint, jsonify, request
from models import Question
from app import db

api = Blueprint("api", __name__)

# Keep track of user progress
user_coins = 0
user_buildings = []

@api.route("/quests", methods=["GET"])
def get_quests():
    questions = Question.query.all()
    questions_list = []
    for q in questions:
        questions_list.append({
            "id": q.id,
            "question": q.question,
            "options": [q.option1, q.option2, q.option3],
            "answer": q.answer,
            "coins": q.coins,
            "difficulty": q.difficulty
        })
    return jsonify(questions_list)

@api.route("/answer", methods=["POST"])
def submit_answer():
    global user_coins
    data = request.json
    question_id = data.get("id")
    selected = data.get("selected")

    question = Question.query.get(question_id)
    if question and selected == question.answer:
        user_coins += question.coins
        correct = True
    else:
        correct = False

    return jsonify({"correct": correct, "coins": user_coins})

@api.route("/build", methods=["POST"])
def build_construction():
    global user_coins, user_buildings
    data = request.json
    building_name = data.get("name")
    cost = data.get("cost", 10)

    if user_coins >= cost:
        user_coins -= cost
        user_buildings.append(building_name)
        success = True
    else:
        success = False

    return jsonify({"success": success, "coins": user_coins, "buildings": user_buildings})
