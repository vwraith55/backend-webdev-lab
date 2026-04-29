# Threadline — Flask Messaging App

A simple Flask-based community messaging application built for the CS web development lab.

## Screenshot

![Feed Screenshot](static/screenshot.png)

---

## Project Structure

```
backend-webdev-lab/
├── app.py              # Main Flask application
├── db_create.py        # Database creation & seeding script
├── requirements.txt    # Python dependencies
├── messages.db         # SQLite database (generated at runtime)
├── static/
│   ├── css/
│   │   └── style.css   # Global stylesheet
│   └── images/
│       └── hero.svg    # Hero banner image
└── templates/
    ├── base.html            # Base layout with nav
    ├── index.html           # / — message feed
    ├── login.html           # /login
    ├── logout.html          # /logout
    ├── create_message.html  # /create_message
    └── create_user.html     # /create_user
```

## Setup & Running

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create and seed the database
```bash
python db_create.py
```

### 3. Run the app
```bash
python app.py
```

The app will be available at http://127.0.0.1:5000

---

## Routes

| Route | Description |
|---|---|
| `/` | Message feed — shows all messages, newest first |
| `/login` | Log in to an existing account |
| `/logout` | Log out of the current session |
| `/create_message` | Post a new message (requires login) |
| `/create_user` | Register a new account |

## Database Schema

**users**

| Column | Type | Notes |
|---|---|---|
| id | INTEGER | Primary key |
| username | TEXT | Unique |
| password | TEXT | Plain text (demo only) |
| age | INTEGER | |

**messages**

| Column | Type | Notes |
|---|---|---|
| id | INTEGER | Primary key |
| text | TEXT | Message content |
| created_at | TEXT | ISO timestamp |
| user_id | INTEGER | Foreign key → users.id |