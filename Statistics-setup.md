The stats for any DW installation can be found at:

 %%SITEROOT%%/stats.bml

You can manually update the statistics with these commands:

```
$LJHOME/bin/ljmaint.pl genstats # Generate nightly stats
$LJHOME/bin/ljmaint.pl genstats_size # Generate site size stats
$LJHOME/bin/ljmaint.pl genstats_weekly # Generate weekly stats
$LJHOME/bin/ljmaint.pl genstatspics # Generate stat graphs
```

But it's best to add these as scheduled cron jobs.
