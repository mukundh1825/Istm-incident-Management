-- schema.sql — ITSM incident table (PostgreSQL / SQLite compatible)
-- Load data/raw/incidents.csv into this table.

DROP TABLE IF EXISTS incidents;

CREATE TABLE incidents (
    incident_id            TEXT PRIMARY KEY,
    opened_at              TIMESTAMP,
    resolved_at            TIMESTAMP,
    priority               TEXT,       -- P1..P4
    category               TEXT,
    assignment_group       TEXT,
    channel                TEXT,
    site                   TEXT,
    reopened               BOOLEAN,
    sla_target_hours       INTEGER,
    resolution_time_hours  REAL,
    sla_breached           BOOLEAN
);

-- SQLite load:   .mode csv
--                .import data/raw/incidents.csv incidents
-- Postgres load: \copy incidents FROM 'data/raw/incidents.csv' CSV HEADER;
