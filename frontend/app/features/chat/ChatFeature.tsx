"use client";

import { useState } from "react";
import { sendChatMessage } from "@/app/services/chatService";
import Button from "@/app/components/ui/Button";

export default function ChatFeature() {
  const [message, setMessage] = useState("");
  const [reply, setReply] = useState("");

  const send = async () => {
    const res = await sendChatMessage(message);
    setReply(res.reply);
  };

return (
    <div className="space-y-2">
      <input
        className="border p-2 w-full"
        placeholder="Ask your stylist..."
        onChange={(e) => setMessage(e.target.value)}
      />
      <Button label="Send" onClick={send} />
      {reply && <p className="text-gray-600">{reply}</p>}
    </div>
  );
}
