# Feature Specification: Project Overview

**Feature Branch**: `001-project-overview`
**Created**: 2026-02-07
**Status**: Draft
**Input**: User description: "Generate a spec file for the existing Todo app to serve as a system overview."

## 1️⃣ Project Purpose

The project is a full-stack Todo application that is intended to evolve into an AI-powered chatbot task manager. This document serves as an audit of the current system (Phase II) to inform the development of the future chatbot functionality (Phase III).

## 2️⃣ Current System Audit

This section documents the existing architecture and implementation of the full-stack Todo application.

### Frontend

The frontend is a Next.js application using the App Router, TypeScript, and Tailwind CSS.

- **Structure**:
  - `src/app`: Main application routes, including:
    - `(auth)`: Routes for login/registration.
    - `dashboard`: Main authenticated view.
    - `tasks`: Views for managing tasks.
  - `src/components`: Reusable components organized by feature:
    - `auth`: Authentication-related components.
    - `common`: Shared components (buttons, inputs, etc.).
    - `tasks`: Task-specific components.
  - `src/hooks`:
    - `useAuth.tsx`: Manages user authentication state and API calls.
    - `useTasks.ts`: Manages state for task data.
  - `src/lib`:
    - `api`: API client for communicating with the backend.
    - `auth`: Utilities for handling the auth token (cookie).

### Backend

The backend is a FastAPI application using SQLModel as the ORM.

- **API Routes**:
  - `POST /users`: Register a new user.
  - `POST /login`: Authenticate a user and return an `access_token` in an HTTPOnly cookie.
  - `GET /tasks`: Retrieve all tasks for the authenticated user.
  - `POST /tasks`: Create a new task for the authenticated user.
  - `GET /tasks/{task_id}`: Retrieve a single task by ID.
  - `PATCH /tasks/{task_id}`: Update a task.
  - `DELETE /tasks/{task_id}`: Delete a task.

- **Authentication Flow**:
  1. User logs in via `POST /login` with email and password.
  2. The backend verifies credentials, and upon success, creates a session using an in-memory dictionary (`_sessions` in `auth_utils.py`).
  3. A UUID-based `session_id` is set as an `access_token` in a secure, HTTPOnly cookie.
  4. Subsequent requests to protected routes are authenticated by a middleware that validates the `access_token` cookie and retrieves the corresponding user from the in-memory session.

### Database Schema

The database uses PostgreSQL (via Neon) with the following main schemas defined using SQLModel.

- **User**:
  - `id` (int, PK)
  - `email` (str, unique)
  - `password_hash` (str)
  - `is_active` (bool)

- **Task**:
  - `id` (int, PK)
  - `title` (str)
  - `description` (str, optional)
  - `completed` (bool)
  - `owner_id` (int, FK to User.id)
  - `created_at` (datetime)
  - `updated_at` (datetime)

## 3️⃣ Phase Mapping

- **Phase II (Completed)**: The existing full-stack web application for Todo management.
- **Phase III (To Be Built)**: Integration of an AI Chatbot for task management.

## 4️⃣ Integration Rules

- Existing REST APIs for CRUD operations MUST remain unchanged to ensure backward compatibility with the web application.
- The future AI Chatbot will reuse the existing business logic by either interacting with the established REST API or accessing the database layer directly.
- No breaking changes are allowed to the current system during the integration of the chatbot.

## 5️⃣ High-Level Architecture

The current system follows a standard layered architecture.

```
+---------------------+      +---------------------+      +-------------------+
|   Next.js Frontend  |----->|   FastAPI Backend   |----->|  PostgreSQL DB    |
| (React Components)  |      |   (REST API)        |      |  (Neon)           |
+---------------------+      +---------------------+      +-------------------+
        |                            |                            |
    [UI/UX Layer]            [Business Logic Layer]         [Data Layer]
  - User Interaction         - CRUD Operations              - SQLModel Schemas
  - State Management         - Authentication               - Data Persistence
  - API Communication        - Session Management
```

- **Presentation Layer (Frontend)**: The Next.js application that the user interacts with.
- **Business Logic Layer (Backend)**: The FastAPI application that handles application logic, including task management and user authentication.
- **Data Access Layer (Backend/DB)**: SQLModel and the PostgreSQL database manage data storage and retrieval.

## 6️⃣ Risks and Constraints

- **Statelessness**: The backend MUST remain stateless. However, the current auth implementation uses an in-memory session store (`_sessions` in `auth_utils.py`), which contradicts this constraint. This will not work with multiple server instances and will lose all sessions on server restart. This is a **critical risk** that needs to be addressed.
- **User Isolation**: All operations must be strictly isolated to the authenticated user. The current implementation correctly enforces this by checking `owner_id` on all task-related database queries.
- **JWT Verification**: The request specifies JWT verification, but the current implementation uses a session ID stored in a cookie, not a self-contained JWT. While secure, this is a session-based approach, not a pure JWT-based one.