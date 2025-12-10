# Мониторинг SLO (p95 latency) с Prometheus и Grafana

## SLO
p95 request latency < 1 сек.

## Окружение
- Python-сервис на порту 8000 с метрикой `request_latency_seconds`
- Prometheus (порт 9090)
- Grafana (порт 3000)

## Метрики
Используется Histogram:
- `request_latency_seconds_bucket`
- `request_latency_seconds_sum`
- `request_latency_seconds_count`

## Prometheus
Файл `prometheus.yml`:
- `job_name: ml_service`
- `target: host.docker.internal:8000`

## Grafana

PromQL для панели (p95 latency):
```promql
histogram_quantile(0.95, sum(rate(request_latency_seconds_bucket[5m])) by (le))
```

## Алерт

Алерт срабатывает при условии нарушения SLO:
```promql
histogram_quantile(0.95, sum(rate(request_latency_seconds_bucket[5m])) by (le)) > 1
```
## Скриншоты в папке screenshots