from flask import Flask, request, jsonify, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///railway.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# User Model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    mobile = db.Column(db.String(15), unique=True, nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    address = db.Column(db.String(200), nullable=False)

# Login Model
class Login(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    role_id = db.Column(db.Integer, db.ForeignKey('role.id'), nullable=False)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

# Role Model
class Role(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(200))

# Customer Model
class Customer(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    mobile = db.Column(db.String(15), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)

# Booking Model
class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    description = db.Column(db.String(200), nullable=False)
    type = db.Column(db.String(50), nullable=False)

# Payment Model
class Payment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    description = db.Column(db.String(200), nullable=False)
    date = db.Column(db.String(20), nullable=False)

# Train Model
class Train(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    number = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    type = db.Column(db.String(50), nullable=False)
    description = db.Column(db.String(200))

# API Routes

# Add a new user
@app.route('/users', methods=['POST'])
def add_user():
    data = request.json
    print(data)
    new_user = User(
        name=data['name'],
        mobile=data['mobile'],
        email=data['email'],
        address=data['address']
    )
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "User added successfully!"})

# Get all users
@app.route('/users', methods=['GET'])
def get_users():
    users = User.query.all()
    return jsonify([{
        "id": u.id,
        "name": u.name,
        "mobile": u.mobile,
        "email": u.email,
        "address": u.address
    } for u in users])

# Add a new train
@app.route('/trains', methods=['POST'])
def add_train():
    data = request.json
    new_train = Train(
        number=data['number'],
        name=data['name'],
        type=data['type'],
        description=data['description']
    )
    db.session.add(new_train)
    db.session.commit()
    return jsonify({"message": "Train added successfully!"})

# Get all trains
@app.route('/trains', methods=['GET'])
def get_trains():
    trains = Train.query.all()
    return jsonify([{
        "id": t.id,
        "number": t.number,
        "name": t.name,
        "type": t.type,
        "description": t.description
    } for t in trains])

# Add a new booking
@app.route('/bookings', methods=['POST'])
def add_booking():
    data = request.json
    new_booking = Booking(
        description=data['description'],
        type=data['type']
    )
    db.session.add(new_booking)
    db.session.commit()
    return jsonify({"message": "Booking added successfully!"})

# Get all bookings
@app.route('/bookings', methods=['GET'])
def get_bookings():
    bookings = Booking.query.all()
    return jsonify([{
        "id": b.id,
        "description": b.description,
        "type": b.type
    } for b in bookings])

# Add a new payment
@app.route('/payments', methods=['POST'])
def add_payment():
    data = request.json
    new_payment = Payment(
        user_id=data['user_id'],
        description=data['description'],
        date=data['date']
    )
    db.session.add(new_payment)
    db.session.commit()
    return jsonify({"message": "Payment added successfully!"})

# Get all payments
@app.route('/payments', methods=['GET'])
def get_payments():
    payments = Payment.query.all()
    return jsonify([{
        "id": p.id,
        "user_id": p.user_id,
        "description": p.description,
        "date": p.date
    } for p in payments])


# Add a new role
@app.route('/roles', methods=['POST'])
def add_role():
    try:
        data = request.json
        if not data or 'name' not in data or 'description' not in data:
            return jsonify({"error": "Missing role name or description"}), 400

        new_role = Role(
            name=data['name'],
            description=data['description']
        )
        db.session.add(new_role)
        db.session.commit()

        return jsonify({"message": "Role added successfully!", "role_id": new_role.id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500


# Get all roles
@app.route('/roles', methods=['GET'])
def get_roles():
    roles = Role.query.all()
    return jsonify([{
        "id": r.id,
        "name": r.name,
        "description": r.description
    } for r in roles])


# Add a new customer
@app.route('/customers', methods=['POST'])
def add_customer():
    try:
        data = request.json
        if not data or 'name' not in data or 'mobile' not in data or 'password' not in data:
            return jsonify({"error": "Missing customer name, mobile, or password"}), 400

        new_customer = Customer(
            name=data['name'],
            mobile=data['mobile'],
            password=data['password']  # Ideally, hash the password before storing
        )
        db.session.add(new_customer)
        db.session.commit()

        return jsonify({"message": "Customer added successfully!", "customer_id": new_customer.id}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

# Get all customers
@app.route('/customers', methods=['GET'])
def get_customers():
    customers = Customer.query.all()
    return jsonify([{
        "id": c.id,
        "name": c.name,
        "mobile": c.mobile
    } for c in customers])


@app.route('/register', methods=['POST'])
def register():
    try:
        data = request.json
        if not data or 'name' not in data or 'mobile' not in data or 'email' not in data or 'address' not in data or 'username' not in data or 'password' not in data or 'role_id' not in data:
            return jsonify({"error": "Missing required fields"}), 400

        hashed_password = data['password']

        # Create User
        new_user = User(
            name=data['name'],
            mobile=data['mobile'],
            email=data['email'],
            address=data['address']
        )
        db.session.add(new_user)
        db.session.commit()

        # Create Login Credentials
        new_login = Login(
            role_id=data['role_id'],
            username=data['username'],
            password=hashed_password
        )
        db.session.add(new_login)
        db.session.commit()

        return jsonify({"message": "User registered successfully!", "user_id": new_user.id}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500

@app.route('/login', methods=['POST'])
def login():
    try:
        data = request.json
        if not data or 'username' not in data or 'password' not in data:
            return jsonify({"error": "Missing username or password"}), 400

        user = Login.query.filter_by(username=data['username']).first()



        if user and user.password == data['password']:
            return jsonify({"message": "Login successful!", "role_id": user.role_id, "username": user.username}), 200
        else:
            return jsonify({"error": "Invalid credentials"}), 401

    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route('/')
def home():
    return render_template("index.html")

# Run Server
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)


    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///railway.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False