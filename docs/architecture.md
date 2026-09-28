# Airport Gate & Ramp Bus Allocation - Architecture

## 1. Architecture Overview

The system follows a layered architecture.

The main layers are:

- Frontend
- Backend API
- Service / Business Logic
- Database

The backend is implemented using FastAPI and SQLAlchemy, with PostgreSQL as the database.

---

## 2. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | Web application |
| Backend API | FastAPI |
| Programming Language | Python |
| ORM | SQLAlchemy |
| Database | PostgreSQL 17.11 |
| API Documentation | FastAPI / Swagger UI |
| Version Control | Git |
| Repository | Bitbucket |
| Testing | Python tests / pytest |

---

## 3. High-Level Architecture

User

↓

Frontend

↓

FastAPI Backend

↓

API Routers

↓

Service / Allocation Logic

↓

SQLAlchemy ORM

↓

PostgreSQL Database

The allocation engine reads flight and master-data information from PostgreSQL, applies the business rules, determines a suitable stand, and performs bus allocation when a Remote Stand is selected.

---

## 4. Backend Structure

The backend is organized into separate responsibilities.

### main.py

Application entry point.

Responsibilities:

- Create the FastAPI application.
- Register API routers.
- Provide the application-level configuration.

### routers

Contains API endpoint definitions.

Current flight router handles:

- Flight creation
- Flight allocation
- Flight-related API requests

Administrative master-data operations are handled by the admin router.

### schemas

Contains Pydantic models used for API request and response validation.

For flights, the schema validates:

- Flight number
- Aircraft code
- Scheduled arrival
- Scheduled departure
- Passenger count
- Flight type

### models

Contains SQLAlchemy database models.

Models represent:

- Flights
- Contact Gates
- Remote Stands
- Buses
- Stand Allocations
- Bus Allocations

### services

Contains business logic that should not be placed directly inside API routes.

The allocation service handles:

- Aircraft category identification
- Stand suitability
- Immigration compatibility
- Stand availability
- Stand selection
- Stand waiting-time calculation
- Bus requirement calculation
- Bus availability
- Bus selection
- Bus allocation

### db

Contains database connection and SQLAlchemy configuration.

---

## 5. Flight Allocation Flow

The current allocation flow is:

Flight created

↓

Flight remains NOT_ALLOCATED

↓

User clicks Allocate

↓

Backend retrieves the flight

↓

Check whether the flight has already been allocated

↓

Calculate stand occupancy window

↓

Identify aircraft category

↓

Load active Contact Gates

↓

Load active Remote Stands

↓

Load existing stand allocations

↓

Identify suitable stands

↓

Calculate earliest feasible availability

↓

Select stand

↓

Create stand allocation

↓

If Contact Gate:

Return allocation result

↓

If Remote Stand:

Calculate bus usage window

↓

Calculate buses required

↓

Load active buses

↓

Load existing bus allocations

↓

Identify available buses

↓

Allocate available buses

↓

Return stand and bus allocation result

---

## 6. Stand Allocation Decision

The allocation service does not simply choose a Contact Gate first.

Instead:

1. It identifies all suitable Contact Gates and Remote Stands.
2. It calculates when each can accommodate the flight.
3. It selects the stand with the earliest feasible availability.
4. If availability is tied, Contact Gate is preferred.

This prevents unnecessary waiting when a Remote Stand is available earlier.

---

## 7. Stand Availability Calculation

For each stand, the service examines existing allocations.

The required occupancy window is:

Arrival - 15 minutes

through

Departure + 15 minutes

If an existing allocation overlaps the required window, the stand cannot accommodate the flight at that time.

The service checks later availability and can determine the earliest future time at which the stand can accommodate the required occupancy window.

---

## 8. Remote Stand Bus Flow

When a Remote Stand is selected:

Passenger count

↓

Calculate buses required

↓

Calculate bus usage window

↓

Find active buses

↓

Check existing bus allocations

↓

Remove buses with overlapping usage windows

↓

Select available buses

↓

Create bus allocation records

↓

Return bus allocation details

Each bus allocation is stored separately.

---

## 9. Database Interaction

The application uses SQLAlchemy to communicate with PostgreSQL.

The database contains six tables:

- flights
- contact_gates
- remote_stands
- buses
- stand_allocations
- bus_allocations

The allocation engine reads active master resources from the database rather than using hard-coded resources.

---

## 10. Resource Configuration

Airport resources are stored as master data.

The allocation logic does not depend on the number of resources being exactly:

- 5 Contact Gates
- 2 Remote Stands
- 5 Buses

These values are POC configuration.

The same logic can operate with the original:

- 40 Contact Gates
- 12 Remote Stands
- 25 Buses

by changing the master data.

---

## 11. Allocation Status Flow

The allocation lifecycle is:

Flight Created

↓

NOT_ALLOCATED

↓

Allocate

├── Allocated

├── Waiting for Stand

└── Unable to Allocate

For Allocated and Waiting for Stand states, the successful stand allocation is retained and the flight is not reallocated.

For Unable to Allocate, no stand allocation record is created and the allocation can be retried.

---

## 12. Current POC Scope

The current backend implementation includes:

- PostgreSQL connection
- SQLAlchemy database models
- Flight creation API
- Flight validation
- Stand allocation service
- Stand compatibility checking
- Immigration checking
- Stand availability checking
- Stand waiting-time calculation
- Bus requirement calculation
- Bus availability checking
- Bus allocation records
- Remote stand allocation flow

Authentication, administrative APIs, frontend integration, and automated backend tests are implemented in the current POC.

The completed POC has been integrated and demonstrated end-to-end.

---

## 13. Future Extensions

The architecture can later be extended to support:

- Full airport resource configuration
- Real-time flight data
- Delay handling
- More user roles
- Enterprise authentication
- Advanced allocation optimization
- Additional operational constraints

These extensions are outside the current POC requirements.