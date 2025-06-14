This page describes how to code and enable beta features on a server from the perspective of a developer, including how to turn on beta features on your Dreamhack.

1. Putting a Feature into Beta

Features in active beta are listed on [Dreamwidth Beta](http://dreamwidth.org/betafeatures). To add a feature to that list, you will need to create a new module and configure the server to enable the feature beta.

Here is the bare minimum to get a module to work, to be placed in
    dw-free/cgi-bin/DW/BetaFeatures/featurename.pm

<syntaxhighlight lang="perl">
#!/usr/bin/perl
#
1. DW::BetaFeatures::featurename - Allow users to beta test featurename
#
1. Authors:
1. Afuna <coder.dw@afunamatata.com>
#
1. Copyright (c) 2011 by Dreamwidth Studios, LLC.
#
1. This program is free software; you may redistribute it and/or modify it under
1. the same terms as Perl itself. For a copy of the license, please reference
1. 'perldoc perlartistic' or 'perldoc perlgpl'.

package DW::BetaFeatures::featurename;

use strict;
use base "LJ::BetaFeatures::default";

1;
</syntaxhighlight>

Refer to the base implementation at dw-free/cgi-bin/LJ/BetaFeatures/default.pm for methods that you can override.

1. Configuring your Server to List the New Feature

To turn on beta features on your Dreamhack, you'll also need to enable them in your configuration.  The config lines for the DW beta features are commented out in etc/config-local.pl.  To enable them, copy those lines to ext/local/etc/config-local.pl (and uncomment if needed).  They will look something like this:

    %LJ::BETA_FEATURES = (
        "updatepage" => {
            start_time  => 0,
            end_time    => "Inf",
        },
    );

If you're writing a new feature, you will need to add a line for it here, e.g. by replacing "updatepage" with "featurename".

The actual names of the existing beta features can be found by going to [this page](http://www.dreamwidth.org/beta?uselang=debug) or asking about them at <dwcomm>dw_dev_training</dwcomm>.

1. Conditionally Enabling Features for Beta Testers

To determine whether a user has enabled a certain feature, use this in an if-statement:

  LJ::BetaFeatures->user_in_beta( $u => "featurename" );