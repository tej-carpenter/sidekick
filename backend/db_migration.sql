-- Drop existing recommendations table
DROP TABLE IF EXISTS recommendations;

-- Add classification to documents
ALTER TABLE documents ADD COLUMN IF NOT EXISTS classification VARCHAR DEFAULT 'Unknown';

-- Create insights table
CREATE TABLE IF NOT EXISTS insights (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title VARCHAR NOT NULL,
    description TEXT NOT NULL,
    priority VARCHAR NOT NULL, -- HIGH, MEDIUM, LOW
    type VARCHAR NOT NULL,
    status VARCHAR NOT NULL DEFAULT 'NEW', -- NEW, VIEWED, COMPLETED, DISMISSED
    source_document_id UUID REFERENCES documents(id) ON DELETE SET NULL,
    action_data JSONB,
    created_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITHOUT TIME ZONE DEFAULT CURRENT_TIMESTAMP
);
