1. Definition
```sql
CREATE TABLE persistent_queue (
    qkey VARCHAR(255) NOT NULL,
    idx INTEGER UNSIGNED NOT NULL,
    value BLOB,

    PRIMARY KEY (qkey, idx)
)
```