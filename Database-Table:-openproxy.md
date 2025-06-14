1. Definition
```sql
CREATE TABLE openproxy (
    addr        VARCHAR(15) NOT NULL,
    status      ENUM('proxy', 'clear'),
    asof        INT UNSIGNED NOT NULL,
    src         VARCHAR(80),

    PRIMARY KEY (addr)
)
```