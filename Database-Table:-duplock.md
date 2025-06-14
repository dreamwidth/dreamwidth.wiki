[Description::Stores a record that an action has been done, so it doesn't get done a second time later by a user accidentally double-clicking a single-click button in their browser.](Description::Stores a record that an action has been done, so it doesn't get done a second time later by a user accidentally double-clicking a single-click button in their browser.)
1. Definition
```sql
CREATE TABLE duplock (
    realm enum('support','log','comment') NOT NULL default 'support',
    reid int(10) unsigned NOT NULL default '0',
    userid int(10) unsigned NOT NULL default '0',
    digest char(32) NOT NULL default '',
    dupid int(10) unsigned NOT NULL default '0',
    instime datetime NOT NULL default '0000-00-00 00:00:00',

    KEY (realm,reid,userid)
)
```