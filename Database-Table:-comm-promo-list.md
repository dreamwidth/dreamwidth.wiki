1. Definition
```sql
CREATE TABLE comm_promo_list (
    journalid INT UNSIGNED NOT NULL,
    r_start INT UNSIGNED NOT NULL,
    r_end INT UNSIGNED NOT NULL,

    INDEX (r_start)
)
```