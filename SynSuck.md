> 🔄 **Needs updating.**

SynSuck is the [worker](Workers) that retrieves ("sucks") the contents of syndicated feeds for the site. If SynSuck is not running, all feeds will fail to update. If all feeds fail to update, make sure that SynSuck is running and/or not broken. 

This schedules the feeds to be downloaded:

 $LJHOME/bin/worker-manager --debug

Then run this to actually suck the feeds in:

 $LJHOME/bin/ljmaint.pl synsuck

See also: [Setting Up PubSubHubbub](Setting-Up-PubSubHubbub)
