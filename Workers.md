Workers are programs that don't run under control of Apache. They are processes which happen asynchronously, either because they use a lot of resources (e.g. search), or because they need to contact external sites (e.g. importer).

Some workers process [TheSchwartz](TheSchwartz) or [Gearman](Gearman) requests. Those normally run under control of worker-manager (see below). Some workers are manual, and depending on their purpose, can run either under control of worker-manager or be started by cron, or even just once when (re)starting the server. (Manual workers are a mixed lot, and there's no "one size fits all" option for them.)

**Before using workers that rely on [TheSchwartz](TheSchwartz) or [Gearman](Gearman), you will need to make sure that these services are [installed](http://www.livejournal.com/doc/server/lj.install.workers_setup_install.html) and [configured](http://www.livejournal.com/doc/server/lj.install.workers_setup_config.html) on your server.**

1. Starting and stopping workers

  1. Individually

When developing, you can start and debug individual workers from the shell prompt, by typing:

<syntaxhighlight lang="bash">$LJHOME/bin/worker/(worker-name) --verbose</syntaxhighlight>

The `--verbose` or `-v` flag makes sure that the worker stays in the foreground and provides extra debugging text. To stop the worker when you're done, use ^C.

If you run the worker without `--verbose` flag, it will continue running in the background even after you're done and have logged out. You probably don't want to do this! If you want run multiple workers at the same time, or have them keep running, use the worker-manager described below.

Most of the time, if you are developing a worker, you will have a separate shell where you run the worker and can see its error messages as you work. Remember that every time you edit the code run by the worker (whether it is directly in the worker or just the libraries the worker uses) you need to kill and restart the worker process itself, or the worker will not see your changes.

  1. Using worker-manager and workers.conf

[bin/worker-manager](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker-manager) takes care of starting, stopping, and restarting workers to maintain the numbers of workers set in [etc/workers.conf](https://github.com/dreamwidth/dw-free/blob/develop/etc/workers.conf) for each host it runs on. The `etc/workers.conf` syntax is pretty straightforward and described in the file itself. To start `bin/worker-manager` for normal use (daemonized), use:

<syntaxhighlight lang="bash">$LJHOME/bin/worker-manager</syntaxhighlight>

Or, if you want it to stay in the foreground and display progress/debug messages, use:

<syntaxhighlight lang="bash">$LJHOME/bin/worker-manager --debug</syntaxhighlight>

In both cases, killing it will also kill the workers it started.

If you find that you do not want to use some workers (for testing, temporarily, or long-term), you may turn them off in the configuration. In `/etc/workers.conf`, setting the count to 0 will not start any of that worker. Commenting out the line on which that worker appears (with a #) will not start any of that worker. These are best for temporary changes. For a permanent change, you may also entirely remove the line on which that worker appears .

  1. Using cron or at server boot time

Please refer to your OS documentation. The crontab(1) and init(8) manpages are probably most relevant.

1. List of workers

Below is a list of all the workers in the `$LJHOME/bin/worker` directory.

{| border="1"
|+ Workers in alphabetical order of filename
! Filename !! Type !! Category !! Function and notes
|-
! [birthday-notify](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/birthday-notify)
| Manual || [ESN](ESN) || Fire LJ::Event::Birthday [ESN events](ESN#Events) for users whose birthdays are soon
|-
! [change-poster-id](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/change-poster-id)
| [TheSchwartz](TheSchwartz) || Journal content || Does the backend work associated with claiming an OpenID account
|-
! [content-importer](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/content-importer)
| [TheSchwartz](TheSchwartz) || [Importer](Importer) || Import all content
|-
! [content-importer-lite](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/content-importer-lite)
| [TheSchwartz](TheSchwartz) || [Importer](Importer) || Import some content (everything except entries and comments)
|-
! [content-importer-verify](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/content-importer-verify)
| [TheSchwartz](TheSchwartz) || [Importer](Importer) || Verify import password
|-
! [directory-meta](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/directory-meta)
| Manual || Directory/user search || Update packed user data in mysql, used by search-updater to update the binary data file
|-
! [distribute-invites](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/distribute-invites)
| [TheSchwartz](TheSchwartz) || [Invite codes](Invite code generation#Multiple_user_grants) || Email distributed invite codes
|-
! dw-send-email
| ? || emails || or your email won't work
|-
! [embeds](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/embeds)
| [TheSchwartz](TheSchwartz) || Embed codes || Grab titles from embed APIs
|-
! [esn-cluster-subs](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/esn-cluster-subs)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stage 2
|-
! [esn-cluster-subs-mass](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/esn-cluster-subs-mass)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stage 2 (mass)
|-
! [esn-filter-subs](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/esn-filter-subs)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stage 3
|-
! [esn-filter-subs-mass](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/esn-filter-subs-mass)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stage 3 (mass)
|-
! [esn-fired-event](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/esn-fired-event)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stage 1
|-
! [esn-fired-event-mass](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/esn-fired-event-mass)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stage 1 (mass)
|-
! [esn-process-sub](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/esn-process-sub)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stage 4
|-
! [esn-process-sub-mass](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/esn-process-sub-mass)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stage 4 (mass)
|-
! [expunge-users](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/expunge-users)
| Manual || [Account deletion](Purging deleted users) || Expunge (permanently) accounts deleted more than 60 days ago
|-
! [import-eraser](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/import-eraser)
| [TheSchwartz](TheSchwartz) || [Importer](Importer) || Erases all imported content from a specified journal
|-
! [import-scheduler](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/import-scheduler)
| Manual || [Importer](Importer) || Queue importing jobs in the right order
|-
! [incoming-email](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/incoming-email)
| [TheSchwartz](TheSchwartz) || Incoming email || Handles email posting, email support requests, email support follow-up
|-
! [latest-feed](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/latest-feed)
| [TheSchwartz](TheSchwartz) || Latest things || Heavy lifting for the Latest Things page
|-
! [lazy-cleanup](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/lazy-cleanup)
| [TheSchwartz](TheSchwartz) || Journal management || Postpone some of the work of entry deletion
|-
! [paidstatus](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/paidstatus)
| Manual || Payments || Process paid carts, expired paid accounts, and paid accounts expiring soon
|-
! [process-esn](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/process-esn)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stages 1-4 combined
|-
! [process-esn-mass](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/process-esn-mass)
| [TheSchwartz](TheSchwartz) || [ESN](ESN) || [Notification delivery](ESN#Firing_events_and_delivering_notifications) stage 1-4 combined (mass)
|-
! [process-eventlogrecord](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/process-eventlogrecord)
| [TheSchwartz](TheSchwartz) || Disabled || Not used currently, may want to get rid of it along with LJ::EventLogRecord, LJ::EventLogRecord::*
|-
! [process-privacy](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/process-privacy)
| [TheSchwartz](TheSchwartz) || Entry privacy || Process mass entry privacy changes
|-
! [resolve-extacct](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/resolve-extacct)
| [Gearman](Gearman) || External accounts || Determine the account type (personal/community/syndicated)
|-
! [schedule-synsuck](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/schedule-synsuck)
| Manual || Syndication || Queue TheSchwartz jobs for updating syndicated accounts
|-
! [search-constraints](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/search-constraints)
| [Gearman](Gearman) || Directory/user search || Convert a single constraint (e.g., trusted by x) to a set handle, using cached results when possible
|-
! [search-lookup](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/search-lookup)
| [Gearman](Gearman) || Directory/user search || Initiate search, filtering with each constraint's set handle, returning the intersection; reads the binary data file once at startup so it should be restarted often
|-
! [search-updater](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/search-updater)
| Manual || Directory/user search || Copy packed user data from mysql to the binary data file; has some bitrot: refers to bin/ljworkerctl which is ljcomint so it can't actually restart search-lookup
|-
! [send-email](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/send-email)
| [TheSchwartz](TheSchwartz) || [Sending email](TheSchwartz#Sending_non-ESN_email_to_a_user) || Send email to users
|-
! [send-email-mass](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/send-email-mass)
| [TheSchwartz](TheSchwartz) || [Sending email](TheSchwartz#Sending_non-ESN_email_to_a_user) || Send email to users (mass)
|-
! [send-email-ses](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/send-email-ses)
| [TheSchwartz](TheSchwartz) || [Sending email](TheSchwartz#Sending_non-ESN_email_to_a_user) || Send email to users through Amazon SES
|-
! [shop-creditcard-charge](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/shop-creditcard-charge)
| [Gearman](Gearman) || Payments || Charge a user's credit card
|-
! [spellcheck-gm](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/spellcheck-gm)
| [Gearman](Gearman) || Journal content || Gearman worker for running spellcheck on requested text
|-
! [sphinx-copier](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/sphinx-copier)
| [TheSchwartz](TheSchwartz) || Full-text search || Keep the full-text search database in sync with actual entries
|-
! [sphinx-search-gm](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/sphinx-search-gm)
| [Gearman](Gearman) || Full-text search || Interface to the core sphinx search
|-
! [stats-collection](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/stats-collection)
| Manual || Site stats || Collect/compile statistics
|-
! [support-notify](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/support-notify)
| [TheSchwartz](TheSchwartz) || Support board || Email users about support answers they received or support actions they subscribed to
|-
! [synsuck](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/synsuck)
| [TheSchwartz](TheSchwartz) || Syndication || Updates syndicated account from feed source, started by [bin/worker/schedule-synsuck](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/schedule-synsuck) or through the hubbub system
|-
! [sysban-gm](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/sysban-gm)
| [Gearman](Gearman) || Site administration || Retrieve sysban entries by type
|-
! [t-memlimit](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/t-memlimit)
| Manual || Testing || Memory stress test
|-
! [taglib-gm](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/taglib-gm)
| [Gearman](Gearman) || Journal content || Retrieve user's tags
|-
! [talklib-gm](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/talklib-gm)
| [Gearman](Gearman) || Journal content || Update entry comment count, needed... not sure
|-
! [userpic-resize-gm](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/userpic-resize-gm)
| [Gearman](Gearman) || Userpics || Resize userpics larger than maximum height or width
|-
! [xpost](https://github.com/dreamwidth/dw-free/blob/develop/bin/worker/xpost)
| [TheSchwartz](TheSchwartz) || Crossposting || Crossposts new or edited entries
|}