from flask import Blueprint, request, jsonify
from app.models import db, Notice, NoticeCategory

notices_bp = Blueprint('notices', __name__)

@notices_bp.route('/notices', methods=['POST'])
def create_notice():
    data = request.get_json()
    title = data.get('title')
    content = data.get('content')
    category = data.get('category')

    if not all([title, content, category]):
        return jsonify({'status': 'error', 'message': 'Missing fields'}), 400

    notice = Notice(title=title, content=content, category=category)
    db.session.add(notice)
    db.session.commit()

    return jsonify({'status': 'success', 'message': 'Notice created'})

@notices_bp.route('/notices', methods=['GET'])
def get_notices():
    notices = Notice.query.order_by(Notice.timestamp.desc()).all()
    return jsonify([{
        'id': n.id,
        'title': n.title,
        'content': n.content,
        'category': n.category,
        'timestamp': n.timestamp.isoformat()
    } for n in notices])

# 公告分类API
@notices_bp.route('/notice_categories', methods=['GET'])
def get_notice_categories():
    categories = NoticeCategory.query.order_by(NoticeCategory.id).all()
    return jsonify([{'id': c.id, 'name': c.name} for c in categories])

@notices_bp.route('/notice_categories', methods=['POST'])
def add_notice_category():
    data = request.get_json()
    name = data.get('name', '').strip()
    if not name:
        return jsonify({'status': 'error', 'error': '分类名不能为空'}), 400
    if NoticeCategory.query.filter_by(name=name).first():
        return jsonify({'status': 'error', 'error': '分类已存在'}), 400
    category = NoticeCategory(name=name)
    db.session.add(category)
    db.session.commit()
    return jsonify({'status': 'success', 'id': category.id})

@notices_bp.route('/notice_categories/<int:category_id>', methods=['DELETE'])
def delete_notice_category(category_id):
    category = NoticeCategory.query.get(category_id)
    if not category:
        return jsonify({'status': 'error', 'error': '分类不存在'}), 404
    db.session.delete(category)
    db.session.commit()
    return jsonify({'status': 'success'})

@notices_bp.route('/notices/<int:notice_id>', methods=['DELETE'])
def delete_notice(notice_id):
    notice = Notice.query.get(notice_id)
    if not notice:
        return jsonify({'status': 'error', 'error': '公告不存在'}), 404
    db.session.delete(notice)
    db.session.commit()
    return jsonify({'status': 'success', 'message': 'Notice deleted'})
