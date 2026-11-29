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
