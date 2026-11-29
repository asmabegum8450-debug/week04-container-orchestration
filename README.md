# Week 04 — Container Orchestration
A Flask application served by Gunicorn in a multi-stage Python 3.12-slim image. A Kubernetes NodePort Service routes requests to a Deployment with two replicas, resource constraints, and health probes. No secrets are required or embedded.

## Prerequisites
Docker Desktop running, Minikube, and kubectl.

## Build and deploy
```sh
minikube start --driver=docker
docker build -t week04-web:1.0 .
docker images week04-web
docker run --rm --entrypoint id week04-web:1.0
minikube image load week04-web:1.0
kubectl apply -f deployment.yaml
kubectl rollout status deployment/web-app
kubectl get pods
kubectl port-forward service/web-app 8080:8080
```
Keep port-forward running in a separate terminal. Open http://localhost:8080.
```sh
curl -i http://localhost:8080/
curl -i http://localhost:8080/healthz
curl http://localhost:8080/metadata
kubectl exec deployment/web-app -- id
kubectl scale deployment/web-app --replicas=3
kubectl rollout status deployment/web-app
kubectl get pods
kubectl delete pod $(kubectl get pods -l app=web-app -o jsonpath='{.items[0].metadata.name}')
kubectl get pods -w
```
Press Ctrl+C after all three pods are ready. Restart port-forward if the selected pod was deleted.

## Rolling update
```sh
docker build -t week04-web:1.1 .
minikube image load week04-web:1.1
kubectl set image deployment/web-app web=week04-web:1.1
kubectl rollout status deployment/web-app
```
This demonstrates a rolling replacement with a new image tag, not a feature change.

## AI disclosure and audit
Tool: ChatGPT. Actual request: “here ?do that quickly?” with the attached assignment Containerization, Image Optimization, and Orchestration Deployment. ChatGPT generated the Flask app, Dockerfile, manifests and documentation. The generated final version uses dependency-first copying, a multi-stage build, a versioned slim base, a dedicated non-root user, CPU/memory requests and limits, and both readiness and liveness probes. The base tag is versioned but not digest-pinned. No actual manual correction or observed initial flaw is claimed yet. Review these files yourself and record any actual correction before submitting.

## QA checklist — pending live verification
- [ ] Build succeeds; record image size and tag.
- [ ] Verify UID 10001 using id and metadata.
- [ ] Main page returns HTTP 200.
- [ ] /healthz returns HTTP 200 and healthy JSON.
- [ ] Hostname and uptime are displayed.
- [ ] Three replicas become Ready after scaling.
- [ ] Deleted pod is replaced automatically.
- [ ] Rolling update completes.
- [ ] Browser Network tab shows successful responses and response times; Console has no uncaught errors.

## Cleanup
```sh
kubectl delete -f deployment.yaml
minikube stop
```
<<<<<<< HEAD

## Actual Deployment Environment

The application was successfully deployed using Colima
with Docker and K3s Kubernetes on macOS Apple Silicon.

### Architecture

Browser -> Kubernetes Service -> Flask Application Pods

The application uses a multi-stage Dockerfile and a
Kubernetes Deployment and Service.

### Environment Setup

    brew install colima
    colima start --cpu 2 --memory 3 --disk 20 --kubernetes
    kubectl get nodes

### Build and Deployment

    docker build -t week04-web:1.0 .
    docker images week04-web
    kubectl apply -f deployment.yaml
    kubectl get pods
    kubectl port-forward service/web-app 8080:8080

### Application Endpoints

- Homepage: http://localhost:8080/
- Health check: http://localhost:8080/healthz
- Runtime metadata: http://localhost:8080/metadata

### Scaling Test

    kubectl scale deployment web-app --replicas=3
    kubectl get pods

Result: Successfully scaled from two to three replicas.
All three pods reached Running status.

### Self-Healing Test

    kubectl delete pod web-app-5b6d59c647-jhl4v
    kubectl get pods

Result: Kubernetes automatically created a replacement
pod named web-app-5b6d59c647-q6bjn.
All three replicas returned to Running status.

### Rolling Restart

    kubectl rollout restart deployment/web-app
    kubectl rollout status deployment/web-app

### Security and Image Verification

    docker images week04-web
    kubectl exec deployment/web-app -- id

### HTTP Verification

    curl -i http://localhost:8080/
    curl -i http://localhost:8080/healthz

### Troubleshooting and AI-Assisted Development

ChatGPT was used to assist with containerization,
Kubernetes configuration, troubleshooting and testing.

Docker Desktop encountered a read-only filesystem error.
Minikube also encountered network conflicts.

Disk inspection revealed only 3.1 GB of available storage.
After clearing unnecessary files, available storage
increased to approximately 11 GB.

The deployment environment was changed from Minikube
to Colima with K3s. After recreating the failed Colima
virtual machine, Kubernetes successfully reached Ready
status and the application was deployed.

### QA Checklist

- [x] Docker image built
- [x] Kubernetes node ready
- [x] Application deployed
- [x] Two initial replicas running
- [x] Website accessible
- [x] Dynamic hostname displayed
- [x] Scaling to three replicas
- [x] Automatic pod replacement
- [ ] Record image size and non-root UID results
- [ ] Record rolling restart result
- [ ] Verify HTTP 200 responses
- [ ] Verify browser network and console
- [ ] Document exact AI prompts and code audit correction

=======
>>>>>>> origin/main
