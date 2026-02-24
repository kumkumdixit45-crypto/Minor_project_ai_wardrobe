type Props = {
  outfit: any;
};

export default function OutfitCard({ outfit }: Props) {
  if (!outfit) return null;

  return (
    <div className="border p-4 rounded mt-4">
      <h3 className="font-semibold">Recommended Outfit</h3>
      <ul className="list-disc ml-4">
        {outfit.items.map((i: string, idx: number) => (
          <li key={idx}>{i}</li>
        ))}
      </ul>
      <p className="text-sm text-gray-500 mt-2">
        {outfit.explanation.join(", ")}
      </p>
    </div>
  );
}
