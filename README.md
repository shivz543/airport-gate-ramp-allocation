# Airport Gate & Ramp Bus Allocation

## 1. Project Overview

The Airport Gate & Ramp Bus Allocation system is a Proof of Concept (POC) for managing aircraft stand allocation and ramp bus allocation at a mid-size airport.

The current airport process uses manual methods such as whiteboards for stand allocation and radio communication for bus assignment. This can result in assigning an occupied stand or allocating more buses than required.

The POC provides an API-based system to automate these allocation decisions using predefined airport resources and business rules.

---

## 2. Original Airport Scenario

The original problem statement defines:

* 40 Contact Gates (aerobridge gates)
* 12 Remote Stands
* 25 Ramp Buses

For the POC, the resource configuration is reduced to:

* 5 Contact Gates
* 2 Remote Stands
* 5 Ramp Buses

The allocation logic is configuration-driven so that the system can later be expanded to the original resource quantities without changing the core allocation logic.

---

## 3. Main Features

### Flight Management

* Create flight records.
* Validate flight information.
* Store scheduled arrival and departure times.
* Store passenger count and flight type.

### Stand Allocation

* Identify suitable Contact Gates and Remote Stands.
* Check aircraft compatibility.
* Check immigration requirements.
* Consider stand occupancy buffers.
* Check existing stand allocations.
* Select the earliest feasible stand.
* Prefer a Contact Gate when availability times are equal.
* Calculate waiting time when a stand becomes available later.

### Ramp Bus Allocation

* Calculate required buses based on passenger count.
* Use a capacity of 60 passengers per bus.
* Check bus usage-window conflicts.
* Reuse buses when their usage windows do not overlap.
* Partially allocate buses when insufficient buses are available.

---

## 4. Business Rules

Some of the main allocation rules are:

* Aircraft code ending in `N` represents Narrow-body.
* Aircraft code ending in `W` represents Wide-body.
* Contact Gates have fixed aircraft compatibility.
* Remote Stands support both aircraft categories in the POC.
* International flights require immigration availability.
* Stand occupancy starts 15 minutes before scheduled arrival.
* Stand occupancy ends 15 minutes after scheduled departure.
* Narrow-body occupancy is 30 minutes.
* Wide-body occupancy is 2 hours.
* The earliest feasible stand is selected.
* If a Contact Gate and Remote Stand are available at the same time, the Contact Gate is preferred.
* If a suitable stand becomes available later, the flight is allocated to that stand with a waiting time.
* A successfully allocated flight is not reallocated.
* Bus requirement is calculated as:

`ceil(passenger_count / 60)`

* Bus usage starts 10 minutes after scheduled arrival.
* Bus usage ends 10 minutes before scheduled departure.

Detailed rules are documented in `docs/business-rules.md`.

---

## 5. Technology Stack

### Backend

* Python
* FastAPI
* SQLAlchemy
* Pydantic

### Database

* PostgreSQL 17.11
* psycopg2

### Development Tools

* Git
* Bitbucket
* Visual Studio Code
* Python virtual environment

### API Testing

* FastAPI Swagger UI

---

## 6. Project Structure

```
airport-gate-ramp-allocation/
│
├── backend/
│   └── app/
│       ├── db/
│       ├── models/
│       ├── routers/
│       ├── schemas/
│       ├── services/
│       └── main.py
│
├── frontend/
│
├── tests/
│
├── docs/
│   ├── requirements.md
│   ├── business-rules.md
│   ├── architecture.md
│   ├── database-design.md
│   ├── api-design.md
│   └── test-cases.md
│
├── .gitignore
├── README.md
├── requirements.txt
└── bitbucket-pipelines.yml
```

---

## 7. Backend API

The current backend exposes:

### Flight APIs

`POST /api/flights/`

Creates a flight.

`POST /api/flights/{flight_id}/allocate`

Runs the stand and bus allocation process.

Additional GET flight APIs, administrative APIs, and authentication are part of the remaining POC implementation.

---

## 8. Running the Backend

### Activate the Virtual Environment

From the project root:

```
.venv\Scripts\activate
```

### Start the FastAPI Server

```
uvicorn backend.app.main:app --reload
```

### Open Swagger UI

```
http://127.0.0.1:8000/docs
```

Swagger can be used to test the available APIs.

---

## 9. Configuration

Database configuration is stored in the local `.env` file.

The `.env` file is excluded from Git using `.gitignore`.

Example configuration format:

```
DATABASE_URL=postgresql+psycopg2://postgres:<password>@localhost:5432/airport_allocation
```

The actual database password must not be committed to the repository.

---

## 10. Documentation

Detailed project documentation is available in the `docs` directory.

| Document             | Purpose                           |
| -------------------- | --------------------------------- |
| `requirements.md`    | Functional and POC requirements   |
| `business-rules.md`  | Allocation and resource rules     |
| `architecture.md`    | System architecture and workflow  |
| `database-design.md` | Database tables and relationships |
| `api-design.md`      | API endpoints and behavior        |
| `test-cases.md`      | Test scenarios and results        |

---

## 11. Current POC Scope

The current POC focuses on:

* Flight creation
* Contact Gate allocation
* Remote Stand allocation
* Stand availability checking
* Stand waiting time
* Aircraft compatibility
* Immigration requirements
* Ramp bus allocation
* Basic allocation error handling
* PostgreSQL persistence
* REST API implementation

Remaining POC Implementation
* Authentication
* Administrative master-data APIs
* Frontend dashboard
* API integration with frontend
* Automated test suite

Future enhancements may include:
* Actual arrival/departure updates
* Flight delay handling
* Larger airport resource configuration

---

## 12. Project Status

The project is being developed incrementally using the following approach:

Requirements → Design → Database → Backend → Testing → Frontend → Integration → Documentation

The current implementation includes the core database models, flight creation API, stand allocation logic, and ramp bus allocation logic. Remaining implementation work includes the administrative APIs, authentication, frontend, integration, and complete end-to-end testing.

---