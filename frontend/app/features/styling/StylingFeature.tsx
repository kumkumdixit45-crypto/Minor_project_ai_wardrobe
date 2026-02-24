"use client";

import { useState } from "react";
import { getOutfitRecommendation } from "@/app/services/stylingService";
import OutfitCard from "@/app/components/stylist/OutfitCard";
import Button from "@/app/components/ui/Button";

export default function StylingFeature() {
  const [outfit, setOutfit] = useState(null);

  const recommend = async () => {
    const res = await getOutfitRecommendation({
      wardrobe: [
        { category: "shirt", color: "white", season: "summer" },
        { category: "jeans", color: "blue", season: "all" },
      ],
      context: { weather: "hot", occasion: "formal" },
    });
    setOutfit(res);
  };

  return (
    <div>
      <Button label="Get Recommendation" onClick={recommend} />
      <OutfitCard outfit={outfit} />
    </div>
  );
}
