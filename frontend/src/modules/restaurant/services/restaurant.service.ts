import { apiFetch } from "@/shared/lib/api";

export async function getRestaurants() {
  return apiFetch("/api/v1/restaurants/");
}

export async function getRestaurantBySlug(slug: string) {
  return apiFetch(`/api/v1/restaurants/${slug}`);
}