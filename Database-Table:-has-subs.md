1. Definition
```sql
CREATE TABLE has_subs (
    journalid  INT UNSIGNED NOT NULL,
    etypeid    INT UNSIGNED NOT NULL,
    arg1       INT UNSIGNED NOT NULL,
    arg2       INT UNSIGNED NOT NULL,
    PRIMARY KEY (journalid, etypeid, arg1, arg2),
    verifytime   INT UNSIGNED NOT NULL
)
```