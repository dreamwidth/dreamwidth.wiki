1. Definition
```sql
CREATE TABLE external_site_moods (
    siteid int unsigned not null,
    mood varchar(40) not null,
    moodid int(10) unsigned not null default '0',

    PRIMARY KEY (siteid, mood)
)
```