import React from 'react';
import { createRoot } from 'react-dom/client';
import './style.css';

const futures = [
  { id: 'F-001', probability: 0.71, mutation: 'shadow-route + identity rotation' },
  { id: 'F-002', probability: 0.58, mutation: 'honeypot clone + egress narrowing' },
  { id: 'F-003', probability: 0.43, mutation: 'container DNA regeneration canary' },
];

function App() {
  return (
    <main className="shell">
      <section className="hero">
        <p className="eyebrow">ZT-AICSHS Autonomous Defense OS</p>
        <h1>Zero-Trust Autonomous AI Cloud with Self-Healing Cognitive Security</h1>
        <p>Live cognitive immune memory, temporal trust waves, swarm defense topology, and cyber-future prediction in one command surface.</p>
      </section>
      <section className="grid">
        <article className="card"><h2>Trust Wave</h2><div className="meter"><span style={{ width: '68%' }} /></div><p>Session trust mutates every event; TTL: 60s guarded.</p></article>
        <article className="card"><h2>Swarm Map</h2><p className="big">1,248</p><p>ephemeral defenders available for quorum containment.</p></article>
        <article className="card"><h2>Healing Fabric</h2><p className="big">3</p><p>shadow deployments prewarmed for high-risk services.</p></article>
      </section>
      <section className="card wide">
        <h2>Cyber Future Predictions</h2>
        {futures.map((future) => <div className="future" key={future.id}><strong>{future.id}</strong><span>{Math.round(future.probability * 100)}%</span><em>{future.mutation}</em></div>)}
      </section>
    </main>
  );
}

createRoot(document.getElementById('root')!).render(<App />);
