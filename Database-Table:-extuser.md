1. Definition
```sql
CREATE TABLE extuser (
    userid  INT UNSIGNED NOT NULL PRIMARY KEY,
    siteid  INT UNSIGNED NOT NULL,
    extuser    VARCHAR(50),
    extuserid  INT UNSIGNED,

    UNIQUE KEY `extuser` (siteid, extuser),
    UNIQUE KEY `extuserid` (siteid, extuserid)
)
```