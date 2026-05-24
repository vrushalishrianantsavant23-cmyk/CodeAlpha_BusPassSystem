from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, send_file
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3
import uuid
import qrcode
import io
import base64
from datetime import datetime, timedelta
import os
from functools import wraps
import json

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'

# Database initialization
def init_db():
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            is_admin BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Routes table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS routes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            route_name TEXT NOT NULL,
            origin TEXT NOT NULL,
            destination TEXT NOT NULL,
            departure_time TEXT NOT NULL,
            arrival_time TEXT NOT NULL,
            base_price REAL NOT NULL,
            total_seats INTEGER NOT NULL,
            available_seats INTEGER NOT NULL,
            bus_number TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Bookings table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticket_id TEXT UNIQUE NOT NULL,
            user_id INTEGER NOT NULL,
            route_id INTEGER NOT NULL,
            passenger_name TEXT NOT NULL,
            passenger_phone TEXT NOT NULL,
            seat_number INTEGER NOT NULL,
            booking_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            travel_date TEXT NOT NULL,
            price REAL NOT NULL,
            status TEXT DEFAULT 'confirmed',
            qr_code TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (route_id) REFERENCES routes (id)
        )
    ''')
    
    conn.commit()
    conn.close()

def populate_sample_data():
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    
    # Check if admin user exists
    cursor.execute('SELECT id FROM users WHERE username = ?', ('admin',))
    if not cursor.fetchone():
        admin_password = generate_password_hash('admin123')
        cursor.execute('''
            INSERT INTO users (username, email, password_hash, is_admin)
            VALUES (?, ?, ?, ?)
        ''', ('admin', 'admin@buspass.com', admin_password, True))
    
    # Check if sample routes exist
    cursor.execute('SELECT COUNT(*) FROM routes')
    if cursor.fetchone()[0] == 0:
        sample_routes = [
            ('Express Route 1', 'New York', 'Boston', '08:00', '12:00', 45.00, 40, 40, 'BUS001'),
            ('Express Route 2', 'Boston', 'New York', '14:00', '18:00', 45.00, 40, 40, 'BUS002'),
            ('City Connect', 'New York', 'Philadelphia', '09:30', '12:30', 35.00, 35, 35, 'BUS003'),
            ('Metro Link', 'Philadelphia', 'Washington DC', '15:00', '18:30', 40.00, 45, 45, 'BUS004'),
            ('Coastal Express', 'New York', 'Miami', '20:00', '14:00+1', 120.00, 50, 50, 'BUS005'),
            ('Mountain Route', 'Denver', 'Salt Lake City', '07:00', '15:00', 85.00, 30, 30, 'BUS006')
        ]
        
        cursor.executemany('''
            INSERT INTO routes (route_name, origin, destination, departure_time, arrival_time, base_price, total_seats, available_seats, bus_number)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', sample_routes)
    
    conn.commit()
    conn.close()

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        
        conn = sqlite3.connect('bus_booking.db')
        cursor = conn.cursor()
        cursor.execute('SELECT is_admin FROM users WHERE id = ?', (session['user_id'],))
        user = cursor.fetchone()
        conn.close()
        
        if not user or not user[0]:
            flash('Access denied. Admin privileges required.', 'error')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

def generate_ticket_id():
    return str(uuid.uuid4()).upper()[:8]

def generate_qr_code(ticket_data):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(ticket_data)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    img_buffer = io.BytesIO()
    img.save(img_buffer, format='PNG')
    img_buffer.seek(0)
    
    return base64.b64encode(img_buffer.getvalue()).decode()

def calculate_dynamic_price(base_price, available_seats, total_seats):
    occupancy_rate = (total_seats - available_seats) / total_seats
    
    if occupancy_rate >= 0.8:  # 80% or more occupied
        multiplier = 1.5
    elif occupancy_rate >= 0.6:  # 60-79% occupied
        multiplier = 1.3
    elif occupancy_rate >= 0.4:  # 40-59% occupied
        multiplier = 1.1
    else:  # Less than 40% occupied
        multiplier = 1.0
    
    return round(base_price * multiplier, 2)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        if len(password) < 6:
            flash('Password must be at least 6 characters long.', 'error')
            return render_template('register.html')
        
        conn = sqlite3.connect('bus_booking.db')
        cursor = conn.cursor()
        
        # Check if user already exists
        cursor.execute('SELECT id FROM users WHERE username = ? OR email = ?', (username, email))
        if cursor.fetchone():
            flash('Username or email already exists.', 'error')
            conn.close()
            return render_template('register.html')
        
        password_hash = generate_password_hash(password)
        cursor.execute('''
            INSERT INTO users (username, email, password_hash)
            VALUES (?, ?, ?)
        ''', (username, email, password_hash))
        
        conn.commit()
        conn.close()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('login'))
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('bus_booking.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, password_hash, is_admin FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        
        if user and check_password_hash(user[1], password):
            session['user_id'] = user[0]
            session['username'] = username
            session['is_admin'] = user[2]
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password.', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    
    # Get user's recent bookings
    cursor.execute('''
        SELECT b.ticket_id, r.route_name, r.origin, r.destination, 
               b.travel_date, b.passenger_name, b.price, b.status
        FROM bookings b
        JOIN routes r ON b.route_id = r.id
        WHERE b.user_id = ?
        ORDER BY b.booking_date DESC
        LIMIT 5
    ''', (session['user_id'],))
    
    recent_bookings = cursor.fetchall()
    conn.close()
    
    return render_template('dashboard.html', recent_bookings=recent_bookings)

@app.route('/routes')
@login_required
def routes():
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM routes WHERE available_seats > 0 ORDER BY departure_time')
    routes_data = cursor.fetchall()
    conn.close()
    
    # Calculate dynamic pricing for each route
    routes_with_pricing = []
    for route in routes_data:
        dynamic_price = calculate_dynamic_price(route[5], route[7], route[6])
        routes_with_pricing.append(route + (dynamic_price,))
    
    return render_template('routes.html', routes=routes_with_pricing)

@app.route('/book/<int:route_id>')
@login_required
def book_route(route_id):
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM routes WHERE id = ?', (route_id,))
    route = cursor.fetchone()
    conn.close()
    
    if not route or route[7] <= 0:  # available_seats <= 0
        flash('Route not available or no seats remaining.', 'error')
        return redirect(url_for('routes'))
    
    dynamic_price = calculate_dynamic_price(route[5], route[7], route[6])
    
    return render_template('book.html', route=route, dynamic_price=dynamic_price)

@app.route('/confirm_booking', methods=['POST'])
@login_required
def confirm_booking():
    route_id = int(request.form['route_id'])
    passenger_name = request.form['passenger_name']
    passenger_phone = request.form['passenger_phone']
    travel_date = request.form['travel_date']
    
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    
    # Get route details and check availability
    cursor.execute('SELECT * FROM routes WHERE id = ?', (route_id,))
    route = cursor.fetchone()
    
    if not route or route[7] <= 0:  # available_seats <= 0
        flash('No seats available for this route.', 'error')
        conn.close()
        return redirect(url_for('routes'))
    
    # Check for duplicate booking (same user, route, and travel date)
    cursor.execute('''
        SELECT id FROM bookings 
        WHERE user_id = ? AND route_id = ? AND travel_date = ? AND status = 'confirmed'
    ''', (session['user_id'], route_id, travel_date))
    
    if cursor.fetchone():
        flash('You already have a booking for this route on the selected date.', 'error')
        conn.close()
        return redirect(url_for('routes'))
    
    # Calculate final price and assign seat
    dynamic_price = calculate_dynamic_price(route[5], route[7], route[6])
    seat_number = route[6] - route[7] + 1  # Next available seat
    
    # Generate ticket ID and QR code
    ticket_id = generate_ticket_id()
    ticket_data = f"Ticket: {ticket_id}\nRoute: {route[1]}\nFrom: {route[2]}\nTo: {route[3]}\nDate: {travel_date}\nSeat: {seat_number}\nPassenger: {passenger_name}"
    qr_code = generate_qr_code(ticket_data)
    
    # Create booking
    cursor.execute('''
        INSERT INTO bookings (ticket_id, user_id, route_id, passenger_name, passenger_phone, 
                            seat_number, travel_date, price, qr_code)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (ticket_id, session['user_id'], route_id, passenger_name, passenger_phone, 
          seat_number, travel_date, dynamic_price, qr_code))
    
    # Update available seats
    cursor.execute('UPDATE routes SET available_seats = available_seats - 1 WHERE id = ?', (route_id,))
    
    conn.commit()
    conn.close()
    
    flash('Booking confirmed successfully!', 'success')
    return redirect(url_for('ticket_details', ticket_id=ticket_id))

@app.route('/ticket/<ticket_id>')
@login_required
def ticket_details(ticket_id):
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT b.*, r.route_name, r.origin, r.destination, r.departure_time, r.arrival_time, r.bus_number
        FROM bookings b
        JOIN routes r ON b.route_id = r.id
        WHERE b.ticket_id = ? AND b.user_id = ?
    ''', (ticket_id, session['user_id']))
    
    ticket = cursor.fetchone()
    conn.close()
    
    if not ticket:
        flash('Ticket not found.', 'error')
        return redirect(url_for('dashboard'))
    
    return render_template('ticket.html', ticket=ticket)

@app.route('/my_bookings')
@login_required
def my_bookings():
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT b.ticket_id, r.route_name, r.origin, r.destination, 
               b.travel_date, b.passenger_name, b.price, b.status, b.booking_date
        FROM bookings b
        JOIN routes r ON b.route_id = r.id
        WHERE b.user_id = ?
        ORDER BY b.booking_date DESC
    ''', (session['user_id'],))
    
    bookings = cursor.fetchall()
    conn.close()
    
    return render_template('my_bookings.html', bookings=bookings)

# Admin routes
@app.route('/admin')
@admin_required
def admin_dashboard():
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    
    # Get statistics
    cursor.execute('SELECT COUNT(*) FROM users WHERE is_admin = 0')
    total_users = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM routes')
    total_routes = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM bookings WHERE status = "confirmed"')
    total_bookings = cursor.fetchone()[0]
    
    cursor.execute('SELECT SUM(price) FROM bookings WHERE status = "confirmed"')
    total_revenue = cursor.fetchone()[0] or 0
    
    conn.close()
    
    return render_template('admin/dashboard.html', 
                         total_users=total_users, 
                         total_routes=total_routes,
                         total_bookings=total_bookings,
                         total_revenue=total_revenue)

@app.route('/admin/routes')
@admin_required
def admin_routes():
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM routes ORDER BY created_at DESC')
    routes = cursor.fetchall()
    conn.close()
    
    return render_template('admin/routes.html', routes=routes)

@app.route('/admin/add_route', methods=['GET', 'POST'])
@admin_required
def add_route():
    if request.method == 'POST':
        route_name = request.form['route_name']
        origin = request.form['origin']
        destination = request.form['destination']
        departure_time = request.form['departure_time']
        arrival_time = request.form['arrival_time']
        base_price = float(request.form['base_price'])
        total_seats = int(request.form['total_seats'])
        bus_number = request.form['bus_number']
        
        conn = sqlite3.connect('bus_booking.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO routes (route_name, origin, destination, departure_time, arrival_time, 
                              base_price, total_seats, available_seats, bus_number)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (route_name, origin, destination, departure_time, arrival_time, 
              base_price, total_seats, total_seats, bus_number))
        
        conn.commit()
        conn.close()
        
        flash('Route added successfully!', 'success')
        return redirect(url_for('admin_routes'))
    
    return render_template('admin/add_route.html')

@app.route('/admin/bookings')
@admin_required
def admin_bookings():
    conn = sqlite3.connect('bus_booking.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT b.ticket_id, u.username, r.route_name, r.origin, r.destination,
               b.passenger_name, b.travel_date, b.price, b.status, b.booking_date
        FROM bookings b
        JOIN users u ON b.user_id = u.id
        JOIN routes r ON b.route_id = r.id
        ORDER BY b.booking_date DESC
    ''')
    
    bookings = cursor.fetchall()
    conn.close()
    
    return render_template('admin/bookings.html', bookings=bookings)

if __name__ == '__main__':
    init_db()
    populate_sample_data()
    app.run(debug=True)