1. Definition
```sql
CREATE TABLE random_user_set (
    posttime INT UNSIGNED NOT NULL,
    userid INT UNSIGNED NOT NULL,
    journaltype char(1) NOT NULL default 'P',

    PRIMARY KEY (userid),
    INDEX (posttime)
)
```