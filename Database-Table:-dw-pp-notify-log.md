[description::Designed for DW Payment system but never used.](description::Designed for DW Payment system but never used.)
1. Definition
```sql
CREATE TABLE dw_pp_notify_log (
    transdate int unsigned NOT NULL,
    pp_log varchar(3000) NOT NULL,

    INDEX (transdate)
)
```