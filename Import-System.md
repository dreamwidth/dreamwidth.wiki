1. Code Files/Locations

  1. Interface

```
htdocs/tools/importer.bml
cgi-bin/LJ/Widget/ImportChooseData.pm
cgi-bin/LJ/Widget/ImportQueueStatus.pm
cgi-bin/LJ/Widget/ImportStatus.pm
cgi-bin/LJ/Widget/ImportConfirm.pm
cgi-bin/LJ/Widget/ImportChooseSource.pm
bin/upgrading/en.dat -- widget.importstatus*
```

  1. Protocol

```
cgi-bin/ljprotocol.pl -- importer_bypass
```

== Backend ==

```
cgi-bin/DW/ContentImporter.pm
```

  1. Worker

```
bin/worker/content-importer-verify
bin/worker/import-scheduler
bin/worker/content-importer
bin/worker/content-importer-lite
```

```
cgi-bin/DW/Worker/ContentImporter.pm
cgi-bin/DW/Worker/ContentImporter/
cgi-bin/DW/Worker/ContentImporter/UserPictures.pm
cgi-bin/DW/Worker/ContentImporter/LiveJournal/Userpics.pm
cgi-bin/DW/Worker/ContentImporter/LiveJournal/Verify.pm
cgi-bin/DW/Worker/ContentImporter/LiveJournal/Bio.pm
cgi-bin/DW/Worker/ContentImporter/LiveJournal/Friends.pm
cgi-bin/DW/Worker/ContentImporter/LiveJournal/Entries.pm
cgi-bin/DW/Worker/ContentImporter/LiveJournal/Tags.pm
cgi-bin/DW/Worker/ContentImporter/LiveJournal/FriendGroups.pm
cgi-bin/DW/Worker/ContentImporter/LiveJournal/Comments.pm
cgi-bin/DW/Worker/ContentImporter/LiveJournal.pm
cgi-bin/DW/Worker/ContentImporter/Local/Userpics.pm
cgi-bin/DW/Worker/ContentImporter/Local/Bio.pm
cgi-bin/DW/Worker/ContentImporter/Local/Entries.pm
cgi-bin/DW/Worker/ContentImporter/Local/TrustGroups.pm
cgi-bin/DW/Worker/ContentImporter/Local/Tags.pm
cgi-bin/DW/Worker/ContentImporter/Local/Comments.pm
```

  1. Events

```
cgi-bin/LJ/Event/ImportStatus.pm
```

  1. Logic

```
cgi-bin/DW/Logic/Importer.pm
```

  1. Database

```
bin/upgrading/proplists.dat -- talkproplist.import_source talkproplist.imported_from
bin/upgrading/update-db-general.pl -- register_tablecreate("import_items"
```