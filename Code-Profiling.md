You'll need the [Dev Tools](Dev Tools) repository set up.

Example config for Apache:

```

PerlSetEnv   LJHOME /home/dw

1. comment FOR profiling
MaxClients 10
StartServers 3

1. uncomment FOR profiling
StartServers 1
MaxClients 1

PerlSetEnv WANT_NYTPROF 0
1. -- NYTProf
PerlSetEnv NYTPROF file=/home/dw/logs/nytprof/log
#PerlSetEnv WANT_NYTPROF 1

1. uncomment for debugging
1. then run apache manually with -X
#PerlSetEnv WANT_APACHE_DB 1

1. leave this uncommented!
PerlRequire  /home/dw/cgi-bin/setup_inc.pl
PerlModule   DWDevelopment::ProfilingBootstrap

```