CREATE TABLE IF NOT EXISTS workflow_runs (
  workflow_run_id BIGINT PRIMARY KEY,
  pr_id BIGINT NULL,
  repo_full_name TEXT NOT NULL,
  status TEXT,
  conclusion TEXT,
  commit_sha TEXT,
  run_number INT,
  run_url TEXT,
  created_at TIMESTAMPTZ,
  actor TEXT,
  triggering_actor TEXT,
  processed_at TIMESTAMPTZ DEFAULT now()
);

CREATE UNIQUE INDEX IF NOT EXISTS workflow_runs_pr_run_uniq
  ON workflow_runs (pr_id, workflow_run_id);

CREATE TABLE IF NOT EXISTS run_logs (
  workflow_run_id BIGINT PRIMARY KEY REFERENCES workflow_runs(workflow_run_id),
  log_text TEXT
);

CREATE TABLE IF NOT EXISTS failure_patterns (
  pattern_id BIGSERIAL PRIMARY KEY,
  signature_hash TEXT UNIQUE,
  summary TEXT,
  first_seen TIMESTAMPTZ,
  last_seen TIMESTAMPTZ,
  count INT
);

CREATE TABLE IF NOT EXISTS fixes (
  fix_id BIGSERIAL PRIMARY KEY,
  pattern_id BIGINT REFERENCES failure_patterns(pattern_id),
  pr_url TEXT,
  status TEXT,
  result TEXT
);

CREATE TABLE IF NOT EXISTS outcomes (
  workflow_run_id BIGINT REFERENCES workflow_runs(workflow_run_id),
  fix_id BIGINT REFERENCES fixes(fix_id),
  resolved BOOLEAN,
  notes TEXT,
  PRIMARY KEY (workflow_run_id, fix_id)
);
