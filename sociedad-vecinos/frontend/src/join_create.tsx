import { useState } from "react";
import { motion } from "framer-motion";
import { Button } from "@/components/ui/button";
import { Card, CardContent } from "@/components/ui/card";

export default function Onboarding() {
  const [step, setStep] = useState("choice");
  const [communityName, setCommunityName] = useState("");
  const [communityCode, setCommunityCode] = useState("");

  const handleCreate = async () => {
    const res = await fetch("/api/create-community", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ communityName }),
    });
    const data = await res.json();
    alert("Comunidad creada: " + data.code);
  };

  const handleJoin = async () => {
    const res = await fetch("/api/join-community", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ communityCode }),
    });
    const data = await res.json();
    alert("Te uniste a: " + data.communityName);
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100 p-4">
      <Card className="w-full max-w-md shadow-xl rounded-2xl">
        <CardContent className="p-6">
          {step === "choice" && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
              <h1 className="text-2xl font-bold mb-4 text-center">
                ¡Bienvenido a Sociedad de Vecinos!
              </h1>
              <p className="text-center mb-6 text-gray-600">
                ¿Qué deseas hacer?
              </p>

              <div className="flex flex-col gap-3">
                <Button className="rounded-2xl p-4" onClick={() => setStep("create")}>
                  Administrar una comunidad
                </Button>
                <Button
                  className="rounded-2xl p-4"
                  variant="outline"
                  onClick={() => setStep("join")}
                >
                  Unirme mediante un código
                </Button>
              </div>
            </motion.div>
          )}

          {step === "create" && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
              <h2 className="text-xl font-semibold mb-4 text-center">Crear comunidad</h2>
              <input
                type="text"
                className="w-full p-3 border rounded-xl mb-4"
                placeholder="Nombre de la comunidad"
                value={communityName}
                onChange={(e) => setCommunityName(e.target.value)}
              />
              <Button className="w-full rounded-2xl p-4" onClick={handleCreate}>
                Crear
              </Button>
              <Button
                variant="ghost"
                className="w-full mt-3"
                onClick={() => setStep("choice")}
              >
                Regresar
              </Button>
            </motion.div>
          )}

          {step === "join" && (
            <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
              <h2 className="text-xl font-semibold mb-4 text-center">Unirse a comunidad</h2>
              <input
                type="text"
                className="w-full p-3 border rounded-xl mb-4"
                placeholder="Código de comunidad"
                value={communityCode}
                onChange={(e) => setCommunityCode(e.target.value)}
              />
              <Button className="w-full rounded-2xl p-4" onClick={handleJoin}>
                Unirse
              </Button>
              <Button
                variant="ghost"
                className="w-full mt-3"
                onClick={() => setStep("choice")}
              >
                Regresar
              </Button>
            </motion.div>
          )}
        </CardContent>
      </Card>
    </div>
  );
}
