# fx-monitor

A small Python tool that fetches EUR exchange rates (USD, GBP) from the
Frankfurter API, with error handling and logging. It's the first stage of a
monitoring project that will add a database, scheduling and dashboards.

## Setup

```bash
git clone https://github.com/web-gigi-git/fx-monitor.git
cd fx-monitor
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run

```bash
python fetch_rates.py
```

Output is printed to the terminal. Successes and errors are logged to
`fx_monitor.log`.

## Roadmap

- Store results in SQLite
- Schedule runs with cron
- Add Prometheus metrics and a Grafana dashboard with alerting
- Write runbooks for failure scenarios