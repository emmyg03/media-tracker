CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    email TEXT NOT NULL,
    username TEXT NOT NULL,
    -- TODO: add banner image
    created DATETIME DEFAULT CURRENT_TIMESTAMP  -- when users added to database
);

CREATE TABLE media (
    id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    titleId TEXT NOT NULL,
    created DATETIME DEFAULT CURRENT_TIMESTAMP  -- when entry added to database
);

CREATE TABLE users_media (
    user_id INTEGER NOT NULL,
    media_id INTEGER NOT NULL,
    rating REAL NOT NULL,
    created DATETIME DEFAULT CURRENT_TIMESTAMP,  -- when entry added to database
    PRIMARY KEY (user_id, media_id)
    -- TODO: add review
);


-- Seeding with example data
-- TODO: take out for production
INSERT INTO users (email, username)
VALUES ('emma.gaeke@gmail.com', 'emmy'),
       ('steve.gaeke@gmail.com', 'mcgreven');

INSERT INTO media (id, titleId)
VALUES (1, 'tt0173886'),
       (2, 'tt0073195'),
       (3, 'tt5040012'),
       (4, 'tt2243973'),
       (5, 'tt3718778');

INSERT INTO users_media (user_id, media_id, rating)
VALUES  (1, 1, 3),
        (1, 2, 4),
        (1, 3, 4),
        (1, 4, 5),
        (1, 5, 5);
