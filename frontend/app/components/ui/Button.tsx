type Props = {
  label: string;
  onClick?: () => void;
};

export default function Button({ label, onClick }: Props) {
  return (
    <button
      onClick={onClick}
      className="px-4 py-2 rounded bg-black text-white hover:bg-gray-800"
    >
      {label}
    </button>
  );
}
