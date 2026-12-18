#!/bin/bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if ! command -v helm >/dev/null 2>&1; then
  echo "[error] helm is required. Install helm first."
  exit 1
fi

if ! kubectl cluster-info >/dev/null 2>&1; then
  echo "[error] kubectl cannot reach the cluster. Run ./setup-cluster.sh first."
  exit 1
fi

echo "======================================"
echo " Installing Prometheus/OpenCost/KEDA"
echo "======================================"

kubectl create namespace monitoring --dry-run=client -o yaml | kubectl apply -f -
kubectl create namespace keda --dry-run=client -o yaml | kubectl apply -f -

helm repo add prometheus-community https://prometheus-community.github.io/helm-charts >/dev/null
helm repo add opencost https://opencost.github.io/opencost-helm-chart >/dev/null
helm repo add kedacore https://kedacore.github.io/charts >/dev/null
helm repo update >/dev/null

echo "[1/3] kube-prometheus-stack install/upgrade"
helm upgrade --install kube-prometheus-stack prometheus-community/kube-prometheus-stack \
  --namespace monitoring \
  --set grafana.enabled=false \
  --set alertmanager.enabled=false \
  --wait

echo "[2/3] opencost install/upgrade"
helm upgrade --install opencost opencost/opencost \
  --namespace monitoring \
  --set opencost.prometheus.internal.enabled=false \
  --set opencost.prometheus.external.url=http://kube-prometheus-stack-prometheus.monitoring:9090 \
  --wait

echo "[3/3] keda install/upgrade"
helm upgrade --install keda kedacore/keda \
  --namespace keda \
  --wait

echo ""
echo "======================================"
echo " observability stack ready"
echo "======================================"
echo "Prometheus service: kube-prometheus-stack-prometheus.monitoring.svc:9090"
echo "OpenCost API:      opencost.monitoring.svc:9003"
echo "KEDA namespace:    keda"
echo "======================================"
