1. Definition
```sql
CREATE TABLE navtag (
    tag       VARCHAR(128) BINARY NOT NULL,
    dest_type VARCHAR(20)  NOT NULL,
    dest      VARCHAR(255) NOT NULL,

    PRIMARY KEY (tag, dest_type, dest)
)
```