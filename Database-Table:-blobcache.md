1. Definition
```sql
CREATE TABLE blobcache (
    bckey VARCHAR(40) NOT NULL,
    PRIMARY KEY (bckey),
    dateupdate  DATETIME,
    value    MEDIUMBLOB
)
```