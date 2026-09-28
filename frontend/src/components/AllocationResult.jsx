function formatDateTime(value) {
  if (!value) {
    return "-";
  }

  const date = new Date(value);

  if (Number.isNaN(date.getTime())) {
    return value;
  }

  return date.toLocaleString("en-IN", {
    day: "2-digit",
    month: "short",
    year: "numeric",
    hour: "2-digit",
    minute: "2-digit",
  });
}
function AllocationResult({ result }) {
  if (!result) {
    return null;
  }

  const isRemoteStand = result.stand_type === "Remote Stand";

  return (
    <section className="card allocation-result">
      <h2>Allocation Result</h2>
      <p className="result-subtitle">
        Flight{result.aircraft_code}.{result.aircraft_code}
      </p>
      <div className="result-row">
        <span>Status</span>
        <strong>{result.allocation_status}</strong>
      </div>

      <div className="result-row">
        <span>Stand</span>
        <strong>{result.allocated_stand || "Not allocated"}</strong>
      </div>

      <div className="result-row">
        <span>Stand Type</span>
        <strong>{result.stand_type || "-"}</strong>
      </div>

      {result.waiting_time && (
        <div className="result-row">
          <span>Waiting Time</span>
          <strong>{result.waiting_time}</strong>
        </div>
      )}

      {result.available_at && (
        <div className="result-row">
          <span>Available At</span>
          <strong>{formatDateTime(result.available_at)}</strong>
        </div>
      )}

      {isRemoteStand && (
        <div className="bus-section">
          <h3>Bus Allocation</h3>

          <div className="result-row">
            <span>Buses Required</span>
            <strong>{result.buses_required ?? 0}</strong>
          </div>

          <div className="result-row">
            <span>Buses Allocated</span>
            <strong>{result.bus_details?.length ?? 0}</strong>
          </div>

          {result.bus_details?.length > 0 && (
            <div className="bus-list">
              {result.bus_details.map((busId) => (
                <span className="bus-badge" key={busId}>
                  {busId}
                </span>
              ))}
            </div>
          )}

          {result.remaining_bus_requirement > 0 && (
            <div className="result-row">
              <span>Remaining Bus Requirement</span>
              <strong>{result.remaining_bus_requirement}</strong>
            </div>
          )}
        </div>
      )}
    </section>
  );
}

export default AllocationResult;