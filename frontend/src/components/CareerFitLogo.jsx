export default function CareerFitLogo({ size = 46 }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 48 48"
      fill="none"
      aria-label="CareerFit"
    >
      <rect width="48" height="48" rx="13" fill="#17181d" />
      <path
        d="M34 15 A 13 13 0 1 0 34 33"
        stroke="#ffffff"
        strokeWidth="4"
        strokeLinecap="round"
      />
      <circle cx="34" cy="15" r="4.2" fill="#d8232a" />
      <circle cx="34" cy="33" r="3" fill="#ffffff" />
    </svg>
  );
}
