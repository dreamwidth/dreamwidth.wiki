1. Definition
```sql
CREATE TABLE useridmap (
    userid int(10) unsigned NOT NULL,
    user char(25) NOT NULL,

    PRIMARY KEY  (userid),
    UNIQUE KEY user (user)
)
```