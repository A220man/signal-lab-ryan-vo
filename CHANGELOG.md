# Changelog

## 1.14.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.13.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.12.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 2026-12-21 — LLM adapter integration

- Added unified LLM adapter interface (`app/services/llm_adapters/`)
- Added OpenAI-compatible adapter with `complete()` and `embed()` methods
- Added `LLMService` for provider-agnostic LLM calls
- Added `/api/llm/provider` and `/api/llm/complete` API endpoints
- Updated `config.py` with `llm_provider`, `llm_model`, `llm_base_url`, `llm_api_key` settings

## 1.11.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.10.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.9.1 — work-in-progress checkpoint

### OIDC Authentication with Keycloak

- Added frontend auth API methods (login, logout, me)
- Added useAuth hook with user state management and role checking
- Updated App.tsx with login/logout buttons and role-based route protection
- Backend OIDC authentication already implemented (PKCE flow, token verification, HttpOnly session cookies)
- Keycloak realm export provided at docker/keycloak/realm-export.json

Known issues: Frontend auth flow not fully tested without running Keycloak instance.

Partial code published for continued development. Known issues: STATUS.md.

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

### Added
- Anomaly detection API endpoint (`/api/signals/analyze` with `analysis_type: anomaly`)
- Global anomaly detection using statistical thresholds (configurable std multiplier)
- Windowed anomaly detection for non-stationary signals
- `AnalysisType` enum in schemas with `ANOMALY` value
- Tests for anomaly detection API endpoints

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — work-in-progress checkpoint

### Added
- FFT windowing support (hann, blackman, hamming, etc.) via `window` parameter in analysis request
- Window parameter propagated to FFT results metadata

### Changed
- Fixed numpy/scipy version compatibility (numpy<2.0, scipy<1.14)


All notable changes to this project will be documented in this file.

## [1.0.0] - 2026-10-22

### Added
- FastAPI backend with signal generation API (sine, square, noise, chirp)
- Signal analysis endpoints (FFT, spectrogram, statistics)
- SQLite persistence with SQLAlchemy models
- React + TypeScript + Vite frontend with signal generator, list, and detail views
- Chart.js visualizations for time-domain and frequency-domain signals
- Docker Compose with backend, frontend, and Keycloak
- Comprehensive backend test suite (40 tests: API, models, signal processor)
- Frontend component tests (3 tests with Vitest + React Testing Library)
- Portfolio manifest (portfolio.json)

### Fixed
- CSV export endpoint now returns proper CSV format with correct media type and Content-Disposition header

### Signal Processing Engine
- Deterministic signal generation without LLM dependencies
- Voss-McCartney pink noise algorithm
- FFT with configurable windowing
- Spectrogram via STFT
- Statistical moments (mean, std, RMS, skewness, kurtosis)
- FIR/IIR filter design and application
- Anomaly detection (global and windowed)
