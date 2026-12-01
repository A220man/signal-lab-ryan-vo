# Changelog

## 1.9.0 — work-in-progress checkpoint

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
