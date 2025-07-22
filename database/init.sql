-- Create puzzle metadata
CREATE TABLE IF NOT EXISTS puzzles (
    id SERIAL PRIMARY KEY,
    name TEXT,
    width INTEGER NOT NULL,
    height INTEGER NOT NULL,
    source TEXT,            -- e.g., 'nonograms.org'
    external_id TEXT,       -- optional ID from the source site
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Clues for rows and columns
CREATE TABLE IF NOT EXISTS clues (
    id SERIAL PRIMARY KEY,
    puzzle_id INTEGER NOT NULL REFERENCES puzzles(id) ON DELETE CASCADE,
    is_row BOOLEAN NOT NULL,              -- TRUE = row clue, FALSE = column clue
    line_index INTEGER NOT NULL,          -- 0-based index of the row or column
    clue JSON NOT NULL,                   -- clue as JSON array, e.g. [3,1]
    UNIQUE (puzzle_id, is_row, line_index)
);

-- Optional: store solution grids and metadata
CREATE TABLE IF NOT EXISTS solutions (
    id SERIAL PRIMARY KEY,
    puzzle_id INTEGER NOT NULL REFERENCES puzzles(id) ON DELETE CASCADE,
    grid JSON NOT NULL,                   -- 2D array of 0/1 or run-length encoded
    solved_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    solver_version TEXT
);
