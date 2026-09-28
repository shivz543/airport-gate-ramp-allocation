# Airport Gate & Ramp Bus Allocation - Database Design

## 1. Database Overview

The system uses PostgreSQL as the relational database.

The current POC database is:

airport_allocation

PostgreSQL version used for the POC:

17.11

SQLAlchemy is used as the ORM between the FastAPI backend and PostgreSQL.

---

## 2. Database Tables

The system currently contains six tables:

1. flights
2. contact_gates
3. remote_stands
4. buses
5. stand_allocations
6. bus_allocations

The first four tables represent flights and airport resources.

The last two tables represent allocation records.

---

## 3. Flights Table

Table name:

flights

| Column | Type | Constraint | Purpose |
|---|---|---|---|
| id | Integer | Primary Key | Unique identifier for a flight record |
| flight_number | String | Not Null | Scheduled flight/service number |
| aircraft_code | String | Not Null | Aircraft identifier |
| scheduled_arrival | DateTime | Not Null | Scheduled arrival date and time |
| scheduled_departure | DateTime | Not Null | Scheduled departure date and time |
| passenger_count | Integer | Not Null | Number of passengers |
| flight_type | String | Not Null | Domestic or International |

### Why is flight id required?

Flight number is not guaranteed to be globally unique.

The same flight number can operate on different dates.

Also, the aircraft code identifies the aircraft and not the flight.

Therefore, an internal flight id is used as the unique identifier for each flight record.

Example:

AI543 on one date and AI543 on another date are separate flight records.

---

## 4. Contact Gates Table

Table name:

contact_gates

A Contact Gate represents an airport gate equipped with an aerobridge.

| Column | Type | Constraint | Purpose |
|---|---|---|---|
| gate_code | String | Primary Key | Unique gate identifier |
| aircraft_compatibility | String | Not Null | N or W |
| immigration_available | Boolean | Not Null | Whether immigration access is available |
| active | Boolean | Not Null | Whether the gate is currently available for allocation |

The gate code is used as the primary key because it is the business identifier of the gate.

---

## 5. Remote Stands Table

Table name:

remote_stands

| Column | Type | Constraint | Purpose |
|---|---|---|---|
| stand_code | String | Primary Key | Unique remote stand identifier |
| aircraft_compatibility | String | Not Null | Supported aircraft categories |
| immigration_available | Boolean | Not Null | Whether immigration access is available |
| active | Boolean | Not Null | Whether the stand is currently available for allocation |

For the POC, remote stands support both N and W aircraft.

The stand code is used as the primary key because it is the business identifier of the stand.

---

## 6. Buses Table

Table name:

buses

| Column | Type | Constraint | Purpose |
|---|---|---|---|
| bus_id | String | Primary Key | Unique bus identifier |
| capacity | Integer | Not Null | Passenger capacity of the bus |
| active | Boolean | Not Null | Whether the bus is currently available for allocation |

For the POC, each bus has a capacity of 60 passengers.

The bus ID is used as the primary key because it is the business identifier of the bus.

---

## 7. Stand Allocations Table

Table name:

stand_allocations

This table stores the stand assigned to a flight.

| Column | Type | Constraint | Purpose |
|---|---|---|---|
| id | Integer | Primary Key | Unique allocation record |
| flight_id | Integer | Foreign Key | References the allocated flight |
| stand_code | String | Not Null | Assigned gate or remote stand |
| stand_type | String | Not Null | Contact Gate or Remote Stand |
| allocation_status | String | Not Null | Allocated or Waiting for Stand |
| occupancy_start | DateTime | Not Null | Stand occupancy start |
| occupancy_end | DateTime | Not Null | Stand occupancy end |

The flight_id references:

flights.id

---

## 8. Why Contact Gates and Remote Stands Are Separate Tables

Contact Gates and Remote Stands are maintained as separate master-data tables.

This is because they have different business meanings and different attributes.

A Contact Gate represents an aerobridge-equipped gate.

A Remote Stand is used when an aircraft is parked away from the terminal and requires passenger transportation using buses.

Keeping them separate also makes their configuration clearer.

The allocation result identifies the type using the stand_type field.

---

## 9. Why stand_code Is Not a Foreign Key to Both Stand Tables

The stand_allocations table can contain either:

- A Contact Gate code
- A Remote Stand code

Since Contact Gates and Remote Stands are stored in separate tables, a normal relational foreign key cannot directly reference both tables from the same column.

Therefore:

- stand_code is stored in stand_allocations.
- stand_type identifies which type of resource was allocated.
- The application validates the stand against the appropriate master-data table.

This validation is handled by the application layer.

---

## 10. Stand Occupancy Window

The stand allocation stores the occupancy window used by the allocation engine.

Occupancy Start = Scheduled Arrival - 15 minutes

Occupancy End = Scheduled Departure + 15 minutes

This allows the allocation engine to detect overlapping stand usage.

Two allocations for the same stand must not have overlapping occupancy windows.

---

## 11. Bus Allocations Table

Table name:

bus_allocations

One row represents one bus assigned to one flight.

| Column | Type | Constraint | Purpose |
|---|---|---|---|
| id | Integer | Primary Key | Unique bus allocation record |
| flight_id | Integer | Foreign Key | Flight receiving the bus |
| bus_id | String | Not Null | Assigned bus |
| usage_start | DateTime | Not Null | Start of bus usage |
| usage_end | DateTime | Not Null | End of bus usage |

The flight_id references:

flights.id

---

## 12. Bus Usage Window

The bus usage window is different from the stand occupancy window.

Bus usage starts 10 minutes after scheduled arrival and ends 10 minutes before scheduled departure.

Usage Start = Scheduled Arrival + 10 minutes

Usage End = Scheduled Departure - 10 minutes

This window is used to determine whether a bus is already being used by another flight.

---

## 13. Bus Reuse

A bus is not permanently assigned to one flight.

The same bus can be used for multiple flights as long as their usage windows do not overlap.

Example:

Flight A uses BUS01 from 13:10 to 13:50.

Flight B can use BUS01 if its bus usage window starts after Flight A's usage window ends.

Therefore, the database does not use a unique constraint on:

flight_id + bus_id

because the same bus may be allocated again to another flight.

Instead, the allocation service checks time-window overlap before assigning a bus.

---

## 14. Stand Allocation Reuse

A stand can also be used by multiple flights at different times.

The same stand cannot be allocated to overlapping occupancy windows.

The allocation service checks existing stand allocations before selecting a stand.

Therefore, stand reuse is controlled by time-window validation rather than by making the stand permanently associated with one flight.

---

## 15. Allocation Relationships

The main relationships are:

flights

↓

stand_allocations

A flight can have a stand allocation record when a stand is successfully assigned.

And:

flights

↓

bus_allocations

A flight allocated to a Remote Stand can have multiple bus allocation records.

One bus allocation record represents one assigned bus.

---

## 16. Unable to Allocate

When no feasible stand can be allocated:

- No stand_allocations record is created.
- The flight remains available for retry.

This distinguishes a failed allocation attempt from a successful allocation.

---

## 17. Waiting for Stand

When a suitable stand exists but is not available at the scheduled arrival time:

- A stand allocation record is created.
- allocation_status is set to Waiting for Stand.
- The allocated stand's occupancy window is stored.
- waiting_time and available_at are calculated dynamically by the application.

waiting_time and available_at do not need to be stored as database columns because they can be derived from the allocation and flight timings.

---

## 18. Active Master Data

Contact Gates, Remote Stands, and Buses have an active field.

Only active resources are considered by the allocation engine.

Inactive resources remain in the database rather than being deleted.

This allows resource configuration to be changed without losing historical master-data records.

---

## 19. Current POC Master Data

The POC currently uses:

### Contact Gates

CG01 - N - No Immigration

CG02 - N - Immigration

CG03 - N - No Immigration

CG04 - W - Immigration

CG05 - W - Immigration

### Remote Stands

RS01 - N,W - Immigration

RS02 - N,W - Immigration

### Buses

BUS01 - Capacity 60

BUS02 - Capacity 60

BUS03 - Capacity 60

BUS04 - Capacity 60

BUS05 - Capacity 60

---

## 20. Database Creation

The database tables are currently created using SQLAlchemy metadata.

The SQLAlchemy models define the table structures and constraints.

The current POC uses:

Base.metadata.create_all(bind=engine)

Database migrations such as Alembic are not currently part of the POC.

---

## Implementation Status

The six database tables and constraints documented here are implemented in the current POC using SQLAlchemy models and PostgreSQL.
