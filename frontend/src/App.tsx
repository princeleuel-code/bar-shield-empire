import "./App.css";

function App() {
  return (
    <div className="app">
      <header className="hero">
        <p className="badge">MVP • Bar Security Tracker</p>
        <h1>Bar Shield</h1>
        <p className="lede">
          Detect theft from CCTV, track nightly ROI, and keep staff focused on guests.
        </p>
        <div className="cta-row">
          <a className="button primary" href="#">Request Demo</a>
          <a className="button ghost" href="#">See How It Works</a>
        </div>
      </header>
      <section className="pillars">
        <article>
          <h2>Live Monitoring</h2>
          <p>Connect your bar cams and receive alerts for suspicious pours or cash moves.</p>
        </article>
        <article>
          <h2>Shift Insights</h2>
          <p>Daily summaries flag anomalies, highlight top performers, and estimate losses.</p>
        </article>
        <article>
          <h2>Easy Setup</h2>
          <p>Drop-in deployment with minimal hardware changes and responsive support.</p>
        </article>
      </section>
    </div>
  );
}

export default App;
