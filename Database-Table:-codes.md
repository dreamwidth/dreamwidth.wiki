[Description::This table stores coded values for a number of lists, including countries, states/provinces, and certain sets of colors. See upgrading/base-data.sql for initial content.](Description::This table stores coded values for a number of lists, including countries, states/provinces, and certain sets of colors. See upgrading/base-data.sql for initial content.)
1. Definition
```sql
CREATE TABLE codes (
    type varchar(10) NOT NULL default *,
    code varchar(7) NOT NULL default *,
    item varchar(80) default NULL,
    sortorder smallint(6) NOT NULL default '0',

    PRIMARY KEY  (type,code)
) PACK_KEYS=1
```