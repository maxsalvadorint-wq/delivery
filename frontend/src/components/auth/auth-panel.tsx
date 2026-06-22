"use client";

import { useState } from "react";
import { LogIn, UserPlus } from "lucide-react";

import { loginUser } from "@/lib/api";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { cn } from "@/lib/utils";
import { useRouter } from "next/navigation";

type AuthMode = "login" | "register";

export function AuthPanel() {
  const router = useRouter();
  const [mode, setMode] = useState<AuthMode>("login");
  const [message, setMessage] = useState("");
  const [status, setStatus] = useState<"idle" | "success" | "error">("idle");
  const [isLoading, setIsLoading] = useState(false);

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();

    setIsLoading(true);
    setMessage("");
    setStatus("idle");

    const form = event.currentTarget;
    const formData = new FormData(form);

    try {
      if (mode === "register") {
        await fetch("http://127.0.0.1:8000/api/v1/auth/register", {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            full_name: formData.get("full_name"),
            email: formData.get("email"),
            password: formData.get("password"),
          }),
        });

        setMode("login");
        setStatus("success");
        setMessage("Cuenta creada. Ahora inicia sesión.");
      } else {
        const res = await loginUser({
          email: String(formData.get("email")),
          password: String(formData.get("password")),
        });

        localStorage.setItem("delivery_token", res.access_token);

        setStatus("success");
        setMessage("Ingreso correcto.");

        router.push("/home");
      }

      form.reset();
    } catch (error) {
      setStatus("error");
      setMessage(
        error instanceof Error
          ? error.message
          : "Error en la solicitud"
      );
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <section className="w-full max-w-md rounded-lg border border-border bg-background p-5 shadow-sm">
      <div className="grid grid-cols-2 overflow-hidden rounded-md border border-border">
        <button
          className={cn(
            "flex h-11 items-center justify-center gap-2 text-sm font-semibold",
            { "bg-foreground text-background": mode === "login" }
          )}
          onClick={() => setMode("login")}
          type="button"
        >
          <LogIn className="h-4 w-4" />
          Ingresar
        </button>

        <button
          className={cn(
            "flex h-11 items-center justify-center gap-2 text-sm font-semibold",
            { "bg-foreground text-background": mode === "register" }
          )}
          onClick={() => setMode("register")}
          type="button"
        >
          <UserPlus className="h-4 w-4" />
          Registro
        </button>
      </div>

      <form className="mt-5 grid gap-4" onSubmit={handleSubmit}>
        {mode === "register" && (
          <label className="grid gap-2 text-sm font-semibold">
            Nombre completo
            <Input name="full_name" />
          </label>
        )}

        <label className="grid gap-2 text-sm font-semibold">
          Email
          <Input name="email" type="email" required />
        </label>

        <label className="grid gap-2 text-sm font-semibold">
          Contraseña
          <Input name="password" type="password" required />
        </label>

        <Button type="submit" disabled={isLoading}>
          {isLoading
            ? "Procesando..."
            : mode === "login"
            ? "Ingresar"
            : "Crear cuenta"}
        </Button>
      </form>

      <p
        className={cn("mt-4 min-h-5 text-sm", {
          "text-green-600": status === "success",
          "text-red-600": status === "error",
        })}
      >
        {message}
      </p>
    </section>
  );
}