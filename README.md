# Car Rental System

A web application for managing car rentals with separate roles for administrators and clients.

## Features

### Client
- Registration and authentication
- Browse available cars
- Create rental orders
- Pay for orders
- View active rentals
- Pay damage invoices

### Admin
- Manage all orders
- Approve or reject requests
- Register car returns
- Create damage invoices
- View dashboard statistics

## Architecture

The project follows a layered architecture:
- Controllers (request handling)
- Services (business logic)
- DAO (data access)
- Templates (views)

## Technologies

- Python 3.12
- Custom HTTP server
- PostgreSQL
- Template engine (Jinja-like)
- Pytest

## Project Structure

```

src/
├── controllers/
├── services/
├── dao/
├── routes/
├── core/
└── templates/

```

## Setup

Install dependencies:

```

pip install -r requirements.txt

```

Run the server:

```

python3 -m src.core.server.httpServer

```

## Testing

Run tests with:

```

pytest -v

```

## Business Rules

- A car cannot be booked if it is already reserved for the selected period
- A damage invoice cannot be paid more than once
- Users cannot pay invoices that do not belong to them
- New orders are blocked if the user has unpaid damage invoices
- Returns can only be registered for active rentals

## Test User

```

Username: client11
Password: 1234

```

## Test Admin

```

Username: admin
Password: admin

```

## Author

Educational backend project focused on architecture, business logic, and testing.
```
