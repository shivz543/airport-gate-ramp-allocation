const API_BASE_URL = "http://localhost:8000";

export async function createFlight(flightData) {
  const response = await fetch(`${API_BASE_URL}/api/flights`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(flightData),
  });

  if (!response.ok) {
    throw new Error("Failed to create flight");
  }

  return response.json();
}
export async function allocateFlight(flightId) {
  const response = await fetch(
    `${API_BASE_URL}/api/flights/${flightId}/allocate`,
    {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
    }
  );

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);
    throw new Error(
      errorData?.detail || "Failed to allocate flight"
    );
  }

  return response.json();
}
export async function getFlights() {
  const response = await fetch(`${API_BASE_URL}/api/flights/`);

  if (!response.ok) {
    throw new Error("Failed to fetch flights");
  }

  return response.json();
}
export async function login(username, password) {
  const response = await fetch(`${API_BASE_URL}/api/auth/login`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      username,
      password,
    }),
  });

  if (!response.ok) {
    const errorData = await response.json().catch(() => null);

    throw new Error(
      typeof errorData?.detail === "string"
        ? errorData.detail
        : "Login failed"
    );
  }

  return response.json();
}
export async function getContactGates() {
  const token = localStorage.getItem("access_token");

  const response = await fetch(`${API_BASE_URL}/api/admin/contact-gates`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    throw new Error("Failed to fetch contact gates");
  }

  return response.json();
}

export async function getRemoteStands() {
  const token = localStorage.getItem("access_token");

  const response = await fetch(`${API_BASE_URL}/api/admin/remote-stands`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    throw new Error("Failed to fetch remote stands");
  }

  return response.json();
}

export async function getBuses() {
  const token = localStorage.getItem("access_token");

  const response = await fetch(`${API_BASE_URL}/api/admin/buses`, {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  });

  if (!response.ok) {
    throw new Error("Failed to fetch buses");
  }

  return response.json();
}