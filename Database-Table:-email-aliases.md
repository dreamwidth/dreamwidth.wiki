1. Definition
```sql
CREATE TABLE email_aliases (
    alias VARCHAR(255) NOT NULL,
    rcpt VARCHAR(255) NOT NULL,

    PRIMARY KEY (alias)
)
```