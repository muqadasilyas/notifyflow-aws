# NotifyFlow
### Serverless Event-Driven Notification and Delivery System

NotifyFlow is a serverless, event-driven notification platform designed to receive, route, process, and deliver notifications across multiple communication channels. Built using Python and AWS services, it aims to provide scalable, reliable, and asynchronous notification delivery for modern applications.

## Overview

Applications frequently need to send notifications in response to events such as user registration, successful payments, task assignments, order updates, and security alerts.

NotifyFlow provides a centralized notification system that allows external applications to submit events while the platform handles routing, processing, delivery, and notification tracking.

## Key Features

- **Event Ingestion:** Accept notification events through REST APIs.
- **Event Validation:** Validate incoming event data using Pydantic.
- **Intelligent Routing:** Determine notification channels based on event types.
- **Multi-Channel Delivery:** Support email, SMS, and in-app notifications.
- **Notification Tracking:** Generate unique notification IDs and track delivery statuses.
- **Notification History:** Maintain records of processed notifications.
- **Filtering:** Retrieve notifications by user, status, and channel.
- **Retry Mechanism:** Simulate retries for failed notification deliveries.
- **Serverless Architecture:** Designed for AWS-managed services and event-driven processing.

## Technology Stack

| Category | Technology |
|---|---|
| Backend | Python, FastAPI |
| Data Validation | Pydantic |
| API Documentation | Swagger UI |
| Cloud Platform | Amazon Web Services |
| Event Routing | Amazon EventBridge |
| Message Queue | Amazon SQS |
| Serverless Compute | AWS Lambda |
| Database | Amazon DynamoDB |
| Email Delivery | Amazon SES |
| Monitoring | Amazon CloudWatch |
| Version Control | Git and GitHub |

## Planned Architecture

1. External applications submit events through an API.
2. API Gateway and AWS Lambda handle event ingestion.
3. Amazon EventBridge routes events according to configured rules.
4. Amazon SQS queues notification delivery jobs.
5. AWS Lambda processes queued notifications.
6. Amazon SES and other delivery integrations handle notifications.
7. Amazon DynamoDB stores notification records and delivery statuses.
8. Amazon CloudWatch monitors system activity.

## Current Development Status

The project is currently in its local backend development phase.

### Implemented
- FastAPI application setup.
- Event ingestion REST endpoint.
- Event data validation.
- Event-based notification routing.
- Simulated notification processing.
- Unique notification ID generation.
- Notification status tracking.
- In-memory notification history.
- Filtering by user ID, status, and channel.
- Simulated retry mechanism.

### Upcoming
- Persistent storage using Amazon DynamoDB.
- AWS EventBridge integration.
- Amazon SQS queues and Dead Letter Queue.
- AWS Lambda-based asynchronous processing.
- Real email delivery using Amazon SES.
- Monitoring using Amazon CloudWatch.
- Cloud deployment and integration testing.
- Frontend development.

## Local Setup

### 1. Clone the repository

```bash
git clone https://github.com/muqadasilyas/notifyflow-aws.git
cd notifyflow-aws
```

### 2. Navigate to the backend

```bash
cd backend
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
uvicorn app.main:app --reload
```

### 7. Access API documentation

Open:

- API: http://127.0.0.1:8000
- Swagger documentation: http://127.0.0.1:8000/docs
- Health check: http://127.0.0.1:8000/health

## Project Goals

NotifyFlow aims to demonstrate how serverless and event-driven architecture can be used to build a centralized notification delivery platform with asynchronous processing, reliable message handling, and scalable cloud infrastructure.

## Project Status

**In Development**