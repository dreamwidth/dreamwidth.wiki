1. Definition
```sql
CREATE TABLE userkeywords (
    userid      INT(10) UNSIGNED NOT NULL DEFAULT '0',
    kwid        INT(10) UNSIGNED NOT NULL DEFAULT '0',
    keyword     VARCHAR(80) BINARY NOT NULL,

    PRIMARY KEY (userid, kwid),
    UNIQUE KEY  (userid, keyword)
)
```