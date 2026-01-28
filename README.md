## RPC. gRPC. Protobuf (Отчёт)

> Дисциплина "Проектирование и развертывание веб-решений в эко-системе Python"

### Описание выполнения работы

1. Разработка rest-api приложения

![alt text](image.png)

2. Структура файлов разработанного приложения

![alt text](image-1.png)

3. Инструкция по запуску приложения

3.1. Создание и активация виртуального окружения Python:

```
python3 -m venv venv
source venv/bin/activate
```

3.2. Установка пакетов:

```
pip install -r requirements.txt
```

3.3. Генерация на основе protobuf-файлов:

```
python generate_proto.py
```

3.4. Запуск скрипта сервера:

```
python -m src.server
```
![alt text](image-2.png)

3.5. Запуск скрипта клиента (в отдельном терминале):

```
python -m src.client
```
![alt text](image-3.png)

### Исследовательская задача

> Cравнение реализаций микросервисной архитектуры с помощью подходов REST и RPC, GraphQL

1. AI‑Powered APIs: REST vs GraphQL vs gRPC Performance — SmartDev(https://smartdev.com/de/ai-powered-apis-grpc-vs-rest-vs-graphql)
2. REST vs gRPC vs GraphQL: Backend API Comparison — Index.dev (https://www.index.dev/skill-vs-skill/backend-graphql-vs-rest-vs-grpc)
3. REST vs. GraphQL vs. gRPC: Insights from Developer Blogs — LogRocket/Various(https://blog.logrocket.com/graphql-vs-grpc-vs-rest-choosing-right-api)