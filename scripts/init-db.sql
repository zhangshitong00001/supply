-- =============================================================================
-- Chuanliang Supply Chain System — Database Initialization
-- =============================================================================
-- This script is mounted into the PostgreSQL container's
-- /docker-entrypoint-initdb.d directory and executes automatically
-- on first container startup.
-- =============================================================================

-- Create user if not exists
DO $$
BEGIN
  IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'chuanliang') THEN
    CREATE ROLE chuanliang WITH LOGIN PASSWORD 'chuanliang123';
  END IF;
END
$$;

-- Grant all privileges on the database to the chuanliang user
GRANT ALL PRIVILEGES ON DATABASE chuanliang TO chuanliang;

-- Grant schema creation privileges
ALTER DATABASE chuanliang OWNER TO chuanliang;

-- Connect to the target database
\c chuanliang;

-- Create the public schema if it does not exist (should already exist by default)
CREATE SCHEMA IF NOT EXISTS public AUTHORIZATION chuanliang;

-- Grant schema-level privileges
GRANT ALL ON SCHEMA public TO chuanliang;
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA public TO chuanliang;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON TABLES TO chuanliang;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON SEQUENCES TO chuanliang;
ALTER DEFAULT PRIVILEGES IN SCHEMA public GRANT ALL ON FUNCTIONS TO chuanliang;

-- Enable required extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";       -- UUID generation
CREATE EXTENSION IF NOT EXISTS "pgcrypto";         -- Cryptographic functions
CREATE EXTENSION IF NOT EXISTS "pg_trgm";          -- Trigram-based text search (for LIKE optimization)
CREATE EXTENSION IF NOT EXISTS "btree_gin";        -- GIN indexes on B-tree types (for composite indexes)
