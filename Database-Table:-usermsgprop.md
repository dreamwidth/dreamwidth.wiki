The properties the belong in this table are listed at [Proplists/usermsgprop](Proplists/usermsgprop).
1. Definition
```sql
CREATE TABLE usermsgprop (
    journalid    INT UNSIGNED NOT NULL,
    msgid        INT UNSIGNED NOT NULL,
    propid       SMALLINT UNSIGNED NOT NULL,
    propval      VARCHAR(255) NOT NULL,

    PRIMARY KEY (journalid,msgid,propid)
)
```