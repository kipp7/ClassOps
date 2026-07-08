from flask import Blueprint, request, jsonify, send_file
from app.models import db, AttendanceApplication, Notice, MonitorList
import io
import csv
from datetime import datetime, date

attendance_bp = Blueprint('attendance', __name__)

@attendance_bp.route('/applications', methods=['GET'])
def get_applications():
    status = request.args.get('status')
    query = AttendanceApplication.query
    if status:
        query = query.filter_by(status=status)
    apps = query.all()
    return jsonify([
        {
            'id': a.id,
            'studentId': a.student_id,
            'studentName': a.student_name,
            'type': a.type,
            'reason': a.reason,
            'startDate': a.start_date.strftime('%Y-%m-%d'),
            'endDate': a.end_date.strftime('%Y-%m-%d'),
            'status': a.status
        } for a in apps
    ])

@attendance_bp.route('/acknowledge', methods=['POST'])
def acknowledge_application():
    data = request.json
    app_id = data.get('id')
    app = AttendanceApplication.query.get(app_id)
    if app:
        app.status = 'acknowledged'
        db.session.commit()
        return jsonify({'status': 'success'})
    return jsonify({'status': 'error', 'message': 'Not found'}), 404

@attendance_bp.route('/approve', methods=['POST'])
def approve_application():
    data = request.json
    app_id = data.get('id')
    action = data.get('action')  # 'approve' or 'reject'
    app = AttendanceApplication.query.get(app_id)
    if not app:
        return jsonify({'status': 'error', 'message': 'Not found'}), 404
    if action == 'approve':
        app.status = 'approved'
    elif action == 'reject':
        app.status = 'rejected'
    else:
        return jsonify({'status': 'error', 'message': 'Invalid action'}), 400
    db.session.commit()
    return jsonify({'status': 'success'})

@attendance_bp.route('/export', methods=['GET'])
def export_attendance():
    output = io.StringIO()
    writer = csv.writer(output)
    writer.writerow(['ID', '学号', '姓名', '类型', '理由', '开始日期', '结束日期', '状态', '创建时间'])
    for a in AttendanceApplication.query.all():
        writer.writerow([
            a.id, a.student_id, a.student_name, a.type, a.reason or '',
            a.start_date.strftime('%Y-%m-%d'), a.end_date.strftime('%Y-%m-%d'), a.status, a.created_at.strftime('%Y-%m-%d %H:%M')
        ])
    output.seek(0)
    return send_file(
        io.BytesIO(output.getvalue().encode('utf-8-sig')),
        mimetype='text/csv',
        as_attachment=True,
        download_name=f"attendance_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    )

@attendance_bp.route('/notice', methods=['POST'])
def publish_attendance_notice():
    data = request.get_json()
    title = data.get('title')
    content = data.get('content')
    notice = Notice(
        title=title,
        content=content,
        category='attendance'
    )
    db.session.add(notice)
    db.session.commit()
    return jsonify({'status': 'success', 'message': '通知已发布'})

@attendance_bp.route('/attendance_notices', methods=['GET'])
def get_attendance_notices():
    notices = Notice.query.filter_by(category='attendance').order_by(Notice.timestamp.desc()).all()
    return jsonify([
        {
            'id': n.id,
            'title': n.title,
            'content': n.content,
            'timestamp': n.timestamp.strftime('%Y-%m-%d %H:%M')
        } for n in notices
    ])

@attendance_bp.route('/inform', methods=['POST'])
def inform_leave():
    data = request.get_json()
    start_date = data.get('start_date')
    end_date = data.get('end_date')
    reason = data.get('reason')
    student_id = data.get('studentId')
    student_name = data.get('studentName')
    from app.models import AttendanceApplication, db
    # 兼容老前端参数
    if not start_date and 'date' in data:
        start_date = data.get('date')
        end_date = start_date
    # 校验
    if not (start_date and end_date and student_id and student_name):
        return jsonify({'status': 'error', 'message': '缺少参数'}), 400
    try:
        start_date_obj = datetime.strptime(start_date, '%Y-%m-%d').date()
        end_date_obj = datetime.strptime(end_date, '%Y-%m-%d').date()
    except Exception:
        return jsonify({'status': 'error', 'message': '日期格式错误，应为YYYY-MM-DD'}), 400
    if start_date_obj > end_date_obj:
        return jsonify({'status': 'error', 'message': '开始日期不能晚于结束日期'}), 400
    app = AttendanceApplication(
        student_id=student_id,
        student_name=student_name,
        type='leave',
        reason=reason,
        start_date=start_date_obj,
        end_date=end_date_obj,
        status='pending'
    )
    db.session.add(app)
    db.session.commit()
    return jsonify({'status': 'success', 'message': '请假已告知'})

@attendance_bp.route('/current_monitor', methods=['GET'])
def get_current_monitor():
    monitors = MonitorList.query.order_by(MonitorList.order_num).all()
    if not monitors:
        return jsonify({'error': '无班干名单'}), 404
    week_num = date.today().isocalendar()[1]
    idx = (week_num - 1) % len(monitors)
    monitor = monitors[idx]
    return jsonify({
        'name': monitor.name,
        'student_id': monitor.student_id
    })

def is_current_monitor(student_id):
    monitors = MonitorList.query.order_by(MonitorList.order_num).all()
    if not monitors:
        return False
    week_num = date.today().isocalendar()[1]
    idx = (week_num - 1) % len(monitors)
    return monitors[idx].student_id == student_id

@attendance_bp.route('/monitor_list/batch', methods=['POST'])
def batch_update_monitor_list():
    data = request.get_json()  # 应为[{name, student_id}, ...]
    MonitorList.query.delete()
    db.session.commit()
    for idx, item in enumerate(data):
        monitor = MonitorList(name=item['name'], student_id=item['student_id'], order_num=idx+1)
        db.session.add(monitor)
    db.session.commit()
    return jsonify({'status': 'success', 'message': '名单已更新'})
