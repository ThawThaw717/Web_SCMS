import { Suspense } from "react"; // display a fallback UI (such as a loading spinner)

async function HealthMessage() {
  const res = await fetch("http://127.0.0.1:8000/api/health");
  const data = await res.json();

  return <h1>{data.message}</h1>;
}

async function HealthDB() {
  const res = await fetch("http://127.0.0.1:8000/api/db-health");
  const data = await res.json();

  return <h1>{data.message}</h1>;
}



export default function HealthPage() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <HealthMessage />
      <HealthDB/>
    </Suspense>
  );
}
