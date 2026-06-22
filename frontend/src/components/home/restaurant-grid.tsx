import RestaurantCard from "@/modules/restaurant/components/restaurant-card";
import { getRestaurants } from "@/modules/restaurant/services/restaurant.service";

export default async function RestaurantGrid() {
  const restaurants = await getRestaurants();

  return (
    <section className="py-10">
      <h2 className="text-2xl font-bold mb-6">
        Restaurantes
      </h2>

      <div className="grid md:grid-cols-3 gap-6">
        {restaurants.map((r: any) => (
          <RestaurantCard key={r.id} restaurant={r} />
        ))}
      </div>
    </section>
  );
}