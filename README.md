# Лабораторная работа №5: Kubernetes
Микросервисное приложение (FastAPI + Node.js), развёрнутое в K8s с разделением конфигурации, маршрутизацией, observability и автомасштабированием.
## Быстрый старт
### 1. Сборка образов
```
docker build -t lab5-backend:1.0 ./backend
docker build -t lab5-frontend:1.0 ./frontend
```

### 2. Деплой
```
kubectl apply -f k8s/
```

### 3. Доступ
```
kubectl port-forward svc/frontend-service 8080:3000 -n lab5
```
### -> ```http://localhost:8080```

## Структура репозитоиия
```
lab5-k8s/
├── README.md
├── .gitignore
├── backend/                    # Python/FastAPI приложение + Dockerfile
├── frontend/                   # Node.js/Express интерфейс + Dockerfile
└── k8s/                        # Манифесты Kubernetes
    ├── 0-namespace.yaml
    ├── 1-configmap.yaml
    ├── 2-secret.yaml
    ├── 3-backend.yaml
    ├── 4-frontend.yaml
    ├── 5-ingress.yaml
    ├── 6-hpa.yaml
    ├── 7-prometheus.yaml
    ├── 8-loki-stack.yaml
    └── 9-log-sender.yaml 
```