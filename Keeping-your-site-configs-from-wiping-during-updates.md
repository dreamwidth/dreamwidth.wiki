If you are working with <tt>dw-nonfree</tt> code, updates can wipe your site config files.  This is a way to get around that.

First, edit <tt>$LJHOME/etc/config-local.pl</tt> to your satisfaction.  Then, make your local directories:

```bash
cd $LJHOME
mkdir cvs/local cvs/local/etc cvs/local/cvs
cp etc/config-local.pl cvs/local/etc
```

Create <tt>$LJHOME/cvs/local/cvs/multicvs-private.conf</tt> and put this in it:

 local .

Then, copy it to the main <tt>cvs</tt> directory:

 cp $LJHOME/cvs/local/cvs/multicvs-private.conf $LJHOME/cvs/

From now on, if you want to make changes to <tt>config-local.pl</tt>, do them to the <tt>cvs/local/etc/config-local.pl</tt> version.

  1. Old instructions

Previously, these instructions used <tt>$LJHOME/cvs/local/cvs/multicvs-local.conf</tt>.  If you followed them, you can delete that file now and use the system set up above:

 rm $LJHOME/cvs/local/cvs/multicvs-local.conf