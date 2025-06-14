1. Definition
```sql
CREATE TABLE shop_codes (
    acid INT UNSIGNED NOT NULL,
    cartid INT UNSIGNED NOT NULL,
    itemid INT UNSIGNED NOT NULL,

    PRIMARY KEY (acid),
    UNIQUE (cartid, itemid)
)
```