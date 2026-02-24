-- ─── SugarNXT Database Schema ────────────────────────────────
-- PostgreSQL 15+
-- Run: psql -U sugarnxt -d sugarnxt_db -f schema.sql

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- ─── Users ───────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS users (
    id              UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    username        VARCHAR(50)  UNIQUE NOT NULL,
    email           VARCHAR(100) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    role            VARCHAR(20)  NOT NULL DEFAULT 'operator'
                        CHECK (role IN ('admin', 'engineer', 'operator')),
    is_active       BOOLEAN      NOT NULL DEFAULT TRUE,
    created_at      TIMESTAMP    NOT NULL DEFAULT NOW(),
    updated_at      TIMESTAMP    NOT NULL DEFAULT NOW()
);

-- ─── Alerts ──────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS alerts (
    id              UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    type            VARCHAR(50)  NOT NULL,
    message         TEXT         NOT NULL,
    severity        VARCHAR(20)  NOT NULL DEFAULT 'MEDIUM'
                        CHECK (severity IN ('LOW', 'MEDIUM', 'HIGH', 'CRITICAL')),
    action_required BOOLEAN      NOT NULL DEFAULT FALSE,
    is_resolved     BOOLEAN      NOT NULL DEFAULT FALSE,
    timestamp       TIMESTAMP    NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_alerts_severity  ON alerts(severity);
CREATE INDEX IF NOT EXISTS idx_alerts_timestamp ON alerts(timestamp DESC);

-- ─── Activity Logs ───────────────────────────────────────────
CREATE TABLE IF NOT EXISTS activity_logs (
    id           UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    action       TEXT         NOT NULL,
    performed_by VARCHAR(100) NOT NULL,
    source       VARCHAR(20)  NOT NULL DEFAULT 'human'
                     CHECK (source IN ('AI', 'human')),
    timestamp    TIMESTAMP    NOT NULL DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_activity_logs_timestamp ON activity_logs(timestamp DESC);

-- ─── Machines ────────────────────────────────────────────────
CREATE TABLE IF NOT EXISTS machines (
    id             UUID         PRIMARY KEY DEFAULT uuid_generate_v4(),
    name           VARCHAR(100) UNIQUE NOT NULL,
    temperature    FLOAT        NOT NULL DEFAULT 0.0,
    vibration      FLOAT        NOT NULL DEFAULT 0.0,
    runtime_hours  FLOAT        NOT NULL DEFAULT 0.0,
    status         VARCHAR(20)  NOT NULL DEFAULT 'OPERATIONAL'
                       CHECK (status IN ('OPERATIONAL', 'WARNING', 'CRITICAL', 'OFFLINE')),
    last_updated   TIMESTAMP    NOT NULL DEFAULT NOW()
);
