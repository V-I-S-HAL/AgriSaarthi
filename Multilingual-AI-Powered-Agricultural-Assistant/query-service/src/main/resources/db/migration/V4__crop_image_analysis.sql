-- V4__crop_image_analysis.sql
-- Store farmer crop image diagnosis records, visual observations, candidate predictions, and RAG grounding

CREATE TABLE IF NOT EXISTS crop_image_analyses (
    id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(id) ON DELETE SET NULL,
    plot_id INT REFERENCES farm_plots(id) ON DELETE SET NULL,
    crop VARCHAR(100),
    growth_stage VARCHAR(100),
    language VARCHAR(10) NOT NULL DEFAULT 'en',
    image_storage_path VARCHAR(500),
    image_sha256 VARCHAR(64),
    image_quality_status VARCHAR(50) DEFAULT 'USABLE',
    observed_symptoms TEXT,
    possible_causes TEXT,
    classifier_candidates JSONB,
    classifier_top1 VARCHAR(100),
    classifier_confidence NUMERIC(5,4),
    is_uncertain BOOLEAN DEFAULT FALSE,
    additional_checks TEXT,
    recommended_steps TEXT,
    advisory_summary TEXT,
    retrieved_sources JSONB,
    model_version VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_crop_image_analyses_user_id ON crop_image_analyses(user_id);
CREATE INDEX IF NOT EXISTS idx_crop_image_analyses_created_at ON crop_image_analyses(created_at DESC);
