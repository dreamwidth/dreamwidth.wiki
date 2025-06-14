1. Definition
```sql
CREATE TABLE domains (
    domain  VARCHAR(80) NOT NULL,
    PRIMARY KEY (domain),
    userid  INT UNSIGNED NOT NULL,

    INDEX (userid)
)
```