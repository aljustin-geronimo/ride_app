---

## Table of Contents

- [Project Overview]
- [Features]
- [Tech Stack]
- [Setup Instructions]
- [Environment Variables]
- [Database Setup]
- [Running the Project]
- [API Endpoints]
- [Testing]
- [Deployment]
- [Notes]

---

## Project Overview

The backend provides:

- User registration and authentication (JWT, cookie-based)
- Role-based permissions for riders, drivers, and admins
- CRUD operations for users, and rides
- Ride list API with filtering, sorting, and pagination
- Reporting API for trips longer than 1 hour by month and driver (SQL Statement)

---

## Features

1. **Authentication & Authorization**
   - JWT access and refresh tokens for web and mobile
   - Cookie-based authentication for web
   - Dynamic role-based permissions per API endpoint

2. **Rides**
   - Create, update, retrieve rides
   - Automatic ride events generation on status changes
   - Drivers auto-assigned on updates
   - Filtering by status and rider email
   - Sorting by pickup time or distance from a GPS point
   - Pagination support

3. **Reporting**
   - Count of trips exceeding 1 hour by month and driver
   - Efficient aggregation using raw SQL

---

## Tech Stack

- Python 3.11+
- Django 5.x
- Django REST Framework
- MariaDB
- Django Filters
- Simple JWT for token authentication

---

## Setup Instructions

### 1. Clone the repository

git clone https://github.com/aljustin-geronimo/ride_app.git

### 2. Create a virtual environment

python -m venv venv
source venv/bin/activate       # Linux / macOS
venv\Scripts\activate          # Windows

### 3. Install dependencies

pip install -r requirements.txt

### 4. Configure environment variables

- refer to .env.example as Template for actual .env

### 5. Create Migrations

- Make sure to setup the .env correctly and create database
- Run the following commands in order:
    
    python manage.py makemigrations
    python manage.py migrate

### 6. Create superuser

python manage.py createsuperuser

## Running the Project

### Start the development server:

python manage.py runserver

## API Endpoints

### Authentication
| Endpoint              | Method | Description                |
| --------------------- | ------ | -------------------------- |
| `/api/register/`      | POST   | User registration          |
| `/api/login/`         | POST   | Login (JWT + cookie-based) |
| `/api/token/refresh/` | POST   | Refresh access token       |

### Users
| Endpoint           | Method    | Roles Allowed        |
| ------------------ | --------- | -------------------- |
| `/api/users/`      | GET       | Admin, Driver        |
| `/api/users/<id>/` | GET       | Admin, Driver, Rider |
| `/api/users/`      | POST      | Admin                |
| `/api/users/<id>/` | PUT/PATCH | Admin                |
| `/api/users/<id>/` | DELETE    | Admin                |

### Rides
| Endpoint           | Method    | Roles Allowed        |
| ------------------ | --------- | -------------------- |
| `/api/rides/`      | GET       | Admin, Driver        |
| `/api/rides/<id>/` | GET       | Admin, Driver, Rider |
| `/api/rides/`      | POST      | Rider                |
| `/api/rides/<id>/` | PUT/PATCH | Driver               |
| `/api/rides/<id>/` | DELETE    | Admin                |

## Testing

### Run Tests

python manage.py test apps.users
python manage.py test apps.rides

## Deployment

- Ensure .env has DEBUG=False and production database settings.
- Collect static files:
    python manage.py collectstatic

- Use a production-ready server (Gunicorn / uWSGI) with Nginx as a reverse proxy:
    gunicorn config.wsgi:application --bind 0.0.0.0:8000

- Configure ALLOWED_HOSTS in .env for your domain.

## Notes

- Ride events are created automatically whenever the ride status changes.
- todays_ride_events only returns ride events from the last 24 hours.
- Role-based permissions are dynamic per API action.
- Filtering, sorting, and pagination are implemented efficiently using select_related, prefetch_related, and annotations.
- For reporting, the raw SQL query is included to compute trips >1 hour efficiently.

## SQL Statement which returns the count of Trips that took more than 1 hour from Pickup to Dropoff (by Month and Driver)
SELECT
    DATE_FORMAT(trip.pickup_time, '%Y-%m') AS Month,
    trip.Driver,
    COUNT(*) AS `Count of Trips > 1 hr`
FROM (
    SELECT
        r.id_ride,
        r.pickup_time,
        CONCAT(u.first_name, ' ', LEFT(u.last_name, 1)) AS Driver,
        TIMESTAMPDIFF(
            MINUTE,
            MIN(CASE WHEN re.description = 'pickup' THEN re.created_at END),
            MAX(CASE WHEN re.description = 'dropoff' THEN re.created_at END)
        ) AS duration_minutes
    FROM rides r
    JOIN users u ON r.id_driver_id = u.id_user
    JOIN ride_events re ON re.id_ride_id = r.id_ride
    GROUP BY r.id_ride, Driver
) AS trip
WHERE trip.duration_minutes > 60
GROUP BY Month, Driver
ORDER BY Month ASC;
