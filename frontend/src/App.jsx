import GeminiPing from "./components/GeminiPing.jsx";

export default function App() {
  return (
    <main style={{ fontFamily: "system-ui, sans-serif", maxWidth: 720, margin: "3rem auto", padding: "0 1rem" }}>
      <h1>Resume Analyzer</h1>
      <GeminiPing />
    </main>
  );
}
