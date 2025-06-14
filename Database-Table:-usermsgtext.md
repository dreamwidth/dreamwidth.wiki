1. Definition
```sql
CREATE TABLE usermsgtext (
    journalid    INT UNSIGNED NOT NULL,
    msgid        INT UNSIGNED NOT NULL,
    subject      VARCHAR(255) BINARY,
    body         BLOB NOT NULL,

    PRIMARY KEY  (journalid,msgid)
)
```