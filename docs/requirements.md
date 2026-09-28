# Airport Gate & Ramp Bus Allocation - Requirements

## 1. Project Overview

The Airport Gate & Ramp Bus Allocation system is a POC for automating the allocation of airport contact gates, remote stands, and ramp buses for arriving and departing flights.

The existing process is manual, where stand allocation is managed using a whiteboard and ramp buses are assigned through radio communication.

The system is intended to reduce allocation conflicts and provide a structured way to allocate available airport resources.

---

## 2. Original Airport Resources

The original problem statement defines the following airport resources:

- 40 contact gates (aerobridge gates)
- 12 remote stands
- 25 ramp buses

For the POC, a smaller configurable dataset is used:

- 5 contact gates
- 2 remote stands
- 5 ramp buses

The allocation logic is designed to work dynamically with the configured master data so that the POC can later be expanded to the original resource counts without changing the core allocation logic.

---

## 3. Flight Input Requirements

The system accepts the following information for each flight:

| Field | Description |
|---|---|
| Flight Number | Identifies the scheduled flight/service |
| Aircraft Code | Identifies the aircraft; the final character indicates the aircraft category |
| Scheduled Arrival | Scheduled arrival date and time |
| Scheduled Departure | Scheduled departure date and time |
| Passenger Count | Number of passengers associated with the flight |
| Flight Type | Domestic or International |

### Aircraft Category

The final character of the aircraft code determines the category:

- `N` → Narrow-body / Domestic
- `W` → Wide-body / International

The aircraft code is not used as the flight identifier because the same physical aircraft can operate multiple flights.

The flight number identifies the scheduled flight, while the aircraft code identifies the aircraft operating it.

---

## 4. Stand Allocation Requirements

The system must allocate a suitable stand for each flight.

The available stand types are:

- Contact Gate
- Remote Stand

A contact gate is an airport gate equipped with an aerobridge.

### Stand Compatibility

Not every stand can accommodate every aircraft category.

- Contact gates have fixed aircraft compatibility.
- Remote stands can accommodate both `N` and `W` aircraft in the POC.

### Immigration Requirement

International flights require immigration access.

Therefore:

- An International flight can only be assigned to a stand with immigration availability.
- A Domestic flight does not require immigration availability.

---

## 5. Stand Availability

An aircraft occupies its allocated stand from before its scheduled arrival until after its scheduled departure.

The allocation system must consider a:

- 15-minute buffer before scheduled arrival
- 15-minute buffer after scheduled departure

Therefore:

```text
Occupancy Start = Scheduled Arrival - 15 minutes
Occupancy End   = Scheduled Departure + 15 minutes
A stand cannot be allocated to another flight if these occupancy windows overlap.

---

## 6. Stand Selection

The system evaluates all suitable active stands and determines when each stand can accommodate the flight.

The stand selection rule is:

1. Identify stands compatible with the aircraft category.
2. Apply the immigration requirement.
3. Check stand availability using the occupancy window.
4. Select the stand that becomes available earliest.
5. If a Contact Gate and Remote Stand become available at the same time, prefer the Contact Gate.

If the earliest suitable stand is not available at the flight's scheduled arrival time, the system can allocate that stand for a later time and report the waiting time.

---

## 7. Allocation Status

A flight can have the following allocation states:

Flight Created
      ↓
NOT_ALLOCATED
      ↓
Allocate
      ├── Allocated
      ├── Waiting for Stand
      └── Unable to Allocate

### Allocated

The flight has been assigned a suitable stand and does not require waiting.

### Waiting for Stand

A suitable stand exists but is occupied at the scheduled arrival time.

The system allocates the earliest suitable future availability and reports:

- Waiting time
- Available-at timestamp

Once a stand has been successfully allocated, the flight is not reallocated.

### Unable to Allocate

No feasible stand can be allocated.

No stand allocation record is created in this case, and the allocation operation can be retried later.

---

## 8. Remote Stand Bus Requirements

Flights allocated to a Remote Stand require ramp buses for passenger transportation between the remote stand and terminal.

The POC uses:

- 5 buses
- Capacity: 60 passengers per bus

The number of buses required is calculated as:

Buses Required = Ceiling(Passenger Count / 60)

Examples:

- 60 passengers → 1 bus
- 61 passengers → 2 buses
- 120 passengers → 2 buses
- 121 passengers → 3 buses

---

## 9. Bus Usage Window

Buses are actively used during the following interval:

Bus Usage Start = Scheduled Arrival + 10 minutes
Bus Usage End   = Scheduled Departure - 10 minutes

Example:

Arrival   = 13:00
Departure = 14:00

Bus Usage = 13:10 - 13:50

A bus can be reused for another flight when its usage windows do not overlap.

---

## 10. Insufficient Bus Handling

If the required number of buses is greater than the number of buses available during the required usage window:

- Allocate the available buses.
- Report the number of buses required.
- Report the number of buses allocated.
- Report the remaining bus requirement.
- Provide waiting/availability information for the remaining requirement where applicable.

The system must not allocate the same bus to overlapping flight usage windows.

---

## 11. Reallocation

The POC does not support moving a flight from a Remote Stand to a Contact Gate after allocation.

Once a flight has been successfully allocated:

- The allocation remains unchanged.
- The system does not automatically reallocate the flight.

---

## 12. Delay Handling

Actual arrival/departure delays are outside the current POC scope.

The current POC uses scheduled arrival and departure times for allocation calculations.

Delay handling may be considered as a future enhancement.

---

## 13. Authentication

The POC uses a simple Admin role for protected administrative operations.

The system is designed so that authentication can be extended in the future if required.

---

## 14. Master Data

The system maintains configurable master data for:

- Contact gates
- Remote stands
- Ramp buses

Resources can be marked as:

- Active
- Inactive

Only active resources are considered by the allocation engine.

The POC uses sample master data because real airport operational data is not available.

---

## 15. POC Scope

The current POC includes:

- Flight creation
- Flight validation
- Contact gate allocation
- Remote stand allocation
- Stand compatibility checking
- Immigration compatibility checking
- Stand occupancy and 15-minute buffers
- Stand conflict detection
- Future stand availability calculation
- Stand waiting-time calculation
- Remote-stand bus calculation
- Bus availability checking
- Partial bus allocation when insufficient buses are available
- Configurable airport master data
- Admin resource management
- Authentication
- REST APIs
- PostgreSQL database
- Frontend for flight entry and allocation results

---

## 16. Out of Scope for Current POC

The following are not part of the current POC:

- Real-time aircraft arrival/departure data
- Delay handling
- Automatic reallocation
- Moving flights between remote and contact stands after allocation
- Full enterprise authentication/SSO
- Real airport operational data
- Optimization based on airline preference, terminal walking distance, or other criteria not specified in the requirements

---

## 17. Implementation Status

The current POC scope described in this document has been implemented and demonstrated.

Completed areas include:

- Requirements and business-rule implementation
- FastAPI backend and REST APIs
- PostgreSQL database and SQLAlchemy models
- JWT authentication
- Stand and bus allocation services
- Admin resource APIs
- React frontend
- Frontend-to-backend API integration
- Automated backend tests
- End-to-end POC demonstration

The items listed under "Out of Scope for Current POC" remain outside the current implementation.
