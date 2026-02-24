"use client";

import { useState } from "react";
import { addWardrobeItem } from "@/app/services/wardrobeService";
import Button from "../ui/Button";

export default function WardrobeForm() {
  const [category, setCategory] = useState("");
  const [color, setColor] = useState("");

  const submit = async () => {
    await addWardrobeItem({
      user_email: "demo@gmail.com",
      category,
      color,
      season: "summer",
    });
    alert("Item added");
  };

  return (
    <div className="space-y-2">
      <input
        placeholder="Category"
        className="border p-2 w-full"
        onChange={(e) => setCategory(e.target.value)}
      />
      <input
        placeholder="Color"
        className="border p-2 w-full"
        onChange={(e) => setColor(e.target.value)}
      />
      <Button label="Add Item" onClick={submit} />
    </div>
  );
}
