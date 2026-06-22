const BASE_URL = process.env.NEXT_PUBLIC_API_URL;

export async function apiFetch(url: string, options?: RequestInit) {
  const res = await fetch(`${BASE_URL}${url}`, options);

  if (!res.ok) {
    const errorText = await res.text();
    console.error("API ERROR STATUS:", res.status);
    console.error("API ERROR BODY:", errorText);
    console.log("BASE_URL:", process.env.NEXT_PUBLIC_API_URL);
    console.log("FULL URL:", `${BASE_URL}${url}`);
    throw new Error(errorText || "API Error");
  }

  return res.json();
}