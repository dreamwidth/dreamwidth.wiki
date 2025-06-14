1. Definition
```sql
CREATE TABLE openid_claims (
    userid          INT UNSIGNED NOT NULL,
    claimed_userid  INT UNSIGNED NOT NULL,

    PRIMARY KEY (userid),
    INDEX (claimed_userid)
)
```