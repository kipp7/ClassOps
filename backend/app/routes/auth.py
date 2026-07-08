from flask import Blueprint, current_app, request, jsonify
from app.models import db, User, EmailCode
from itsdangerous import URLSafeTimedSerializer
from flask_mail import Message
from app import mail
import random
from datetime import datetime, timedelta
from itsdangerous import URLSafeTimedSerializer as Serializer
from werkzeug.security import check_password_hash, generate_password_hash

HASH_PREFIXES = ('scrypt:', 'pbkdf2:')

def verify_user_password(user, password):
    if not user or not password:
        return False

    if user.password.startswith(HASH_PREFIXES):
        return check_password_hash(user.password, password)

    if user.password == password:
        user.password = generate_password_hash(password)
        db.session.commit()
        return True

    return False

def generate_token(user_id, role, expires_sec=3600):
    s = Serializer(current_app.config['SECRET_KEY'])
    return s.dumps({'user_id': user_id, 'role': role})

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    user = User.query.filter_by(username=username).first()
    if verify_user_password(user, password):
        token = generate_token(user.id, user.role)
        return jsonify({'status': 'success', 'message': 'Login successful', 'token': token, 'role': user.role, 'committee_type': user.committee_type, 'name': user.name})
    return jsonify({'status': 'error', 'message': 'Invalid credentials'}), 401

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    name = data.get('name', '')  
    email = data.get('email')
    phone = data.get('phone', '')  # 可选
    
    if not username or not password or not email:
        return jsonify({'status': 'error', 'message': '缺少必填字段'}), 400
    
    if User.query.filter_by(username=username).first():
        return jsonify({'status': 'error', 'message': '用户名已存在'}), 409
    
    if User.query.filter_by(email=email).first():
        return jsonify({'status': 'error', 'message': '邮箱已被使用'}), 409
    
    user = User(
        username=username,
        name=name,
        password=generate_password_hash(password),
        email=email,
        phone=phone,
        role='student'
    )
    db.session.add(user)
    db.session.commit()
    return jsonify({'status': 'success', 'message': '注册成功'})

@auth_bp.route('/set_role', methods=['POST'])
def set_role():
    data = request.json
    username = data.get('username')
    role = data.get('role')
    token = request.headers.get('Authorization')
    token_data = verify_token(token)
    if not token_data or token_data.get('role') != 'admin':
        return jsonify({'status': 'error', 'message': 'No permission'}), 403
    
    user = User.query.filter_by(username=username).first()
    if not user:
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    user.role = role
    db.session.commit()
    return jsonify({'status': 'success', 'message': 'Role updated'})

@auth_bp.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([
        {'id': u.id, 'username': u.username, 'role': u.role, 'committee_type': u.committee_type} for u in users
    ])

# 创建密码重置令牌
def generate_reset_token(user_id):
    serializer = URLSafeTimedSerializer(current_app.config['SECRET_KEY'])
    return serializer.dumps(user_id, salt='password-reset-salt')

# 验证密码重置令牌
def verify_reset_token(token, expiration=3600):  # 令牌有效期1小时
    serializer = URLSafeTimedSerializer(current_app.config['SECRET_KEY'])
    try:
        user_id = serializer.loads(
            token,
            salt='password-reset-salt',
            max_age=expiration
        )
        return user_id
    except:
        return None

# 发送重置密码邮件
def send_reset_email(email, token, username):
    reset_url = f"{current_app.config['FRONTEND_RESET_PASSWORD_URL']}?token={token}"
    msg = Message(
        subject='班务系统 - 密码重置',
        recipients=[email],
        body=f'''尊敬的{username}：

您收到此邮件是因为您请求重置您的班务系统账户密码。请点击以下链接重置密码：

{reset_url}

如果您没有请求重置密码，请忽略此邮件，您的账户将保持不变。

此链接将在1小时后失效。

班务系统团队
'''
    )
    try:
        mail.send(msg)
        return True
    except Exception as e:
        print(f"发送邮件失败: {e}")
        return False

# 找回密码请求接口
@auth_bp.route('/forgot-password', methods=['POST'])
def forgot_password():
    data = request.json
    email = data.get('email')
    
    if not email:
        return jsonify({'status': 'error', 'message': '请提供邮箱地址'}), 400
    
    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({'status': 'error', 'message': '未找到该邮箱关联的账户'}), 404
    
    # 生成重置令牌
    reset_token = generate_reset_token(user.id)
    
    # 发送重置邮件
    if send_reset_email(user.email, reset_token, user.username):
        return jsonify({'status': 'success', 'message': '密码重置链接已发送到您的邮箱'})
    else:
        return jsonify({'status': 'error', 'message': '发送重置邮件失败，请稍后重试'}), 500

# 重置密码接口
@auth_bp.route('/reset-password', methods=['POST'])
def reset_password():
    data = request.json
    token = data.get('token')
    new_password = data.get('password')
    
    if not token or not new_password:
        return jsonify({'status': 'error', 'message': '缺少必填字段'}), 400
    
    # 验证令牌并获取用户ID
    user_id = verify_reset_token(token)
    if not user_id:
        return jsonify({'status': 'error', 'message': '无效或过期的重置链接'}), 400
    
    user = User.query.get(user_id)
    if not user:
        return jsonify({'status': 'error', 'message': '用户不存在'}), 404
    
    user.password = generate_password_hash(new_password)
    db.session.commit()
    
    return jsonify({'status': 'success', 'message': '密码已成功重置'})

@auth_bp.route('/send-email-code', methods=['POST'])
def send_email_code():
    data = request.json
    email = data.get('email')
    if not email:
        return jsonify({'status': 'error', 'message': '请提供邮箱地址'}), 400

    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({'status': 'error', 'message': '未找到该邮箱关联的账户'}), 404

    # 生成6位数字验证码
    code = ''.join([str(random.randint(0, 9)) for _ in range(6)])
    expires_at = datetime.utcnow() + timedelta(minutes=10)

    # 保存到数据库（如有旧的先删掉）
    EmailCode.query.filter_by(email=email).delete()
    db.session.add(EmailCode(email=email, code=code, expires_at=expires_at))
    db.session.commit()

    # 发送邮件
    msg = Message(
        subject='班务系统 - 验证码',
        recipients=[email],
        body=f'您的验证码是：{code}，10分钟内有效。'
    )
    try:
        from app import mail
        mail.send(msg)
        return jsonify({'status': 'success', 'message': '验证码已发送到您的邮箱'})
    except Exception as e:
        print(f"发送邮件失败: {e}")
        return jsonify({'status': 'error', 'message': '发送验证码失败，请稍后重试'}), 500

@auth_bp.route('/reset-password-by-code', methods=['POST'])
def reset_password_by_code():
    data = request.json
    email = data.get('email')
    code = data.get('code')
    new_password = data.get('password')

    if not email or not code or not new_password:
        return jsonify({'status': 'error', 'message': '缺少参数'}), 400

    record = EmailCode.query.filter_by(email=email, code=code).first()
    if not record or record.expires_at < datetime.utcnow():
        return jsonify({'status': 'error', 'message': '验证码无效或已过期'}), 400

    user = User.query.filter_by(email=email).first()
    if not user:
        return jsonify({'status': 'error', 'message': '用户不存在'}), 404

    user.password = generate_password_hash(new_password)
    db.session.commit()

    # 验证码用过即删
    db.session.delete(record)
    db.session.commit()

    return jsonify({'status': 'success', 'message': '密码已重置'})

def verify_token(token, max_age=3600):
    if token and token.startswith('Bearer '):
        token = token.split(' ', 1)[1]
    s = Serializer(current_app.config['SECRET_KEY'])
    try:
        data = s.loads(token, max_age=max_age)
        return data
    except Exception:
        return None

@auth_bp.route('/set_committee_type', methods=['POST'])
def set_committee_type():
    data = request.json
    username = data.get('username')
    committee_type = data.get('committee_type')
    token = request.headers.get('Authorization')
    token_data = verify_token(token)
    if not token_data or token_data.get('role') != 'admin':
        return jsonify({'status': 'error', 'message': 'No permission'}), 403

    user = User.query.filter_by(username=username).first()
    if not user:
        return jsonify({'status': 'error', 'message': 'User not found'}), 404
    user.committee_type = committee_type
    db.session.commit()
    return jsonify({'status': 'success', 'message': 'Committee type updated'})
