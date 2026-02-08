---
ID: 0001
TITLE: Initial project constitution document
STAGE: constitution
DATE_ISO: 2026-02-07
SURFACE: agent
MODEL: gemini-1.5-flash-latest
FEATURE: none
BRANCH: 001-impl-plan-overview
USER: user
COMMAND: /sp.constitution You are a Senior Software Architect and Spec-Driven Development Expert. Think deeply and generate a PROFESSIONAL, PRODUCTION-GRADE PROJECT CONSTITUTION document. ...
LABELS: ["governance", "architecture", "sdd"]
LINKS: null
FILES_YAML:
  - .specify/memory/constitution.md
TESTS_YAML: null
---
PROMPT_TEXT:
/sp.constitution You are a Senior Software Architect and Spec-Driven Development Expert.

Think deeply and generate a PROFESSIONAL, PRODUCTION-GRADE PROJECT CONSTITUTION document.


PROJECT CONTEXT (VERY IMPORTANT)

This constitution is for an EXISTING Full Stack Todo Application that will evolve into an AI Chatbot Task Manager.

Current System Already Exists:
- Frontend: Next.js (App Router) + TypeScript + Tailwind CSS
- Backend: FastAPI + SQLModel
- Database: PostgreSQL (Neon)

Project Folder Structure Already Exists:
- frontend/  → Contains complete working Next.js app
- backend/   → Contains complete working FastAPI app

CRITICAL RULE:
The existing frontend and backend code MUST NOT be modified or broken.
The chatbot MUST be built as an extension layer around the current system.

----------------------------------------------------

CHATBOT FUTURE GOAL

We are building an AI Task Assistant Chatbot that will:
- Understand natural language commands
- Create tasks
- Update tasks
- Delete tasks
- Fetch tasks
- Help users manage productivity via chat interface

Chatbot will interact ONLY through:
- Existing REST APIs
OR
- New isolated chatbot service layer

----------------------------------------------------

EXPECTED CHATBOT TECH STACK (DEFINE INSIDE CONSTITUTION)

You MUST design constitution assuming chatbot may use:

- Python AI Service Layer
- LLM Integration (OpenAI / Gemini / Open Source LLM)
- RAG (Optional future)
- API Gateway or Middleware Layer
- WebSocket or REST Communication
- Background Workers (Optional Future)
- Vector Database (Future Ready)

----------------------------------------------------

SPEC DRIVEN DEVELOPMENT REQUIREMENTS

The Constitution MUST define rules for:

1️⃣ Development Hierarchy
Constitution → Spec → Plan → Tasks → Implementation → Release

2️⃣ No Breaking Changes Rule
Existing system must always remain functional.

3️⃣ Extension First Architecture
New features must be added as separate layers/services.

4️⃣ AI vs Human Responsibility
Define what AI tools can do and what must be manual.

5️⃣ Security First Development
Auth, token handling, secrets management rules.

6️⃣ Database Safety
No destructive migrations without review.

7️⃣ API Contract Protection
Existing endpoints cannot change behavior.

8️⃣ Observability & Logging
All new AI services must have logging.

9️⃣ Scalability Rules
System must be horizontally scalable.

🔟 Documentation First Rule
No coding before spec approval.

----------------------------------------------------

MANDATORY CONSTITUTION SECTIONS

Generate professional level sections:

1. Project Vision
2. Project Scope
3. Current System Reality
4. Future AI Direction
5. Non-Negotiable Rules
6. Architecture Principles
7. Integration Rules (MOST IMPORTANT)
8. AI System Governance
9. Development Workflow Constitution
10. Security Constitution
11. Data Protection Constitution
12. Deployment Constitution
13. Risk Management Constitution
14. Change Management Constitution
15. Definition of Done Constitution


CRITICAL INTEGRATION RULES (MUST BE INCLUDED)

- Existing frontend must not break
- Existing backend must not break
- Chatbot must be loosely coupled
- Prefer new service over modifying old code
- If modification is required → Must go through Spec + Review

----------------------------------------------------

WRITING STYLE

- Very professional
- Enterprise architecture level
- Strong rule-based language (MUST, SHALL, NEVER, REQUIRED)
- Deep technical thinking
- Future proof

----------------------------------------------------

OUTPUT FORMAT

Return ONLY Markdown document.
No explanation.
No extra text.
Only Constitution Document.



Now generate the Project Constitution.
RESPONSE_TEXT:
Successfully generated and saved the Project Constitution document to `.specify/memory/constitution.md` with version 1.0.0. Please review the document and consider updating associated template files as indicated in the Sync Impact Report within the document.
