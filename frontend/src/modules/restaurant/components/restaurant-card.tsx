import Link from "next/link";
import Image from "next/image";
import { Restaurant } from "@/modules/restaurant/types/restaurant";

export default function RestaurantCard({
  restaurant,
}: {
  restaurant: Restaurant;
}) {
  return (
    <Link href={`/restaurants/${restaurant.slug}`}>
      <div className="border rounded-xl overflow-hidden hover:shadow-lg transition cursor-pointer">

        <Image
          src={
            restaurant.cover_url ||
            "https://images.unsplash.com/photo-1600891964092-4316c288032e"
          }
          alt={restaurant.name}
          width={500}
          height={300}
          className="w-full h-48 object-cover"
        />

        <div className="p-4">
          <h3 className="font-bold text-xl">
            {restaurant.name}
          </h3>

          <p className="text-gray-600 text-sm">
            {restaurant.description}
          </p>
        </div>

      </div>
    </Link>
  );
}