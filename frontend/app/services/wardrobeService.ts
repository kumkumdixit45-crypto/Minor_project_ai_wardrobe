import { api } from "./api";

export function addWardrobeItem(item: any) {
  return api("/wardrobe/add", {
    method: "POST",
    body: JSON.stringify(item),
  });
}

export function getWardrobe(email: string) {
  return api(`/wardrobe/user/${email}`);
}
