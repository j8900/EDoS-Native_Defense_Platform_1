#!/bin/bash
set -e

CLUSTER_NAME="edos-cluster"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

echo "======================================"
echo " EDoS Defense Platform - Cluster Setup"
echo "======================================"

# 1. 클러스터 생성
if kind get clusters | grep -q "^${CLUSTER_NAME}$"; then
  echo "[1/3] 클러스터 '${CLUSTER_NAME}' 이미 존재함. 건너뜀."
else
  echo "[1/3] kind 클러스터 생성 중..."
  kind create cluster --config "${SCRIPT_DIR}/kind-config.yaml"
fi

# 2. 네임스페이스 & RBAC 적용
echo "[2/3] 네임스페이스 및 RBAC 적용 중..."
kubectl apply -f "${SCRIPT_DIR}/k8s/00-namespace.yaml"
kubectl apply -f "${SCRIPT_DIR}/k8s/01-rbac.yaml"

# 3. 방어 정책 적용
echo "[3/3] EDoS 방어 정책(ResourceQuota / LimitRange) 적용 중..."
kubectl apply -f "${SCRIPT_DIR}/k8s/02-resource-quota.yaml"
kubectl apply -f "${SCRIPT_DIR}/k8s/03-limitrange.yaml"

echo ""
echo "======================================"
echo " cluster setup finished!"
echo "======================================"
echo "next step: ./install-observability.sh"
