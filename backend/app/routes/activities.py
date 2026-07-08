from flask import Blueprint, request, jsonify
from app.models import db, Activity
import json

activities_bp = Blueprint('activities', __name__)

@activities_bp.route('/activities', methods=['GET'])
def get_activities():
    activities = Activity.query.order_by(Activity.startTime.desc()).all()
    return jsonify([
        {
            'id': a.id,
            'title': a.title or "",
            'description': a.description or "",
            'location': a.location or "",
            'startTime': a.startTime or "",
            'endTime': a.endTime or "",
            'registrationLink': a.registrationLink or "",
            'attachments': json.loads(a.attachments) if a.attachments else []
        } for a in activities
    ])

@activities_bp.route('/activities/<int:activity_id>', methods=['DELETE'])
def delete_activity(activity_id):
    activity = Activity.query.get(activity_id)
    if not activity:
        return jsonify({'status': 'error', 'message': 'Activity not found'}), 404
    db.session.delete(activity)
    db.session.commit()
    return jsonify({'status': 'success', 'message': 'Activity deleted'})

@activities_bp.route('/activities', methods=['POST'])
def create_activity():
    data = request.get_json()
    title = data.get('title')
    description = data.get('description')
    location = data.get('location')
    startTime = data.get('startTime')
    endTime = data.get('endTime')
    registrationLink = data.get('registrationLink')
    attachments = data.get('attachments', [])

    if not all([title, description, location, startTime, endTime]):
        return jsonify({'status': 'error', 'message': 'Missing fields'}), 400

    activity = Activity(
        title=title,
        description=description,
        location=location,
        startTime=startTime,
        endTime=endTime,
        registrationLink=registrationLink,
        attachments=json.dumps(attachments)
    )
    db.session.add(activity)
    db.session.commit()
    return jsonify({'status': 'success', 'message': 'Activity created'}) 