[Description::This stores information about communities. UserID points to the user record for the community itself, and ownerid points the user who owns the community.](Description::This stores information about communities. UserID points to the user record for the community itself, and ownerid points the user who owns the community.)
1. Definition
```sql
CREATE TABLE community (
    userid int(10) unsigned NOT NULL default '0',
    ownerid int(10) unsigned NOT NULL default '0',
    membership enum('open','closed') NOT NULL default 'open',
    postlevel enum('members','select','screened') default NULL,

    PRIMARY KEY  (userid)
)
```