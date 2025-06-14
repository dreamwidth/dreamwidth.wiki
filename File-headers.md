All files you create as part of your DW development work should have an appropriate file header. If you completely rewrite a file that used to be part of LiveJournal's "livejournal" repository, but no original code remains, you should indicate that as well (along with a link to LJ's license).

  1. Copyright

Copyright is maintained by the Dreamwidth Studios, LLC. organization, as all committers/contributors should have signed a contributor's agreement to properly grant license to their work.  But authors should be noted for credit purposes.

If the file was modified in the years after it was created, or modified on more than one year, the copyright years should reflect that, but always in the first-last form, even if they're consecutive years or there would be gaps in the list. For instance, a file created in 2009 and modified in 2010 should have "2009-2010" instead of "2009, 2010"; a file created in 2009 and modified in 2010 and 2012 (but not 2011) should have "2009-2012" instead of "2009, 2010, 2012" or "2009-2010, 2012".

  1. Authors list

Rule of thumb: if you are writing a new file, you can add yourself to the authors.  If you are editing an existing file, you should only add yourself to the authors list if you are making significant changes (>10% or 100 lines, whichever is less).  (Fixing typos does not qualify one to be a called out author of a file, sorry!)

Exception: if you're splitting a file into two or more new files and deleting the original (eg, when converting a site page from BML to TT), keep the original authors and add yourself to the list for all new files, even if one of the new files ends up with more than 90% of the code that was in the original file.

Note: in both cases, author call-outs are just name and email address. Even for major changes, go to the repo if you want to know who did what.

  1. Example headers
    1. Brand-new file, dw-free

<source lang="perl">#!/usr/bin/perl
#
1. DW::Setting::AwesomeNewFeature
#
1. This file is the accompanying settings package for AwesomeNewFeature. It allows users to set and
1. clear their setting choices.
#
1. Authors:
1. J. Random Hacker <jrh@example.org>
#
1. Copyright (c) 2012 by Dreamwidth Studios, LLC.
#
1. This program is free software; you may redistribute it and/or modify it under
1. the same terms as Perl itself.  For a copy of the license, please reference
1. 'perldoc perlartistic' or 'perldoc perlgpl'.
#</source>

    1. Brand new file, dw-nonfree

<source lang="perl">#!/usr/bin/perl
#
1. site/world-domination.bml
#
1. This file explains Dreamwidth's plans for world domination. Be sure to keep it updated!
#
1. Authors:
1. J. Random Hacker <jrh@example.org>
#
1. Copyright (c) 2012 by Dreamwidth Studios, LLC.
#
1. This program is NOT free software or open-source; you can use it as an
1. example of how to implement your own site-specific extensions to the
1. Dreamwidth Studios open-source code, but you cannot use it on your site
1. or redistribute it, with or without modifications.
#</source>

    1. Header for file that was lj code and has been totally rewritten

<source lang="perl">#!/usr/bin/perl
#
1. LJ::Setting::RevampedFeature
#
1. LJ::Setting module for playing with RevampedFeature.
#
1. Author:
1. J. Random Hacker <jrh@example.org>
#
1. Copyright (c) 2012 by Dreamwidth Studios, LLC.
#
1. The original version of this program was authored by LiveJournal.com
1. and distributed under the terms of the license supplied by LiveJournal Inc,
1. which can be found at:
1. http://code.livejournal.org/trac/livejournal/browser/trunk/LICENSE-LiveJournal.txt
#
1. This program has since been wholly rewritten by Dreamwidth Studios.
1. No parent code remains.
#
1. This program is free software; you may redistribute it and/or modify it under
1. the same terms as Perl itself.  For a copy of the license, please reference
1. 'perldoc perlartistic' or 'perldoc perlgpl'.
#</source>

    1. Header for files that were livejournal code and have been partially rewritten/changed

```perl
1. This code was forked from the LiveJournal project owned and operated
1. by Live Journal, Inc. The code has been modified and expanded by
1. Dreamwidth Studios, LLC. These files were originally licensed under
1. the terms of the license supplied by Live Journal, Inc, which can
1. currently be found at:
#
1. http://code.livejournal.org/trac/livejournal/browser/trunk/LICENSE-LiveJournal.txt
#
1. In accordance with the original license, this code and all its
1. modifications are provided under the GNU General Public License.
1. A copy of that license can be found in the LICENSE file included as
1. part of this distribution.
```