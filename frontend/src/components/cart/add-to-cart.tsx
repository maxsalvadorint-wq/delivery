"use client";

import { useCart } from "@/lib/cart-store";

export default function AddToCartButton({
  item,
}: {
  item: { id: string; name: string; price: number };
}) {
  const addItem = useCart((state) => state.addItem);

  return (
    <button
      onClick={() => addItem(item)}
      className="bg-black text-white px-4 py-2 rounded-lg"
    >
      Agregar
    </button>
  );
}