import { api } from "./api";

export function sendChatMessage(message: string) {
  return api("/chat", {
    method: "POST",
    body: JSON.stringify({ message }),
  });
}
