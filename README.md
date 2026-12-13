# EventEase
A Django-based Event Management System
# EventEase – Event Management System

EventEase is a full-stack event management web application developed using Python and Django. It provides a platform where users can explore events, manage bookings, view their tickets and share feedback through a simple and elegant interface.

**Live Demo:** https://aishwaryatejappanavar.pythonanywhere.com/

## Features

- **User Authentication:** User registration and login.
- **Event Browsing:** Explore available events.
- **Category-Based Search:** Find events based on categories.
- **Event Booking:** Book events and manage reservations.
- **Ticket Identification:** Unique ticket ID for each booking.
- **My Bookings:** View personal booking details.
- **My Interests:** Explore and manage event interests.
- **Feedback System:** Submit feedback for events.
- **Organizer Dashboard:** Dashboard for organizers to manage event-related information.
- **Admin Management:** Manage application data through Django Admin.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| HTML5 | Page structure |
| CSS3 | Styling and layout |
| JavaScript | Frontend interactions |
| SQLite | Database |
| Django Admin | Administrative management |

## Project Structure

```text
EventEase/
│
├── config/
│   ├── __init__.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── events/
│   ├── migrations/
│   ├── admin.py
│   ├── models.py
│   ├── views.py
│   └── ...
│
├── manage.py
└── README.md
```

## Local Setup

### Prerequisites
- Python 3.11 or compatible version
- pip
- Git

### Installation

1. Clone the repository:

```bash
git clone https://github.com/aishwaryatejappanavar7-droid/EventEase.git
```

2. Navigate to the project directory:

```bash
cd EventEase
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

4. Install Django:

```bash
pip install Django==5.2.19
```

5. **Configure the project:** The repository intentionally excludes the local `config/settings.py` file and SQLite database. A valid local Django settings file must be configured before running the application.

6. Run database migrations and start the development server after configuration:

```bash
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser.

## Project Highlights

- Developed a database-backed web application using Django.
- Implemented authentication and event-booking workflows.
- Used Django models and database relationships to manage application data.
- Built user-facing and organizer-facing functionality.
- Deployed the application using PythonAnywhere.

## Author

**Aishwarya Tejappanavar**

BCA Student | Aspiring Software Developer

- GitHub: https://github.com/aishwaryatejappanavar7-droid

---

*EventEase was developed as an academic full-stack web development project.*
