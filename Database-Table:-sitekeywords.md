1. Definition
```sql
CREATE TABLE sitekeywords (
    kwid INT(10) UNSIGNED NOT NULL,
    keyword VARCHAR(255) BINARY NOT NULL,

    PRIMARY KEY (kwid),
    UNIQUE KEY (keyword)
)
```