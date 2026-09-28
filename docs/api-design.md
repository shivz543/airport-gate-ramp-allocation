# Airport Gate & Ramp Bus Allocation - API Design

## 1. API Overview

The backend exposes REST APIs using FastAPI.

The APIs are used by the frontend to:

- Create flights
- Allocate stands
- Allocate buses for Remote Stand flights
- View flight allocation information

Administrative APIs will be used to manage airport master data.

---

## 2. API Base Path

Flight APIs use the following base path:

/api/flights

Administrative APIs use:

/api/admin

---

## 3. Flight APIs

### 3.1 Create Flight

Endpoint:

POST /api/flights/

Purpose:

Creates a flight record after validating the input.

The flight is not automatically allocated a stand.

Initial allocation state:

NOT_ALLOCATED

### Request Fields

| Field | Description |
|---|---|
| flight_number | Scheduled flight/service number |
| aircraft_code | Aircraft identifier ending in N or W |
| scheduled_arrival | Scheduled arrival date and time |
| scheduled_departure | Scheduled departure date and time |
| passenger_count | Number of passengers |
| flight_type | Domestic or International |

### Validation

The API validates:

- Flight number is provided.
- Aircraft code is provided.
- Aircraft code ends with N or W.
- Passenger count is zero or greater.
- Flight type is Domestic or International.
- Scheduled departure is after scheduled arrival.

### Example Request

{
  "flight_number": "AI543",
  "aircraft_code": "ABC123N",
  "scheduled_arrival": "2026-09-17T13:00:00",
  "scheduled_departure": "2026-09-17T14:00:00",
  "passenger_count": 120,
  "flight_type": "Domestic"
}

### Response

The API returns the created flight information and its generated flight ID.

---

## 4. Allocate Flight

Endpoint:

POST /api/flights/{flight_id}/allocate

Purpose:

Runs the allocation engine for a specific flight.

The frontend calls this endpoint when the user clicks the Allocate button.

### Processing

The API:

1. Retrieves the flight.
2. Checks whether the flight has already been successfully allocated.
3. Calculates the stand occupancy window.
4. Identifies the aircraft category.
5. Loads active Contact Gates and Remote Stands.
6. Loads existing stand allocations.
7. Finds suitable stands.
8. Calculates the earliest feasible availability.
9. Selects the appropriate stand.
10. Creates the stand allocation.
11. If the selected stand is a Remote Stand, performs bus allocation.
12. Returns the allocation result.

---

## 5. Contact Gate Allocation Response

When a Contact Gate is allocated, the response contains:

- Flight ID
- Flight Number
- Aircraft Code
- Flight Type
- Allocated Stand
- Stand Type
- Allocation Status
- Occupancy Start
- Occupancy End
- Waiting Time
- Available At

Example:

{
  "flight_id": 1,
  "flight_number": "AI543",
  "aircraft_code": "ABC123N",
  "flight_type": "Domestic",
  "allocated_stand": "CG01",
  "stand_type": "Contact Gate",
  "allocation_status": "Allocated",
  "occupancy_start": "2026-09-17T12:45:00",
  "occupancy_end": "2026-09-17T14:15:00",
  "waiting_time": "0 minutes",
  "available_at": "2026-09-17T12:45:00"
}

---

## 6. Remote Stand Allocation Response

When a Remote Stand is allocated, the response additionally contains:

- Buses Required
- Buses Allocated
- Bus Details
- Remaining Bus Requirement

Example:

{
  "flight_id": 1,
  "flight_number": "AI543",
  "aircraft_code": "ABC123N",
  "flight_type": "Domestic",
  "allocated_stand": "RS01",
  "stand_type": "Remote Stand",
  "allocation_status": "Allocated",
  "occupancy_start": "2026-09-17T12:45:00",
  "occupancy_end": "2026-09-17T14:15:00",
  "waiting_time": "0 minutes",
  "available_at": "2026-09-17T12:45:00",
  "buses_required": 2,
  "buses_allocated": 2,
  "bus_details": [
    "BUS01",
    "BUS02"
  ],
  "remaining_bus_requirement": 0
}

---

## 7. Insufficient Bus Response

If fewer buses are available than required, the API partially allocates the available buses.

The response reports:

- Total buses required
- Buses allocated
- Allocated bus IDs
- Remaining bus requirement
- Waiting/availability information where applicable

The same bus is never allocated to overlapping usage windows.

---

## 8. Allocation Errors

### Flight Not Found

HTTP Status:

404 Not Found

Returned when the requested flight ID does not exist.

---

### Flight Already Allocated

HTTP Status:

409 Conflict

Returned when a flight already has a successful stand allocation.

A successfully allocated flight is not reallocated.

---

### Unable to Allocate Stand

HTTP Status:

409 Conflict

Returned when no feasible stand can be allocated.

No stand allocation record is created.

The flight can be retried later.

---

## 9. Get All Flights

Endpoint:

GET /api/flights

Purpose:

Returns all flights and their allocation information.

This API is implemented and used by the frontend Flights page.

---

## 10. Get Flight

Endpoint:

GET /api/flights/{flight_id}

Purpose:

Returns one flight and its allocation information.

This API is implemented and available for retrieving an individual flight and its allocation information.

---

## 11. Admin APIs

Administrative APIs manage airport master data.

The POC uses a single Admin role.

Authentication is required for administrative operations.

---

## 12. Contact Gate APIs

### Create Contact Gate

POST /api/admin/contact-gates

Creates a Contact Gate master-data record.

### Get Contact Gates

GET /api/admin/contact-gates

Returns active Contact Gates by default.

### Update Contact Gate

PUT /api/admin/contact-gates/{gate_code}

Updates Contact Gate configuration or changes its Active/Inactive status.

---

## 13. Remote Stand APIs

### Create Remote Stand

POST /api/admin/remote-stands

Creates a Remote Stand master-data record.

### Get Remote Stands

GET /api/admin/remote-stands

Returns active Remote Stands by default.

### Update Remote Stand

PUT /api/admin/remote-stands/{stand_code}

Updates Remote Stand configuration or changes its Active/Inactive status.

---

## 14. Bus APIs

### Create Bus

POST /api/admin/buses

Creates a bus master-data record.

### Get Buses

GET /api/admin/buses

Returns active buses by default.

### Update Bus

PUT /api/admin/buses/{bus_id}

Updates bus configuration or changes its Active/Inactive status.

---

## 15. Allocation API Design Principle

The API layer is responsible for:

- Receiving requests.
- Validating input.
- Retrieving database records.
- Calling the allocation service.
- Saving allocation results.
- Returning API responses.

The allocation service is responsible for the actual business rules.

This keeps business logic separate from the API routes.

---

## 16. Current Implementation Status

### Implemented

- POST /api/flights/
- POST /api/flights/{flight_id}/allocate

The allocation endpoint currently supports:

- Contact Gate allocation
- Remote Stand allocation
- Stand compatibility
- Immigration compatibility
- Stand availability
- Stand waiting time
- Bus requirement calculation
- Bus availability
- Bus allocation
- Partial bus allocation

### Implementation Status

The following API areas are implemented and integrated in the current POC:

- GET /api/flights
- GET /api/flights/{flight_id}
- Admin Contact Gate APIs
- Admin Remote Stand APIs
- Admin Bus APIs
- Authentication
- Frontend integration