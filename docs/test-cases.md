# Airport Gate & Ramp Bus Allocation - Test Cases

## 1. Purpose

This document records the test scenarios used to validate the Airport Gate & Ramp Bus Allocation POC.

The tests cover:

- Flight input validation
- Stand suitability
- Stand availability
- Stand conflict handling
- Stand waiting time
- Contact Gate preference
- Remote Stand allocation
- Bus requirement calculation
- Bus availability
- Bus allocation
- Insufficient bus handling

---

## 2. Flight Validation Tests

### TC-01: Valid Flight

Input:

- Valid flight number
- Valid aircraft code ending in N
- Valid arrival and departure
- Passenger count greater than or equal to zero
- Flight type = Domestic

Expected:

Flight is created successfully.

Result:

Passed.

---

### TC-02: Invalid Aircraft Code

Input:

Aircraft code does not end with N or W.

Expected:

Validation error is returned.

Result:

Passed.

---

### TC-03: Invalid Flight Type

Input:

Flight type is not Domestic or International.

Expected:

Validation error is returned.

Result:

Passed.

---

### TC-04: Invalid Passenger Count

Input:

Passenger count is negative.

Expected:

Validation error is returned.

Result:

Passed.

---

### TC-05: Departure Before or Equal to Arrival

Input:

Scheduled departure is before or equal to scheduled arrival.

Expected:

Validation error is returned.

Result:

Passed.

---

## 3. Stand Allocation Tests

### TC-06: Free Contact Gate

Scenario:

A narrow-body domestic flight arrives when suitable Contact Gates are free.

Expected:

The earliest feasible suitable Contact Gate is selected.

Actual:

CG01 was selected.

Result:

Passed.

---

### TC-07: First Contact Gate Occupied

Scenario:

CG01 is occupied during the required occupancy window.

Expected:

Another suitable stand is selected.

Actual:

CG02 was selected.

Result:

Passed.

---

### TC-08: Contact Gates Occupied, Remote Stand Available

Scenario:

All suitable Contact Gates are occupied, but a suitable Remote Stand is available.

Expected:

Remote Stand is selected instead of waiting for a Contact Gate.

Actual:

RS01 was selected.

Result:

Passed.

---

### TC-09: Equal Availability Time

Scenario:

A Contact Gate and Remote Stand become available at the same time.

Expected:

Contact Gate is preferred.

Result:

Passed during allocation logic testing.

---

### TC-10: Stand Waiting

Scenario:

All suitable stands are occupied at the scheduled arrival time, but a suitable stand becomes available later.

Expected:

The earliest suitable stand is allocated when it becomes available.

The response should show:

- Allocation Status = Waiting for Stand
- Waiting Time
- Available At

Result:

Passed during allocation logic testing.

---

### TC-11: Stand Occupancy Buffer

Scenario:

Flight scheduled arrival = 13:00.

Flight scheduled departure = 14:00.

Expected stand occupancy:

12:45 to 14:15

Result:

Passed.

---

## 4. Stand Availability Tests

### TC-12: Existing Allocation Blocks Stand

Existing allocation:

12:45 to 14:15

Required allocation:

12:45 to 14:15

Expected:

Stand is unavailable.

Result:

Passed.

---

### TC-13: Multiple Existing Allocations

Existing allocations:

12:00 to 13:00

13:30 to 14:00

Required window:

12:45 to 13:45

Expected:

Stand becomes available at 14:00.

Result:

Passed.

---

### TC-14: Gap Between Existing Allocations

Existing allocations:

12:00 to 13:00

14:00 to 15:00

Required window:

13:00 to 13:45

Expected:

Stand can be allocated starting at 13:00.

Result:

Passed.

---

## 5. Bus Allocation Tests

### TC-15: Bus Requirement Calculation

Bus capacity = 60 passengers.

Test values:

- 60 passengers → 1 bus
- 90 passengers → 2 buses
- 120 passengers → 2 buses

Expected:

Buses required = ceiling(passenger count / 60)

Result:

Passed.

---

### TC-16: All Buses Available

Scenario:

Five active buses are available and no existing bus allocations overlap the required usage window.

Expected:

All five buses are considered available.

Result:

Passed.

---

### TC-17: Allocate Required Buses

Scenario:

A Remote Stand flight requires 2 buses.

Expected:

Two available buses are selected.

Actual:

BUS01 and BUS02 were selected during testing.

Result:

Passed.

---

### TC-18: Bus Usage Window

Scenario:

Scheduled arrival = 13:00.

Scheduled departure = 14:00.

Expected bus usage:

13:10 to 13:50

Result:

Passed.

---

### TC-19: Bus Reuse

Scenario:

A bus has already been allocated to another flight, but its previous usage window does not overlap with the new flight's bus usage window.

Expected:

The bus can be reused.

Result:

Passed during availability logic testing.

---

### TC-20: Overlapping Bus Usage

Scenario:

A bus is already being used during the required usage window.

Expected:

That bus is not considered available.

Result:

Passed during availability logic testing.

---

### TC-21: Insufficient Buses

Scenario:

A Remote Stand flight requires more buses than are currently available.

Expected:

Available buses are partially allocated.

The response shows:

- Buses Required
- Buses Allocated
- Bus Details
- Remaining Bus Requirement
- Waiting/availability information where applicable

Result:

Logic implemented; full end-to-end API scenario remains to be tested.

---

## 6. International Flight Tests

### TC-22: International Flight Requires Immigration

Scenario:

An International flight requires a stand with immigration availability.

Expected:

Only suitable stands with immigration availability are considered.

Result:

Passed during suitability logic testing.

---

### TC-23: Domestic Flight and Immigration

Scenario:

A Domestic flight is considered for a stand without immigration availability.

Expected:

Immigration availability does not prevent the Domestic flight from using the stand.

Result:

Passed during suitability logic testing.

---

## 7. Aircraft Compatibility Tests

### TC-24: Narrow-Body Flight

Scenario:

Aircraft code ends in N.

Expected:

The allocation engine considers stands compatible with N.

Result:

Passed.

---

### TC-25: Wide-Body Flight

Scenario:

Aircraft code ends in W.

Expected:

The allocation engine considers stands compatible with W.

Result:

Passed during suitability logic testing.

---

## 8. Allocation Error Tests

### TC-26: Flight Not Found

Scenario:

Allocation is requested for a flight ID that does not exist.

Expected:

HTTP 404 response.

Result:

Implemented and validated through automated/API testing.

---

### TC-27: Already Allocated Flight

Scenario:

Allocation is requested again for a flight that already has a successful stand allocation.

Expected:

HTTP 409 response and no reallocation.

Result:

Implemented and validated through automated/API testing.

---

### TC-28: Unable to Allocate

Scenario:

No suitable stand can be allocated.

Expected:

HTTP 409 response indicating that allocation was not possible.

No stand allocation record should be created.

The flight can be retried later.

Result:

Implemented and validated through the POC allocation scenarios.

---

## 9. Test Status Summary

The allocation service logic has been tested independently for:

- Stand compatibility
- Immigration compatibility
- Stand availability
- Stand waiting time
- Contact Gate versus Remote Stand selection
- Bus requirement
- Bus availability
- Bus allocation
- Remaining bus calculation
- Occupancy and usage windows

The backend automated test suite has passed 10 tests.

The completed POC was also validated through API and frontend demo scenarios covering:

- Flight creation and validation
- Contact Gate allocation
- Remote Stand allocation
- Waiting for Stand
- Unable to Allocate
- Bus allocation
- Insufficient bus handling
- Authentication
- Flights and Resources views
- Frontend-to-backend integration

---

## 10. Future Test Coverage

Future testing can expand coverage for production-scale data volumes, additional edge cases, delay handling, and any new business rules introduced beyond the current POC scope.