import { api } from "./api";

export function getOutfitRecommendation(payload: any) {
  return api("/styling/recommend", {
    method: "POST",
    body: JSON.stringify(payload),
  });
}
