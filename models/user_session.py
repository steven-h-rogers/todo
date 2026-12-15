"""
table structure
CREATE TABLE IF NOT EXISTS session(
  session_id            TEXT PRIMARY KEY NOT NULL,
  usr_id                UUID NOT NULL REFERENCES users(usr_id),
  token_hash            CHAR(64) NOT NULL UNIQUE,
  created_at            TIMESTAMPTZ NOT NULL DEFAULT now(),
  expires_at            TIMESTAMPTZ NOT NULL,
  last_used_at          TIMESTAMPTZ,
  revoked_at            TIMESTAMPTZ
);
"""