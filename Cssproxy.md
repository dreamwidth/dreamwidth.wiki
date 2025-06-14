1. Enabling cssproxy

    1. As a subdomain

To enable the cssproxy as a subdomain, first make sure your DNS settings are correct.  You will need a wildcard subdomain record. If you're not sure about what this is, check out the "DNS Management" section of [Subdomain setup](Subdomain setup).

Then, you will need to add the following to `etc/config.pl`:

```perl
$CSSPROXY = "http://cssproxy.$DOMAIN/";
```

You will also have to add a line to the `%SUBDOMAIN_FUNCTION` hash and create it if it does not already exist:

```perl
%SUBDOMAIN_FUNCTION = (
    'cssproxy' => 'cssproxy',
);
```

Note that ```perl
$USER_VHOSTS = 1;
``` must be enabled (if you followed the instructions in [Subdomain setup](Subdomain setup), you should already have finished this).

    1. Without a subdomain

No instructions yet.