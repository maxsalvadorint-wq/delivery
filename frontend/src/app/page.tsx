import Hero from "@/components/home/hero";
import Categories from "@/components/home/categories";
import RestaurantGrid from "@/components/home/restaurant-grid";

export default function HomePage() {
  return (
    <main className="container mx-auto px-4">
      <Hero />
      <Categories />
      <RestaurantGrid />
    </main>
  );
}