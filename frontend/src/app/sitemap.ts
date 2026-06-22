// src/app/sitemap.ts
import { createServerClient } from '@/lib/utils'; // si no existe, elimínalo
// Si no usas nada, usa mock estático por ahora

const siteUrl = process.env.NEXT_PUBLIC_SITE_URL ?? 'http://localhost:3000';

export default async function sitemap() {
  // ✅ MVP: sitemap básico. Luego lo llenamos con restaurantes desde API.
  return [
    { url: `${siteUrl}/`, changeFrequency: 'daily', priority: 1 },
  ];
}

// Nota: si quieres sitemap con restaurantes desde backend, dime y te lo implemento
// usando tu lib/api.ts y generando URLs por id.