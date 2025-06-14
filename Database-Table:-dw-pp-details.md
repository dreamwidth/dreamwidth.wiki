[description::Designed for DW Payment system but never used.](description::Designed for DW Payment system but never used.)
1. Definition
```sql
CREATE TABLE dw_pp_details (
    paymentid int unsigned NOT NULL,

    email varchar(255),
    firstname varchar(255),
    lastname varchar(255),
    payerid varchar(255),

    PRIMARY KEY (paymentid)
)
```