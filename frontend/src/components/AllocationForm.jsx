import { useState } from "react";

function AllocationForm({ onSubmit, isAllocated }) {
  const [formData, setFormData] = useState({
    flight_number: "",
    aircraft_code: "",
    scheduled_arrival: "",
    scheduled_departure: "",
    passenger_count: "",
    flight_type: "",
  });

  function handleChange(event) {
    const { name, value } = event.target;

    setFormData((previous) => ({
      ...previous,
      [name]: value,
    }));
  }

  function handleSubmit(event) {
    event.preventDefault();
    onSubmit(formData);
  }

  return (
    <section className="card">
      <h2>Flight Allocation</h2>

      <form className="flight-form" onSubmit={handleSubmit}>
        <div className="form-group">
          <label htmlFor="flightNumber">Flight Number</label>
          <input
            id="flightNumber"
            name="flight_number"
            type="text"
            placeholder="e.g. AI101"
            value={formData.flight_number}
            onChange={handleChange}
          />
        </div>

        <div className="form-group">
          <label htmlFor="aircraftCode">Aircraft Code</label>
          <input
            id="aircraftCode"
            name="aircraft_code"
            type="text"
            placeholder="e.g. A320N"
            value={formData.aircraft_code}
            onChange={handleChange}
          />
        </div>

        <div className="form-group">
          <label htmlFor="arrival">Scheduled Arrival</label>
          <input
            id="arrival"
            name="scheduled_arrival"
            type="datetime-local"
            value={formData.scheduled_arrival}
            onChange={handleChange}
          />
        </div>

        <div className="form-group">
          <label htmlFor="departure">Scheduled Departure</label>
          <input
            id="departure"
            name="scheduled_departure"
            type="datetime-local"
            value={formData.scheduled_departure}
            onChange={handleChange}
          />
        </div>

        <div className="form-group">
          <label htmlFor="passengerCount">Passenger Count</label>
          <input
            id="passengerCount"
            name="passenger_count"
            type="number"
            min="0"
            placeholder="e.g. 120"
            value={formData.passenger_count}
            onChange={handleChange}
          />
        </div>

        <div className="form-group">
          <label htmlFor="flightType">Flight Type</label>
          <select
            id="flightType"
            name="flight_type"
            value={formData.flight_type}
            onChange={handleChange}
          >
            <option value="">Select flight type</option>
            <option value="Domestic">Domestic</option>
            <option value="International">International</option>
          </select>
        </div>

        <button 
        type="submit" 
        className="allocate-button"
        disabled={isAllocated}
        >
            {isAllocated ? "Flight Allocated" : "Allocate Flight"}
        </button>
      </form>
    </section>
  );
}

export default AllocationForm;