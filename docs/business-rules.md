# Airport Gate & Ramp Bus Allocation - Business Rules

## 1. Aircraft Category

The aircraft category is determined from the final character of the aircraft code.

- `N` = Narrow-body / Domestic
- `W` = Wide-body / International

The allocation engine derives the category from the aircraft code when evaluating stand compatibility.

---

## 2. Flight Type

A flight can be:

- Domestic
- International

International flights require immigration access.

Domestic flights do not require immigration access.

---

## 3. Contact Gate Rules

A Contact Gate represents an airport gate equipped with an aerobridge.

Each Contact Gate has:

- Gate code
- Aircraft compatibility
- Immigration availability
- Active/Inactive status

Contact-gate aircraft compatibility is fixed.

For the POC:

| Gate | Aircraft Compatibility | Immigration |
|---|---|---|
| CG01 | N | No |
| CG02 | N | Yes |
| CG03 | N | No |
| CG04 | W | Yes |
| CG05 | W | Yes |

---

## 4. Remote Stand Rules

Each Remote Stand has:

- Stand code
- Aircraft compatibility
- Immigration availability
- Active/Inactive status

For the POC, both Remote Stands support both aircraft categories and have immigration access.

| Stand | Aircraft Compatibility | Immigration |
|---|---|---|
| RS01 | N, W | Yes |
| RS02 | N, W | Yes |

---

## 5. Stand Suitability

A stand is suitable for a flight only when:

1. The stand is active.
2. The stand is compatible with the aircraft category.
3. The immigration requirement is satisfied.

For an International flight:

```text
immigration_available = Yes
is required.

For a Domestic flight, immigration availability does not restrict the stand.

---

## 6. Stand Occupancy

The stand occupancy window includes a 15-minute buffer before arrival and a 15-minute buffer after departure.

Occupancy Start = Scheduled Arrival - 15 minutes

Occupancy End = Scheduled Departure + 15 minutes

Two flights cannot use the same stand when their occupancy windows overlap.

---

## 7. Stand Selection Priority

The allocation engine considers all suitable active stands.

The selection rule is:

1. Find the earliest time at which each suitable stand can accommodate the flight.
2. Select the stand with the earliest feasible availability.
3. If a Contact Gate and Remote Stand have the same availability time, select the Contact Gate.

The system does not wait for a Contact Gate when a suitable Remote Stand is available earlier.

---

## 8. Stand Waiting

If a suitable stand is not available at the scheduled arrival time but becomes available later:

- Allocate the earliest suitable future availability.
- Set the allocation status to Waiting for Stand.
- Return the exact available_at timestamp.
- Return the calculated waiting_time.

If the stand is available at the required time:

- Set the allocation status to Allocated.
- Waiting time is zero.

---

## 9. No Suitable Stand

If no suitable stand can be allocated at all:

- The allocation attempt is considered Unable to Allocate.
- No stand_allocations record is created.
- The flight remains available for a later allocation retry.

---

## 10. Successful Allocation and Reallocation

Once a flight has been successfully allocated:

- The flight is not reallocated.
- The allocated stand remains unchanged.
- A later Contact Gate becoming available does not cause automatic reassignment.

This applies to both Allocated and Waiting for Stand states.

---

## 11. Remote Stand Bus Requirement

A flight assigned to a Remote Stand requires ramp buses.

Each bus has a capacity of 60 passengers.

The required number of buses is:

Buses Required = Ceiling(Passenger Count / 60)

Examples:

| Passengers | Buses Required |
|---:|---:|
| 60 | 1 |
| 61 | 2 |
| 120 | 2 |
| 121 | 3 |

---

## 12. Bus Usage Window

A bus is considered in use during:

Usage Start = Scheduled Arrival + 10 minutes

Usage End = Scheduled Departure - 10 minutes

Example:

Arrival = 13:00

Departure = 14:00

Bus Usage = 13:10 - 13:50

A bus can be reused by another flight when the two bus usage windows do not overlap.

---

## 13. Bus Allocation

For a Remote Stand flight:

1. Calculate the number of buses required.
2. Find active buses.
3. Check whether each bus has an overlapping allocation.
4. Select available buses up to the required number.
5. Create one bus allocation record for each assigned bus.

The same bus must not be allocated to overlapping usage windows.

---

## 14. Insufficient Buses

If fewer buses are available than required:

- Allocate the available buses.
- Do not allocate the same bus during an overlapping usage window.
- Return:
  - Buses required
  - Buses allocated
  - Bus details
  - Remaining bus requirement
  - Waiting/availability information where applicable

---

## 15. Active and Inactive Resources

Contact Gates, Remote Stands, and Buses can be marked:

- Active
- Inactive

Only active resources are considered by the allocation engine.

Inactive resources remain in the database and are not deleted.

---

## 16. Master Data

The POC uses sample master data because real airport operational data is not available.

The master data is configurable so that the resource count can later be expanded from:

5 Contact Gates  
2 Remote Stands  
5 Buses

to the original:

40 Contact Gates  
12 Remote Stands  
25 Buses

without changing the core allocation rules.

---

## 17. Current POC Timing

The current POC uses scheduled arrival and scheduled departure times.

Actual aircraft movement and operational delays are outside the current POC.

---

## 18. Authentication

The POC uses a single Admin role for protected administrative operations.

More detailed role-based access control can be added in a future version if required.

---

## Implementation Status

The business rules documented here are the rules implemented by the current POC allocation service.
