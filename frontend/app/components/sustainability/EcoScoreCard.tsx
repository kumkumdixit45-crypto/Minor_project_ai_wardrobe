type Props = {
  score: number;
};

export default function EcoScoreCard({ score }: Props) {
  return (
    <div className="p-4 border rounded">
      <h4 className="font-semibold">Eco Score</h4>
      <p className="text-2xl">{score}/100</p>
    </div>
  );
}
