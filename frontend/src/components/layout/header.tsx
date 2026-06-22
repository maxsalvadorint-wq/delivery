"use client";

import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";

export default function Header() {
  return (
    <header className="border-b bg-white sticky top-0 z-50">
      <div className="max-w-6xl mx-auto px-4 py-3 flex items-center justify-between gap-4">
        
        <h1 className="font-bold text-xl">
          DELIVERY
        </h1>

        <div className="flex-1 max-w-md">
          <Input placeholder="Buscar restaurantes o comida..." />
        </div>

        <Button>
          Ingresar
        </Button>

      </div>
    </header>
  );
}