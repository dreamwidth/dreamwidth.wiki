If a feed account has been misnamed it is best to edit it rather than creating a new feed account with the new name.

1. Report

[Submit a support request](http://www.dreamwidth.org/support/submit) in the 'Feeds' category with 'wrong name for feed-account-name' as a summary (or anything else you prefer) and then fill in the 'Question or problem':

- mention the incorrect feed account name.
- mention the correct feed account name.

1. Edit

If you have the syn_edit [priv](Privs), create a feed with the correct name but a wrong URL (use a valid URL which you know isn't already in use), then go to the [Admin Console](http://www.dreamwidth.org/admin/console/) and merge it into the feed with the wrong name but right URL. So that would look like:

<syntaxhighlight lang="bash">syn_merge wrong_name to right_name using right_URL</syntaxhighlight>