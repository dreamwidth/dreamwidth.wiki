1. Definition
```sql
CREATE TABLE openid_trust (
    userid int(10) unsigned NOT NULL default '0',
    endpoint_id int(10) unsigned NOT NULL default '0',
    trust_time int(10) unsigned NOT NULL default '0',
    duration enum('always','once') NOT NULL default 'always',
    last_assert_time int(10) unsigned default NULL,
    flags tinyint(3) unsigned default NULL,

    PRIMARY KEY  (userid,endpoint_id),
    KEY endpoint_id (endpoint_id)
)
```