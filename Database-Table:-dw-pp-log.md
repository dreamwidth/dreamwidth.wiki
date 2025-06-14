[description::Designed for DW Payment system but never used.](description::Designed for DW Payment system but never used.)
1. Definition
```sql
CREATE TABLE dw_pp_log (
    paymentid int unsigned NOT NULL,
    transdate int unsigned NOT NULL,
    pp_log varchar(3000) NOT NULL,

    INDEX (paymentid)
)
```