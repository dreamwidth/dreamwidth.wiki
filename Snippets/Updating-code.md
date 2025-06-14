cd $LJHOME
 bin/cvsreport.pl -update
 # only sync changes from the CVS to the live code
 bin/cvsreport.pl -sync -cvsonly
 bin/cvsreport.pl -sync -cvsonly
}|1|| }}
 # order of commands is important
 $LJHOME/bin/upgrading/update-db.pl -r -p --innodb
 $LJHOME/bin/upgrading/update-db.pl -r --cluster=all --innodb
 $LJHOME/bin/upgrading/texttool.pl load