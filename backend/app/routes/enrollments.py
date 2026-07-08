from flask import Blueprint, request, jsonify
from app.models import db, Enrollment, Course, User

enrollments_bp = Blueprint('enrollments', __name__)

@enrollments_bp.route('/enrollments', methods=['POST'])
def enroll_course():
    data = request.json
    student_id = data['student_id']
    course_id = data['course_id']
    # 检查是否已选
    exists = Enrollment.query.filter_by(student_id=student_id, course_id=course_id).first()
    if exists:
        return jsonify({'message': '已选该课程'}), 400
    enrollment = Enrollment(student_id=student_id, course_id=course_id)
    db.session.add(enrollment)
    db.session.commit()
    return jsonify({'message': '选课成功'})

@enrollments_bp.route('/enrollments', methods=['DELETE'])
def drop_course():
    data = request.json
    student_id = data['student_id']
    course_id = data['course_id']
    enrollment = Enrollment.query.filter_by(student_id=student_id, course_id=course_id).first()
    if not enrollment:
        return jsonify({'message': '未选该课程'}), 400
    db.session.delete(enrollment)
    db.session.commit()
    return jsonify({'message': '退课成功'})

@enrollments_bp.route('/enrollments', methods=['GET'])
def get_enrollments():
    student_id = request.args.get('student_id')
    course_id = request.args.get('course_id')
    if student_id:
        enrollments = Enrollment.query.filter_by(student_id=student_id).all()
        result = []
        for e in enrollments:
            result.append({
                'course_id': e.course_id,
                'course_name': e.course.name if e.course else ''
            })
        return jsonify(result)
    elif course_id:
        enrollments = Enrollment.query.filter_by(course_id=course_id).all()
        result = []
        for e in enrollments:
            result.append({
                'student_id': e.student_id,
                'student_name': e.student.name if e.student else ''
            })
        return jsonify(result)
    else:
        return jsonify({'message': '请提供student_id或course_id'}), 400 