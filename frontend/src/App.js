import { useState } from "react";

function App() {
  const [symptoms, setSymptoms] = useState("");
  const [allergies, setAllergies] = useState("");
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleSubmit = async () => {
    setLoading(true);
    setError("");
    setResult("");

    try {
      const response = await fetch("http://localhost:8000/recommend", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ symptoms, allergies }),
      });

      if (!response.ok) {
        throw new Error("API error");
      }

      const data = await response.json();
      setResult(data.recommendation);
    } catch (err) {
      setError("Unable to fetch recommendation. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  const formatText = (text) => {
    return text.split("\n").map((line, index) => {
      if (line.startsWith("**") && line.endsWith("**")) {
        return (
          <h3 key={index} style={styles.sectionTitle}>
            {line.replace(/\*\*/g, "")}
          </h3>
        );
      }

      if (line.startsWith("-") || line.match(/^\d+\./)) {
        return (
          <li key={index} style={styles.listItem}>
            {line.replace(/^\d+\.\s*/, "")}
          </li>
        );
      }

      return (
        <p key={index} style={styles.paragraph}>
          {line}
        </p>
      );
    });
  };

  return (
    <div style={styles.page}>
      <div style={styles.container}>
        <h1>DietSense AI</h1>

        <label>Symptoms</label>
        <input
          style={styles.input}
          value={symptoms}
          onChange={(e) => setSymptoms(e.target.value)}
          placeholder="e.g. high blood pressure"
        />

        <label>Allergies</label>
        <input
          style={styles.input}
          value={allergies}
          onChange={(e) => setAllergies(e.target.value)}
          placeholder="e.g. peanuts"
        />

        <button style={styles.button} onClick={handleSubmit} disabled={loading}>
          {loading ? "Generating..." : "Get Recommendation"}
        </button>

        {error && <p style={styles.error}>{error}</p>}

        {result && (
          <div style={styles.resultBox}>
            <h2>AI Recommendation</h2>
            <div>{formatText(result)}</div>
          </div>
        )}
      </div>
    </div>
  );
}

const styles = {
  page: {
    backgroundColor: "#f5f7fa",
    minHeight: "100vh",
    paddingTop: "40px",
  },
  container: {
    maxWidth: "700px",
    margin: "auto",
    padding: "30px",
    background: "#fff",
    borderRadius: "10px",
    boxShadow: "0 4px 12px rgba(0,0,0,0.1)",
    fontFamily: "Arial, sans-serif",
  },
  input: {
    width: "100%",
    padding: "10px",
    marginTop: "6px",
    marginBottom: "15px",
    borderRadius: "5px",
    border: "1px solid #ccc",
  },
  button: {
    width: "100%",
    padding: "12px",
    fontSize: "16px",
    cursor: "pointer",
    backgroundColor: "#4f46e5",
    color: "#fff",
    border: "none",
    borderRadius: "5px",
  },
  resultBox: {
    marginTop: "30px",
    background: "#eef4ff",
    padding: "20px",
    borderRadius: "8px",
    maxHeight: "400px",
    overflowY: "auto",
  },
  sectionTitle: {
    marginTop: "15px",
    color: "#1f2937",
  },
  paragraph: {
    lineHeight: "1.6",
  },
  listItem: {
    marginLeft: "20px",
    lineHeight: "1.6",
  },
  error: {
    color: "red",
    marginTop: "15px",
  },
};

export default App;
