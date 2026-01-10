const express = require("express");
const path = require("path");
const client = require("prom-client");

const app = express();

// ---- Prometheus metrics ----
client.collectDefaultMetrics();

const httpRequestDuration = new client.Histogram({
  name: "http_request_duration_seconds",
  help: "Duration of HTTP requests in seconds",
  labelNames: ["method", "route", "status"],
  buckets: [0.01, 0.05, 0.1, 0.25, 0.5, 1, 2, 5]
});

const httpRequestsTotal = new client.Counter({
  name: "http_requests_total",
  help: "Total HTTP requests",
  labelNames: ["method", "route", "status"]
});

function routeLabel(req) {
  // Keep a stable route label for dashboards/alerts
  if (req.path.startsWith("/api")) return "/api";
  if (req.path.startsWith("/slow")) return "/slow";
  if (req.path.startsWith("/health")) return "/health";
  if (req.path.startsWith("/metrics")) return "/metrics";
  return "/";
}

app.use((req, res, next) => {
  const start = process.hrtime.bigint();
  res.on("finish", () => {
    const diffNs = process.hrtime.bigint() - start;
    const seconds = Number(diffNs) / 1e9;
    const route = routeLabel(req);
    const status = String(res.statusCode);

    httpRequestsTotal.labels(req.method, route, status).inc();
    httpRequestDuration.labels(req.method, route, status).observe(seconds);
  });
  next();
});

// ---- Static site ----
app.use(express.static(path.join(__dirname, "public")));

app.get("/", (_req, res) => {
  res.sendFile(path.join(__dirname, "public", "index.html"));
});

// ---- Health endpoint for liveness/readiness patterns ----
app.get("/health", (_req, res) => {
  res.status(200).json({ status: "ok" });
});

// ---- Metrics endpoint ----
app.get("/metrics", async (_req, res) => {
  res.set("Content-Type", client.register.contentType);
  res.end(await client.register.metrics());
});

// ---- API endpoint with optional failure injection ----
// Use ?fail=1 to return 500s
app.get("/api", (req, res) => {
  if (req.query.fail === "1") {
    return res.status(500).json({ error: "simulated_failure" });
  }
  res.json({ message: "ok", ts: new Date().toISOString() });
});

// ---- Slow endpoint to simulate latency ----
// Use ?ms=2000 to change latency
app.get("/slow", async (req, res) => {
  const ms = Math.min(Number(req.query.ms || 1500), 10000);
  await new Promise(r => setTimeout(r, ms));
  res.json({ message: "slow_ok", ms });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`Express app running on port ${PORT}`));

//  ---- Define a custom counter for button clicks  ---- 
const buttonClickCounter = new client.Counter({
  name: 'app_button_clicks_total',
  help: 'Total number of times the primary button was clicked',
  labelNames: ['button_id']
});

//  ---- Create an endpoint to receive the click event from the front-end  ---- 
app.post('/api/track-click', (req, res) => {
  const { id } = req.body;
  buttonClickCounter.inc({ button_id: id || 'unknown' });
  res.status(200).send('Click tracked');
});
