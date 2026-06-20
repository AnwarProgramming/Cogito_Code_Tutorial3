from database import db
from flask_security import UserMixin, RoleMixin

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String(150), unique = True, nullable = False)
    password = db.Column(db.String(150), nullable = False)
    email = db.Column(db.String(150), unique = True, nullable = False)
    active = db.Column(db.Boolean(), default = True)

    fs_uniquifier = db.Column(db.String(255), unique = True, nullable = False) 
    fs_token_uniquifier = db.Column(db.String(255), unique = True, nullable = False)

    roles = db.relationship('Role', secondary = 'user_role', backref=db.backref('users', lazy='dynamic'))

    def __repr__(self):
        return f'<User {self.username}>'

class Role(db.Model, RoleMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), unique = True, nullable = False)
    description = db.Column(db.String(150), nullable = True)

    def __repr__(self):
        return f'<Role {self.name}>'

class UserRole(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'))
    
    def __repr__(self):
        return f'<UserRole user_id={self.user_id} role_id={self.role_id}>'
    

class Product(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String(255), nullable = False)
    description =db.Column(db.String(455), nullable = True)
    price = db.Column(db.Float, nullable = False)
    stock = db.Column(db.Integer, nullable = False)

    def __repr__(self):
        return f'<Product {self.name}>'