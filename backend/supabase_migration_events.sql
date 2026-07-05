-- Add is_notified to insights
ALTER TABLE insights ADD COLUMN IF NOT EXISTS is_notified BOOLEAN DEFAULT FALSE;

-- Create events table
CREATE TABLE IF NOT EXISTS events (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    title TEXT NOT NULL,
    description TEXT,
    event_date TEXT NOT NULL,
    source_type TEXT NOT NULL DEFAULT 'SYSTEM',
    status TEXT NOT NULL DEFAULT 'Upcoming - Registered',
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);
