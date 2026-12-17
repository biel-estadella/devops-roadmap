# Ruta Práctica de DevOps

Repositorio con mis proyectos progresivos de aprendizaje y práctica DevOps, ejecutados en local sobre **WSL2 (Ubuntu 22.04)**.

## Stack Principal

- **Sistemas y Contenedores:** Linux, UFW, Bash, Nginx, Docker, Docker Compose
- **CI/CD y Automatización:** GitHub Actions, Ansible
- **IaC y Orquestación:** Terraform, Kubernetes (`kind`), Helm
- **Observabilidad:** Prometheus, Node Exporter, Grafana
- **GitOps:** ArgoCD
- **DevSecOps:** Trivy

---

## Estructura del Repositorio

### Nivel 1: Fundamentos ([`nivel-1/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-1))
Bases de administración Linux, redes, seguridad perimetral y contenedores.
- **[`01-servidor-web-linux/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-1/01-servidor-web-linux) — Linux, redes y Nginx:** Configuración de Nginx (`devops-local.conf`), gestión de reglas de firewall con **UFW** (`default deny incoming`, apertura controlada de puertos), página web (`index.html`) y script de copias de seguridad en Bash (`backup.sh`).
- **[`02-app-multicontenedor/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-1/02-app-multicontenedor) — Docker y Docker Compose:** Aplicación Python contenedorizada (`Dockerfile`, `app.py`) y orquestación local multicontenedor con `docker-compose.yml`.

### Nivel 2: CI/CD y Automatización ([`nivel-2/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-2))
Integración continua y gestión de configuración automatizada.
- **[`01-cicd-github-actions/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-2/01-cicd-github-actions) — CI/CD (GitHub Actions):** Aplicación Python con tests unitarios (`test_app.py`), `Dockerfile` y pipeline automatizado de integración continua.
- **[`02-ansible/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-2/02-ansible) — Ansible:** Automatización de configuración y tareas repetitivas mediante `inventory.ini` y `playbook.yml`.

### Nivel 3: Infraestructura como Código y Orquestación ([`nivel-3/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-3))
Aprovisionamiento declarativo y gestión de contenedores a escala.
- **[`01-terraform-cloud/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-3/01-terraform-cloud) — Terraform:** Ciclo de vida completo (`init`, `plan`, `apply`, `destroy`) usando el provider de Docker para gestionar contenedores e imágenes desde código (`main.tf`), protegiendo el estado con `.gitignore`.
- **[`02-kubernetes-helm/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-3/02-kubernetes-helm) — Kubernetes y Helm:**
  - Creación de clúster local con **`kind`** (`devops-lab`).
  - Despliegue declarativo (`deployment.yaml`) con `Deployment` y `Service`.
  - Pruebas de autorreparación (borrado manual de pods), escalado horizontal (`--replicas=4`) y acceso temporal por `port-forward`.
  - Empaquetado y despliegue de un *chart* propio con **Helm** (`mi-chart`).

### Nivel 4: Observabilidad, GitOps y DevSecOps ([`nivel-4/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-4))
Monitorización, despliegue continuo declarativo y análisis de seguridad.
- **[`01-prometheus-grafana/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-4/01-prometheus-grafana) — Observabilidad:** Stack completo en Docker Compose con **Prometheus** (`9090`), **Node Exporter** (`9100`) y **Grafana** (`3000`). Importación del dashboard *Node Exporter Full* (ID `1860`) para visualizar CPU, RAM, disco y red en tiempo real.
- **[`02-gitops-argocd/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-4/02-gitops-argocd) — GitOps con ArgoCD:**
  - Instalación de **ArgoCD** en un clúster `kind` (`argocd-lab`) mediante *Server-Side Apply*.
  - Conexión a repositorio privado de GitHub con *Fine-grained Personal Access Token* (permiso `Contents: Read-only`).
  - Sincronización automática desde Git (`manifests/deployment.yaml`) con `prune: true` y validación en vivo de **`selfHeal: true`** revirtiendo un escalado manual de 5 a 2 réplicas.
- **[`03-devsecops/`](https://github.com/biel-estadella/devops-roadmap/tree/main/nivel-4/03-devsecops) — DevSecOps con Trivy:**
  - Script reproducible (`scan.sh`) para automatizar escaneos de seguridad.
  - Análisis de vulnerabilidades en imagen Docker (`nginx:alpine`): detección de CVEs `HIGH` en `busybox`, `busybox-binsh` y `ssl_client`.
  - Análisis estático de manifiestos de Kubernetes (`trivy config`): detección de malas configuraciones de *security context*, sistema de archivos raíz escribible, límites de recursos y uso del namespace `default`.

---

## Notas de Seguridad y Limpieza

- Los archivos de estado de Terraform (`terraform.tfstate`) y credenciales locales no se versionan en Git.
- Los clústeres temporales de `kind` y las reglas de puertos en UFW se eliminan al finalizar cada laboratorio.
