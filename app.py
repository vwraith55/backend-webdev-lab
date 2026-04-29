"""
app.py
Main Flask application for the messaging app.
"""
 
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash
 
app = Flask(__name__)
app.secret_key = 'change-this-in-production'
 
DB_PATH = 'messages.db'
 
 
def get_db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con
 
 
# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
 
@app.route('/')
def index():
    con = get_db()
    cur = con.cursor()
    cur.execute('''
        SELECT
            m.text,
            m.created_at,
            u.username,
            u.age
        FROM messages m
        JOIN users u ON m.user_id = u.id
        ORDER BY m.created_at DESC
    ''')
    rows = cur.fetchall()
    con.close()
 
    messages = [
        {
            'text':       row['text'],
            'created_at': row['created_at'],
            'username':   row['username'],
            'age':        row['age'],
        }
        for row in rows
    ]
 
    return render_template('index.html', messages=messages)
 
 
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
 
        con = get_db()
        cur = con.cursor()
        cur.execute(
            'SELECT * FROM users WHERE username = ? AND password = ?',
            (username, password)
        )
        user = cur.fetchone()
        con.close()
 
        if user:
            session['username'] = user['username']
            session['user_id']  = user['id']
            flash('Logged in successfully.', 'success')
            return redirect(url_for('index'))
        else:
            flash('Invalid username or password.', 'error')
 
    return render_template('login.html')
 
 
@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'info')
    return render_template('logout.html')
 
 
@app.route('/create_message', methods=['GET', 'POST'])
def create_message():
    if 'user_id' not in session:
        flash('You must be logged in to post a message.', 'error')
        return redirect(url_for('login'))
 
    if request.method == 'POST':
        text = request.form.get('text', '').strip()
        if text:
            from datetime import datetime
            con = get_db()
            con.execute(
                'INSERT INTO messages (text, created_at, user_id) VALUES (?, ?, ?)',
                (text, datetime.now().strftime('%Y-%m-%d %H:%M:%S'), session['user_id'])
            )
            con.commit()
            con.close()
            flash('Message posted!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Message cannot be empty.', 'error')
 
    return render_template('create_message.html')
 
 
@app.route('/create_user', methods=['GET', 'POST'])
def create_user():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()
        age      = request.form.get('age', '').strip()
 
        if not (username and password and age):
            flash('All fields are required.', 'error')
        else:
            try:
                age = int(age)
                con = get_db()
                con.execute(
                    'INSERT INTO users (username, password, age) VALUES (?, ?, ?)',
                    (username, password, age)
                )
                con.commit()
                con.close()
                flash('Account created! You can now log in.', 'success')
                return redirect(url_for('login'))
            except sqlite3.IntegrityError:
                flash('Username already taken.', 'error')
            except ValueError:
                flash('Age must be a number.', 'error')
 
    return render_template('create_user.html')
 
 
if __name__ == '__main__':
    app.run(debug=True)
