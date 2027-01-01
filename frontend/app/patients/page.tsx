import { Suspense } from "react";

type Patients = {
  id: number;
  name: string;
  gender: string | null;
  phone: string | null;
};
async function PatientTable() {
  const res = await fetch("http://127.0.0.1:8000/api/patients");
  const data: Patients[] = await res.json();
  return (
    <table>
      <thead>
        <tr>
          <th>ID</th>
          <th>Name</th>
          <th>Gender</th>
          <th>Phone</th>
        </tr>
      </thead>
      <tbody>
        {data.map((patient) => (
          <tr key={patient.id}>
            <td>{patient.id}</td>
            <td>{patient.name}</td>
            <td>{patient.gender}</td>
            <td>{patient.phone}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}

export default function PatienPage() {
  return (
    <Suspense fallback={<p>Loading...</p>}>
      <PatientTable />
    </Suspense>
  );
}
