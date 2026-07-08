from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Notice(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    content = db.Column(db.Text, nullable=False)
    category = db.Column(db.String(64), nullable=False)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

class Activity(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(128), nullable=False)
    startTime = db.Column(db.String(64), nullable=False)  # ISO格式字符串
    endTime = db.Column(db.String(64), nullable=False)    # ISO格式字符串
    registrationLink = db.Column(db.String(256))
    attachments = db.Column(db.Text)  # 存储JSON字符串，保存附件URL列表

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    name = db.Column(db.String(64), nullable=False, default='')
    email = db.Column(db.String(128), unique=True, nullable=False)
    phone = db.Column(db.String(20))
    role = db.Column(db.String(16), default='student')  # student, committee, admin
    committee_type = db.Column(db.String(32), default='none')

class AttendanceApplication(db.Model):
    __tablename__ = 'attendance_application'

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.String(20), nullable=False, comment='学号')
    student_name = db.Column(db.String(50), nullable=False, comment='学生姓名')
    type = db.Column(db.String(20), nullable=False, comment='申请类型：leave-请假')
    reason = db.Column(db.Text, comment='请假原因')
    start_date = db.Column(db.Date, nullable=False, comment='请假开始日期')
    end_date = db.Column(db.Date, nullable=False, comment='请假结束日期')
    status = db.Column(db.String(20), nullable=False, default='pending', comment='状态：pending-待处理, acknowledged-已确认, approved-已批准, rejected-已拒绝')
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.now, comment='创建时间')
    updated_at = db.Column(db.DateTime, nullable=False, default=datetime.now, onupdate=datetime.now, comment='更新时间')

    def __repr__(self):
        return f'<AttendanceApplication {self.student_name} {self.start_date}~{self.end_date}>'

class EmailCode(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(128), nullable=False)
    code = db.Column(db.String(8), nullable=False)
    expires_at = db.Column(db.DateTime, nullable=False)
    created_at = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)

class Course(db.Model):
    __tablename__ = 'course'
    id = db.Column(db.Integer, primary_key=True)
    course_code = db.Column(db.String(32), unique=True, nullable=False)
    name = db.Column(db.String(128), nullable=False)
    credit = db.Column(db.Float, nullable=False)
    teacher_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    description = db.Column(db.Text)

    teacher = db.relationship('User', backref='courses', foreign_keys=[teacher_id])

class Enrollment(db.Model):
    __tablename__ = 'enrollment'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    course_id = db.Column(db.Integer, db.ForeignKey('course.id'), nullable=False)
    __table_args__ = (
        db.UniqueConstraint('student_id', 'course_id', name='uq_enrollment_student_course'),
    )

    student = db.relationship('User', foreign_keys=[student_id])
    course = db.relationship('Course', foreign_keys=[course_id])

class NoticeCategory(db.Model):
    __tablename__ = 'notice_category'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(32), unique=True, nullable=False)
    create_time = db.Column(db.DateTime, default=db.func.current_timestamp())
    update_time = db.Column(db.DateTime, default=db.func.current_timestamp(), onupdate=db.func.current_timestamp())

class MonitorList(db.Model):
    __tablename__ = 'monitor_list'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    student_id = db.Column(db.String(20), nullable=False)
    order_num = db.Column(db.Integer, nullable=False)
