1. Definition
```sql
CREATE TABLE loginlog (
    userid    INT UNSIGNED NOT NULL,
    logintime INT UNSIGNED NOT NULL,
    INDEX     (userid, logintime),
    sessid    MEDIUMINT UNSIGNED NOT NULL,
    ip        VARCHAR(15),
    ua        VARCHAR(100)
)
```