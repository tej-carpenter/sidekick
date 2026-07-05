-- Function and Trigger for Roadmap Events
CREATE OR REPLACE FUNCTION handle_roadmap_events()
RETURNS TRIGGER AS $$
BEGIN
    IF TG_OP = 'INSERT' THEN
        INSERT INTO insights (
            id, user_id, title, description, priority, type, status, 
            source_type, source_id, action_type, action_payload
        )
        VALUES (
            gen_random_uuid(),
            NEW.user_id,
            'New Roadmap Generated',
            'You just created the roadmap ''' || NEW.title || '''. Let''s get started!',
            'MEDIUM',
            'roadmap',
            'NEW',
            'ROADMAP',
            NEW.id::varchar,
            'navigate',
            ('{"endpoint": "/roadmaps/' || NEW.id || '"}')::jsonb
        );
    ELSIF TG_OP = 'UPDATE' THEN
        IF NEW.progress_percentage = 100 AND OLD.progress_percentage < 100 THEN
            INSERT INTO insights (
                id, user_id, title, description, priority, type, status, 
                source_type, source_id, action_type, action_payload
            )
            VALUES (
                gen_random_uuid(),
                NEW.user_id,
                'Roadmap Completed!',
                'Congratulations on completing ''' || NEW.title || '''. What would you like to learn next?',
                'LOW',
                'roadmap',
                'NEW',
                'ROADMAP',
                NEW.id::varchar,
                'navigate',
                '{"endpoint": "/profile"}'::jsonb
            );
        ELSIF NEW.progress_percentage >= 50 AND OLD.progress_percentage < 50 THEN
            INSERT INTO insights (
                id, user_id, title, description, priority, type, status, 
                source_type, source_id, action_type, action_payload
            )
            VALUES (
                gen_random_uuid(),
                NEW.user_id,
                'Halfway There!',
                'You are 50% done with ''' || NEW.title || '''. Keep up the great work!',
                'MEDIUM',
                'roadmap',
                'NEW',
                'ROADMAP',
                NEW.id::varchar,
                'navigate',
                ('{"endpoint": "/roadmaps/' || NEW.id || '"}')::jsonb
            );
        END IF;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS on_roadmap_events ON roadmaps;
DROP TRIGGER IF EXISTS on_roadmap_completion ON roadmaps;
CREATE TRIGGER on_roadmap_events
AFTER INSERT OR UPDATE ON roadmaps
FOR EACH ROW
EXECUTE FUNCTION handle_roadmap_events();


-- Function and Trigger for Profile Updates
CREATE OR REPLACE FUNCTION handle_profile_update()
RETURNS TRIGGER AS $$
BEGIN
    IF NEW.cgpa IS DISTINCT FROM OLD.cgpa OR 
       NEW.interests IS DISTINCT FROM OLD.interests OR 
       NEW.career_goal IS DISTINCT FROM OLD.career_goal THEN
        
        INSERT INTO insights (
            id, user_id, title, description, priority, type, status, 
            source_type, source_id, action_type, action_payload
        )
        VALUES (
            gen_random_uuid(),
            NEW.id,
            'Profile Updated',
            'You updated your profile! Keep it up to date to get the best roadmap recommendations.',
            'LOW',
            'profile',
            'NEW',
            'PROFILE',
            NEW.id::varchar,
            'navigate',
            '{"endpoint": "/roadmaps"}'::jsonb
        );
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS on_profile_update ON users;
CREATE TRIGGER on_profile_update
AFTER UPDATE ON users
FOR EACH ROW
EXECUTE FUNCTION handle_profile_update();
