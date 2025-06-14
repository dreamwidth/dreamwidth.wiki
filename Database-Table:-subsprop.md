1. Definition
```sql
CREATE TABLE subsprop (
    userid    INT      UNSIGNED NOT NULL,
    subid     INT      UNSIGNED NOT NULL,
    subpropid SMALLINT UNSIGNED NOT NULL,
    PRIMARY KEY (userid, subid, subpropid),
    value     VARCHAR(255) BINARY DEFAULT NULL
)
```