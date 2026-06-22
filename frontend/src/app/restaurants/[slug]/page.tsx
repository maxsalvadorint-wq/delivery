import { getRestaurantBySlug } from "@/modules/restaurant/services/restaurant.service";
export default async function RestaurantPage({
  params,
}: {
  params: { slug: string };
}) {
  const restaurant = await getRestaurantBySlug(params.slug);

  if (!restaurant) {
    return (
      <div className="container mx-auto py-10">
        <h1 className="text-2xl font-bold">Restaurante no encontrado</h1>
      </div>
    );
  }

  return (
    <main className="container mx-auto px-4 py-10">
      <h1 className="text-4xl font-bold">
        {restaurant.name}
      </h1>

      <p className="text-gray-600 mt-2">
        {restaurant.description}
      </p>

      <div className="mt-6">
        <p><b>Dirección:</b> {restaurant.address}</p>
        <p><b>Ciudad:</b> {restaurant.city}</p>
        <p><b>Teléfono:</b> {restaurant.phone}</p>
      </div>
    </main>
  );
}