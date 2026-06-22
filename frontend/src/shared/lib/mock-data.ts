import { Restaurant } from "@/modules/restaurant/types/restaurant";

export const restaurants: Restaurant[] = [
  {
    id: 1,
    owner_id: null,
    name: "Rico Pollo",
    slug: "rico-pollo",
    description: "Pollo a la brasa y más",
    address: "Av. Central 123",
    city: "Lima",
    phone: "999999999",
    logo_url: null,
    cover_url:
      "https://images.unsplash.com/photo-1600891964092-4316c288032e",
    is_active: true,
  },
  {
    id: 2,
    owner_id: null,
    name: "Pizza House",
    slug: "pizza-house",
    description: "Las mejores pizzas",
    address: "Jr. Pizza 456",
    city: "Lima",
    phone: "988888888",
    logo_url: null,
    cover_url:
      "https://images.unsplash.com/photo-1513104890138-7c749659a591",
    is_active: true,
  },
  {
    id: 3,
    owner_id: null,
    name: "Chifa Oriental",
    slug: "chifa-oriental",
    description: "Comida china peruana",
    address: "Av. China 789",
    city: "Lima",
    phone: "977777777",
    logo_url: null,
    cover_url:
      "https://images.unsplash.com/photo-1517248135467-4c7edcad34c4",
    is_active: true,
  },
];