// React without a build step: htm gives JSX-like templates in plain JavaScript.
const html = htm.bind(React.createElement);

function App() {
  const [health, setHealth] = React.useState("checking...");
  React.useEffect(() => {
    fetch("/api/health").then(r => r.json()).then(d => setHealth(d.status)).catch(() => setHealth("error"));
  }, []);
  return html`<main>
    <h1>HunarSetu · हुनरसेतु</h1>
    <p>Stage 0: React is running. Server status: ${health}</p>
  </main>`;
}

ReactDOM.createRoot(document.getElementById("root")).render(html`<${App} />`);
