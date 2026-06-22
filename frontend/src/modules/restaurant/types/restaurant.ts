export interface Restaurant {
  id: number;
  owner_id: number | null;

  name: string;
  slug: string;

  description: string | null;

  address: string | null;
  city: string | null;
  phone: string | null;

  logo_url: string | null;
  cover_url: string | null;

  is_active: boolean;
}