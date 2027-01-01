# NotifyFlow - Serverless Event-Driven Notification System

<p align="center">
  <strong>Receive. Route. Deliver.</strong><br />
  A centralized notification platform that accepts application events and delivers them across multiple channels.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Framework-FastAPI-009688?logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Validation-Pydantic-E92063?logo=pydantic&logoColor=white" alt="Pydantic" />
  <img src="https://img.shields.io/badge/Cloud-AWS%20(Planned)-FF9900" alt="AWS planned" />
  <img src="https://img.shields.io/badge/Status-In%20Development-yellow" alt="In Development" />
</p>

---

## Overview

**NotifyFlow** is an event-driven notification system built with Python and FastAPI, designed to move to a serverless AWS architecture.

Applications often need to send notifications when something happens, such as a user registration, a successful payment, a task assignment, an order update or a security alert. NotifyFlow gives them one place to submit these events, then handles routing, delivery and status tracking.

> **Note:** The project is in its local backend development phase. Delivery is currently simulated and notification history is stored in memory. AWS integration is planned.

---

## Features

| Module | Features |
|---|---|
| Event Ingestion | Accept notification events through a REST API |
| Event Validation | Validate incoming event data using Pydantic |
| Event Routing | Select notification channels based on event type |
| Multi-Channel Delivery | Email, SMS and in-app channels (simulated) |
| Notification Tracking | Unique notification IDs and delivery statuses |
| Retry Mechanism | Up to 3 delivery attempts per notification |
| Notification History | In-memory record of processed notifications |
| Filtering | Filter by user ID, status and channel |
| API Documentation | Interactive Swagger UI |

---

## System Architecture

### Current (Local)

```text
          Client Application
                  |
                  v
          FastAPI REST API
                  |
                  v
        Pydantic Validation
                  |
                  v
            Event Router
                  |
                  v
     Notification Service (retries)
                  |
                  v
        In-Memory Storage
```

### Planned (AWS)

```text
          Client Application
                  |
                  v
       API Gateway + AWS Lambda
                  |
                  v
          Amazon EventBridge
                  |
                  v
       Amazon SQS  ----->  Dead Letter Queue
                  |
                  v
             AWS Lambda
                  |
        ----------------------
        |                    |
        v                    v
   Amazon SES and       Amazon DynamoDB
  delivery services

   Monitoring: Amazon CloudWatch
```

---

## Core Modules

### 1. Event Routing

| Event Type | Channels |
|---|---|
| `UserRegistered` | email |
| `PaymentSuccessful` | email |
| `TaskAssigned` | in-app |
| `SecurityAlert` | email, sms |
| `OrderShipped` | email |

Event types are case-sensitive. An unknown event type is accepted but creates no notifications.

### 2. Notification Processing

Each selected channel gets its own notification with a unique ID. Its status is one of:

`PENDING` -> `PROCESSING` -> `DELIVERED` or `FAILED`

### 3. Retry Simulation

Add one of these tags to the event message to test failure handling:

| Tag | Result |
|---|---|
| `[RETRY]` | Fails twice, then is delivered (`retryCount` = 2) |
| `[FAIL]` | Fails all 3 attempts (`status` = `FAILED`) |

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Welcome message |
| GET | `/health` | Health check |
| POST | `/api/v1/events` | Submit a notification event |
| GET | `/api/v1/notifications` | Retrieve notification history |

### Submit an Event

`POST /api/v1/events`

```json
{
  "eventType": "SecurityAlert",
  "userId": "user-101",
  "email": "user@example.com",
  "message": "New login detected on your account",
  "priority": "NORMAL"
}
```

`priority` is optional (default `NORMAL`). An optional `timestamp` can also be sent.

### Filter Notifications

```text
GET /api/v1/notifications?user_id=user-101&status=DELIVERED&channel=email
```

All three query parameters are optional.

---

## Technology Stack

| Technology | Responsibility | Status |
|---|---|---|
| Python | Application logic | In use |
| FastAPI | REST API | In use |
| Pydantic | Data validation | In use |
| Uvicorn | ASGI server | In use |
| Swagger UI | API documentation | In use |
| Amazon EventBridge | Event routing | Planned |
| Amazon SQS | Message queue | Planned |
| AWS Lambda | Serverless compute | Planned |
| Amazon DynamoDB | Database | Planned |
| Amazon SES | Email delivery | Planned |
| Amazon CloudWatch | Monitoring | Planned |

---

## Repository Structure

```text
notifyflow-aws/
|
+-- backend/
|   +-- app/
|   |   +-- models/
|   |   |   +-- notification.py
|   |   +-- schemas/
|   |   |   +-- event.py
|   |   +-- services/
|   |   |   +-- notification_service.py
|   |   |   +-- router.py
|   |   |   +-- storage.py
|   |   +-- main.py
|   +-- requirements.txt
|
+-- .gitignore
+-- README.md
```

---

## Setup and Installation

### Prerequisites

- Python 3.x
- pip
- Git

### Step 1: Clone the Repository

```bash
git clone https://github.com/muqadasilyas/notifyflow-aws.git
cd notifyflow-aws/backend
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
pip install email-validator
```

---

## Execution

From the `backend` directory, run:

```bash
uvicorn app.main:app --reload
```

| Page | URL |
|---|---|
| API | http://127.0.0.1:8000 |
| Swagger UI | http://127.0.0.1:8000/docs |
| Health Check | http://127.0.0.1:8000/health |

---

## Data Management

Notifications are currently kept in memory, so the history is cleared when the server restarts. Persistent storage with Amazon DynamoDB is planned.

---

## Future Enhancements

- Persistent storage using Amazon DynamoDB
- Amazon EventBridge integration
- Amazon SQS queues with a Dead Letter Queue
- Asynchronous processing with AWS Lambda
- Real email delivery using Amazon SES
- Monitoring with Amazon CloudWatch
- Automated testing
- Cloud deployment and integration testing
- Frontend development

---

## Project Objectives

1. Build a centralized notification delivery platform.
2. Demonstrate event-driven architecture.
3. Route events to the right channels automatically.
4. Track delivery status and handle failures with retries.
5. Migrate to scalable serverless AWS infrastructure.

---

## Conclusion

NotifyFlow shows how event-driven design can simplify notification delivery for applications. The current FastAPI backend covers event validation, routing, retries and tracking, and provides a foundation for asynchronous processing on AWS.
