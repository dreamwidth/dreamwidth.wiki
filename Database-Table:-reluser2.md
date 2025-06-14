[Description::User-space (clustered) relationships table. Only used for 'hide this comm from my profile page'.](Description::User-space (clustered) relationships table. Only used for 'hide this comm from my profile page'.)
This is in the clustered database; [reluser](Database Table: reluser) stores related information in the global database.

Possible values of *type* are defined in get_reluser_id, in [ljrelation.pl](ljrelation.pl). Note that this does not take the same values as the char(1) *type* field in [reluser](Database Table: reluser).
1. Definition
```sql
CREATE TABLE reluser2 (
    userid    INT UNSIGNED NOT NULL,
    type      SMALLINT UNSIGNED NOT NULL,
    targetid  INT UNSIGNED NOT NULL,

    PRIMARY KEY (userid,type,targetid),
    INDEX (userid,targetid)
)
```