cd $LJHOME
 for i in $(bin/cvsreport.pl -n -1); do
    echo "Removing $i" && rm $i;
 done