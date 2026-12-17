#!/usr/bin/env bash
set -euo pipefail

echo "=== 1. Escaneo de imagen Docker (nginx:alpine) ==="
trivy image --severity HIGH,CRITICAL nginx:alpine

echo ""
echo "=== 2. Escaneo de manifiestos de Kubernetes ==="
trivy config ../02-gitops-argocd/manifests/
