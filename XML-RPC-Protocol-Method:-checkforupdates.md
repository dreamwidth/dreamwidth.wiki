Check whether there are any new updates available for you on your read list. Replaces "checkfriends".

  1. Inputs

<strong>lastupdate</strong>
<em>Scalar. Optional.</em>
Last update time you are aware of, taken from previous calls to checkforupdates. If not provided, will assume you have never received any updates. Format: "2010-12-31 00:00:00"

<strong>filter</strong>
<em>Scalar. Optional.</em>
Name of a content filter whose members you wish to filter to. If not provided, check for updates from all journals on your read list.

  1. Outputs

<strong>new</strong>
<em>Scalar. Required.</em>
1 if you sent a lastupdate argument, and there are new items since then. 0 in all other cases.

<strong>interval</strong>
<em>Scalar. Required.</em>
Number of seconds that the results are cached. Wait for at least this long before running checkforupdates again.

<strong>lastupdate</strong>
<em>Scalar. Required.</em>
Time that someone last updated, in "2010-12-31 00:00:00" format. Store this and send it back the next time you run checkforupdates.