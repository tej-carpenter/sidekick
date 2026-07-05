-- 1. Drop existing columns that are being replaced
ALTER TABLE insights
DROP COLUMN source_document_id,
DROP COLUMN action_data;

-- 2. Add new columns
ALTER TABLE insights
ADD COLUMN source_type varchar,
ADD COLUMN source_id varchar,
ADD COLUMN action_type varchar,
ADD COLUMN action_payload jsonb;

-- 3. Update existing rows with defaults if necessary
UPDATE insights SET source_type = 'SYSTEM' WHERE source_type IS NULL;
UPDATE insights SET status = 'NEW' WHERE status IS NULL;
UPDATE insights SET priority = 'MEDIUM' WHERE priority IS NULL;

-- 4. Set constraints (Optional but good for data integrity)
-- ALTER TABLE insights ALTER COLUMN source_type SET NOT NULL;
