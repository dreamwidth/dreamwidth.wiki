1. Definition
```sql
CREATE TABLE captcha_cache (
    `captcha_id` INT UNSIGNED NOT NULL auto_increment,
    `question`   VARCHAR(255) NOT NULL,
    `answer`     VARCHAR(255) NOT NULL,
    `issuetime`  INT UNSIGNED NOT NULL DEFAULT 0,

    PRIMARY KEY (`captcha_id`),
    INDEX(`issuetime`)
)
```