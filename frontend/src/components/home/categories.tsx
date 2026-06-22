const categories = [
  "Pollerías",
  "Pizzerías",
  "Chifas",
  "Hamburguesas"
];

export default function Categories() {
  return (
    <section className="py-10">
      <h2 className="text-2xl font-bold mb-6">
        Categorías
      </h2>

      <div className="flex gap-4 flex-wrap">
        {categories.map((category) => (
          <div
            key={category}
            className="px-4 py-2 rounded-lg border"
          >
            {category}
          </div>
        ))}
      </div>
    </section>
  );
}