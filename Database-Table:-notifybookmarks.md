1. Definition
```sql
CREATE TABLE notifybookmarks (
    userid     INT UNSIGNED NOT NULL,
    qid        INT UNSIGNED NOT NULL,

    PRIMARY KEY  (userid, qid)
)
```