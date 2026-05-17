# Instagram AI Assistant

A full-stack Instagram automation and conversational intelligence platform designed for creators, businesses, and customer engagement workflows.

This system integrates the Instagram Graph API, large language models (LLMs), scheduling infrastructure, and real-time webhook processing to enable intelligent direct-message automation, content publishing, and engagement analytics.

The platform is built using **FastAPI**, **Next.js**, **Groq LLM APIs**, and **Meta Graph APIs**, with an architecture optimized for extensibility, maintainability, and production deployment.

---

## Overview

Instagram AI Assistant is designed to automate key operational tasks within Instagram business workflows, including:

- Intelligent DM automation
- Human-like conversational response generation
- Scheduled content publishing
- AI-generated captions
- Engagement monitoring and analytics
- Real-time webhook processing

The system is engineered to simulate natural human interaction patterns rather than traditional rule-based chatbot behavior.

---

## Core Capabilities

### 1. Conversational DM Automation

The platform processes incoming Instagram messages through Meta Webhooks and generates context-aware responses using large language models.

#### Features

- Human-like conversational behavior
- Context-sensitive responses
- Multi-language communication support
- Adaptive response tone matching
- Natural conversational flow

#### Supported Languages

- English
- Hindi
- Bhojpuri
- Hinglish (code-mixed Hindi-English)

#### Design Goals

Unlike conventional automation systems that generate repetitive or robotic responses, this assistant is designed to emulate authentic conversational behavior through:

- Informal linguistic adaptation
- Dynamic tone matching
- Minimal template dependency
- Context retention

---

### 2. AI-Driven Conversation Modeling

The conversational engine dynamically adjusts communication style according to user behavior.

Examples of adaptive behavior include:

| User Style | System Adaptation |
|------------|-------------------|
| Formal | Professional tone |
| Casual | Informal tone |
| Hindi | Hindi response |
| Bhojpuri | Bhojpuri response |
| English | English response |

This creates a more natural interaction environment and reduces perceived automation.

---

### 3. Scheduled Instagram Publishing

The system includes a background scheduling mechanism for automated post publication.

#### Capabilities

- Scheduled image publishing
- Caption support
- Automated posting pipeline
- Failure recovery handling
- Background execution using APScheduler

Publishing workflow:

1. Media container creation
2. Instagram Graph API upload
3. Automated publication
4. Database status update

---

### 4. AI Caption Generation

The platform generates platform-optimized captions using LLM-based text synthesis.

#### Features

- Context-aware caption writing
- Audience-oriented phrasing
- Hashtag generation
- Tone control
- Short-form optimization for Instagram

---

### 5. Real-Time Webhook Processing

Instagram events are received and processed through Meta Webhooks.

Supported event handling:

- Incoming messages
- Read receipts
- Message echo detection
- Duplicate event filtering

The webhook layer includes safeguards against:

- Duplicate replies
- Recursive bot loops
- Echo-triggered responses

---

### 6. Analytics Infrastructure

The system exposes analytics endpoints for operational monitoring.

Metrics include:

- Scheduled posts
- Publishing status
- Daily activity
- Message automation statistics

---

## System Architecture

```text
                        ┌────────────────────┐
                        │ Instagram Platform │
                        └──────────┬─────────┘
                                   │
                         Meta Webhooks
                                   │
                                   ▼
                     ┌────────────────────────┐
                     │ FastAPI Backend Server │
                     └──────────┬─────────────┘
                                │
        ┌───────────────────────┼────────────────────────┐
        │                       │                        │
        ▼                       ▼                        ▼
 ┌──────────────┐     ┌────────────────┐      ┌────────────────┐
 │ AI Service   │     │ Scheduler      │      │ Database Layer │
 │ (Groq LLM)   │     │ APScheduler    │      │ SQLAlchemy     │
 └──────────────┘     └────────────────┘      └────────────────┘
                                │
                                ▼
                     ┌────────────────────┐
                     │ Next.js Frontend   │
                     └────────────────────┘
```

---

## Technology Stack

### Backend

- Python
- FastAPI
- SQLAlchemy
- APScheduler
- Requests
- Pydantic

### Artificial Intelligence

- Groq API
- Llama Models
- Prompt Engineering
- Conversational Context Management

### Frontend

- Next.js
- React
- TypeScript
- Tailwind CSS

### APIs & Infrastructure

- Instagram Graph API
- Meta Webhooks
- Facebook Graph API

### Database

- SQLite (development)
- PostgreSQL (production-ready)

---

## Project Structure

```text
instagram-assistant/
│
├── app/
│   ├── routes/
│   │   ├── webhook.py
│   │   ├── chat.py
│   │   ├── posts.py
│   │   └── analytics.py
│   │
│   ├── services/
│   │   ├── ai.py
│   │   ├── instagram.py
│   │   ├── scheduler.py
│   │   ├── dm.py
│   │   └── chat.py
│   │
│   ├── db/
│   │   ├── database.py
│   │   └── models.py
│   │
│   └── config.py
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── services/
│   └── types/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone  https://github.com/MrRanjan12/instagram-ai-assistant.git

cd instagram-assistant
```

### Create Virtual Environment

```bash
python -m venv venv
```

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / macOS

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Configuration

Create a `.env` file:

```env
# Instagram Credentials
INSTAGRAM_ACCESS_TOKEN=

INSTAGRAM_BUSINESS_ACCOUNT_ID=

INSTAGRAM_VERIFY_TOKEN=

PAGE_ACCESS_TOKEN=

# AI Configuration
GROQ_API_KEY=

GROQ_MODEL=llama-3.1-8b-instant

# Database
DATABASE_URL=sqlite:///instagram.db
```

---

## Running the Backend

```bash
uvicorn main:app --reload
```

Default server:

```text
http://localhost:8000
```

---

## Running the Frontend

```bash
cd frontend

npm install

npm run dev
```

Frontend:

```text
http://localhost:3000
```

---

## API Endpoints

### Webhook Verification

```http
GET /webhook
```

### Instagram Message Receiver

```http
POST /webhook
```

### Post Scheduling

```http
GET /posts

POST /posts
```

### Analytics

```http
GET /analytics

GET /analytics/daily
```

---

## Engineering Considerations

The system incorporates several reliability measures:

### Event Protection

- Echo message filtering
- Duplicate reply prevention
- Read-event exclusion
- Failure-safe webhook handling

### Scheduler Safety

- Duplicate scheduler prevention
- Single-instance execution control
- Exception isolation

### AI Response Design

- Low-latency inference
- Controlled response length
- Tone adaptation
- Human-like conversational constraints

---

## Future Work

Potential future improvements include:

- Multi-account management
- Voice-message understanding
- Long-term conversational memory
- CRM integrations
- Lead qualification systems
- Sentiment analysis
- Multi-platform messaging support

---

## Research Motivation

This project explores the intersection of:

- Conversational AI
- Social automation systems
- Human-computer interaction
- Adaptive communication modeling
- Large language model applications

The objective is to create conversational systems that exhibit more natural, context-aware interaction patterns in consumer-facing environments.

---

## License

This project is released under the MIT License.

---

## Author

**Ranjan Kumar**

Software Developer  
AI Systems & Automation Engineering