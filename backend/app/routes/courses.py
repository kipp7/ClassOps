from flask import Blueprint, request, jsonify
from app.models import db, Course, User

courses_bp = Blueprint('courses', __name__)

@courses_bp.route('/courses', methods=['GET'])
def get_courses():
    courses = Course.query.all()
    result = []
    for c in courses:
        result.append({
            'id': c.id,
            'course_code': c.course_code,
            'name': c.name,
            'credit': c.credit,
            'teacher_id': c.teacher_id,
            'teacher_name': c.teacher.name if c.teacher else '',
            'description': c.description
        })
    return jsonify(result)

@courses_bp.route('/courses/<int:id>', methods=['GET'])
def get_course(id):
    c = Course.query.get_or_404(id)
    return jsonify({
        'id': c.id,
        'course_code': c.course_code,
        'name': c.name,
        'credit': c.credit,
        'teacher_id': c.teacher_id,
        'teacher_name': c.teacher.name if c.teacher else '',
        'description': c.description
    })

@courses_bp.route('/courses', methods=['POST'])
def create_course():
    data = request.json
    course = Course(
        course_code=data['course_code'],
        name=data['name'],
        credit=data['credit'],
        teacher_id=data['teacher_id'],
        description=data.get('description', '')
    )
    db.session.add(course)
    db.session.commit()
    return jsonify({'message': '课程创建成功', 'id': course.id}), 201

@courses_bp.route('/courses/<int:id>', methods=['PUT'])
def update_course(id):
    course = Course.query.get_or_404(id)
    data = request.json
    course.course_code = data.get('course_code', course.course_code)
    course.name = data.get('name', course.name)
    course.credit = data.get('credit', course.credit)
    course.teacher_id = data.get('teacher_id', course.teacher_id)
    course.description = data.get('description', course.description)
    db.session.commit()
    return jsonify({'message': '课程信息已更新'})

@courses_bp.route('/courses/<int:id>', methods=['DELETE'])
def delete_course(id):
    course = Course.query.get_or_404(id)
    db.session.delete(course)
    db.session.commit()
    return jsonify({'message': '课程已删除'}) 