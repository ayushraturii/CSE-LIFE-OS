export default function Card({ title, children, right }) {
  return (
    <div className="card">
      <div className="card-header">
        <h3>{title}</h3>
        {right}
      </div>
      <div>{children}</div>
    </div>
  );
}
