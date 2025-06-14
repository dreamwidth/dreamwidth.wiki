1. Definition
```sql
CREATE TABLE identitymap (
    idtype    CHAR(1) NOT NULL,
    identity  VARCHAR(255) BINARY NOT NULL,
    userid    INT unsigned NOT NULL,

    PRIMARY KEY  (idtype, identity),
    KEY          userid (userid)
)
```