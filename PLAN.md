# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

signal-engine

## Roadmap

### core-skeleton — FastAPI/React skeleton with one end-to-end workflow

Status: done

Acceptance:
- Backend FastAPI app runs with health endpoint
- Frontend React+Vite app builds and serves
- One complete workflow: signal generation -> analysis -> export
- Docker compose with backend, frontend, Keycloak
- Basic tests passing

Implementation: `backend/app/main.py`, `backend/app/api/signals.py`, `backend/app/services/signal_processor.py`, `backend/app/services/signal_service.py`, `backend/app/models/signal.py`, `backend/app/models/schemas.py`, `backend/app/core/config.py`, `backend/app/core/database.py`, `frontend/src/App.tsx`, `frontend/src/components/SignalComponents.tsx`, `frontend/src/hooks/useSignals.ts`, `frontend/src/api/client.ts`, `frontend/src/types/api.ts`, `frontend/src/main.tsx`, `docker-compose.yaml`, `backend/Dockerfile`, `frontend/Dockerfile`, `frontend/nginx.conf`

Tests: `backend/tests/test_signal_processor.py`, `backend/tests/test_api.py`, `backend/tests/test_models.py`, `frontend/src/components/SignalComponents.test.tsx`

### signal-engine — Core signal processing engine (deterministic, offline)

Status: done

Acceptance:
- Signal generation (sine, square, noise, chirp)
- FFT analysis with configurable windows
- Filter design (FIR/IIR) and application
- Spectrogram computation
- Anomaly detection (global and windowed) via statistical thresholds
- All algorithms work without LLM keys

Implementation: `backend/app/services/signal_processor.py`, `backend/app/services/signal_service.py`, `backend/app/api/signals.py`, `backend/app/models/schemas.py`

Tests: `backend/tests/test_signal_processor.py`, `backend/tests/test_api.py`

### auth-oidc — OIDC authentication with Keycloak

Status: done

Acceptance:
- Keycloak realm import provided
- Authorization code flow with PKCE
- Backend session management with HttpOnly cookies
- Frontend login/logout flow
- Role-based access (viewer/operator/admin)

Implementation: `backend/app/api/auth.py - OIDC endpoints with PKCE`, `backend/app/core/auth.py - Token verification and user info`, `frontend/src/api/client.ts - Auth API methods`, `frontend/src/hooks/useAuth.ts - Auth hook with state management`

Tests: `backend/tests/test_api.py::TestAuthAPI - login, callback, logout, me`, `frontend/src/hooks/useAuth.ts - auth hook tests`

### llm-adapters — LLM provider adapters (OpenAI-compatible, Anthropic, Gemini, Ollama)

Status: in_progress

Acceptance:
- Unified adapter interface (LLMBaseAdapter) implemented
- OpenAI-compatible adapter implemented
- Anthropic adapter implemented (new)
- Provider configurable via env var LLM_PROVIDER
- from_config classmethod on all adapters
- No hardcoded API keys

Implementation: `backend/app/services/llm_adapters/`, `backend/app/services/llm_service.py`, `backend/app/api/llm.py`, `backend/app/services/llm_adapters/anthropic_adapter.py`, `backend/app/services/llm_adapters/anthropic_adapter.py::AnthropicAdapter`

Tests: `backend/tests/test_llm_adapters.py`

### ml-workflows — Three AI/ML workflows: anomaly detection, signal classification, denoising evaluation

Status: planned

Acceptance:
- Anomaly detection using statistical thresholds
- Signal classification with lightweight model
- Denoising evaluation with SNR metrics
- Reproducible evaluation commands
- Results grounded in actual signal data

