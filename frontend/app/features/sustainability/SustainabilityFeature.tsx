"use client";

import { useState } from "react";
import EcoScoreCard from "@/app/components/sustainability/EcoScoreCard";
import { api } from "@/app/services/api";
import Button from "@/app/components/ui/Button";

export default function SustainabilityFeature() {
  const [score, setScore] = useState<number | null>(null);

  const analyze = async () => {
    const res = await api("/sustainability/analyze", {
      method: "POST",
      body: JSON.stringify({
        user_email: "demo@gmail.com",
        cost: 2000,
        wear_count: 20,
      }),
    });
    setScore(res.eco_score);
  };

return (
    <div>
      <Button label="Analyze Sustainability" onClick={analyze} />
      {score !== null && <EcoScoreCard score={score} />}
    </div>
  );
}
