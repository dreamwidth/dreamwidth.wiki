1. Definition
```sql
CREATE TABLE jabroster (
    userid     INT UNSIGNED NOT NULL,
    contactid  INT UNSIGNED NOT NULL,
    PRIMARY KEY (userid, contactid),
    name       VARCHAR(255) BINARY,
    substate   TINYINT UNSIGNED NOT NULL,
    groups     VARCHAR(255) BINARY,
    ljflags    TINYINT UNSIGNED NOT NULL
)
```