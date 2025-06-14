The user being considered here is User X.  User Y is someone who User X has some kind of relationship to--note that this can include things like User Y subscribing to X, but X has nothing to do with them.

  1. DW Relationship Table

<table style="width=100%" border="1" cellspacing="0" cellpadding="3">
<tr><th></th><th></th><th colspan="4">User X</th></tr>
<tr><th></th><th></th><th>Subscribe</th><th>Access</th><th>Both</th><th>Neither</th></tr>
<tr><th rowspan="4">User Y</th><th>Subscribe</th>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XSYS</div>Mutual subscriptions; X and Y subscribe to each other but do not give each other access.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XAYS</div>X gives access to Y and Y subscribes to X, but Y does not give X access.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XBYS</div>X subscribes and gives access to Y, but Y only subscribes to X.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XNYS</div>X doesn't subscribe or give access to Y, but Y subscribes to X.</td></tr>
<tr><th>Access</th>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XSYA</div>X subscribes to Y, and Y gives access to X, but Y does not subscribe to X.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XAYA</div>Mutual access; X and Y give each other access, but neither subscribes to the other.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XBYA</div>X subscribes to Y and gives them access, but Y only gives access to X.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XNYA</div>X doesn't subscribe or give access to Y, but Y gives access to X.</td></tr>
<tr><th>Both</th>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XSYB</div>X only subscribes to Y, while Y subscribes and gives access to X.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XAYB</div>X only gives access to Y, while Y subscribes and gives access to X.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XBYB</div>X and Y both subscribe and give access to each other.  The equivalent of friending on LJ.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XNYB</div>X doesn't subscribe or give access to Y, but Y subscribes and gives access to X.</td></tr>
<tr><th>Neither</th>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XSYN</div>X subscribes to Y, while Y doesn't subscribe or give access to X.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XAYN</div>X gives access to Y, while Y doesn't subscribe or give access to X.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XBYN</div>X both subscribes and gives access to Y, while Y doesn't subscribe or give access to X.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XNYN</div>X and Y have no direct connections.</td></tr>
</table>

  1. Commentary on specific patterns, pre-launch

Right now, this is speculation.

    1. XSYS

<em>Mutual subscriptions; X and Y subscribe to each other but do not give each other access.</em>

This should be a decently common pattern; many people might want to watch and read each other's public content, but not go into the locked content.

    1. XAYS

<em>X gives access to Y and Y subscribes to X, but Y does not give X access.</em>

An instance of this usage pattern would be Y as a reader of author X's content.  Author X keeps all of their content locked from the general public, but gives access to interested readers.  However, Author X doesn't want to read everyone who is reading them, so they don't actually subscribe to Reader Y.

    1. XBYS

<em>X subscribes and gives access to Y, but Y only subscribes to X.</em>

This could be an effect of different usage or comfort levels for locked content between two users.  X might be more willing to share their locked content than Y.  Y might reserve locked content access to only a given few, for a variety of reasons.

    1. XNYS

<em>X doesn't subscribe or give access to Y, but Y subscribes to X.</em>

Popular journals could have many instances of this pattern: X writes interesting material that Y wants to read, but X isn't a reader of Y.  Y only wants to read X, however, not give X access to their locked content. This is probably the pattern that drove the split from friends into subscribe and access.

    1. XSYA

<em>X subscribes to Y, and Y gives access to X, but Y does not subscribe to X.</em>

Like [XAYS](User relationships#XAYS), but in reverse.

    1. XAYA

<em>Mutual access; X and Y give each other access, but neither subscribes to the other.</em>

Probably pretty rare.

    1. XBYA

<em>X subscribes to Y and gives them access, but Y only gives access to X.</em>

Pattern might occur when somebody does a "friends cut" with previously XBYB mutual friends, where Y doesn't care as much about who is reading their locked content as much as having less content to read.  In this instance, Y is doing the cut down, while X still subscribes and gives access to Y.

    1. XNYA

<em>X doesn't subscribe or give access to Y, but Y gives access to X.</em>

    1. XSYB

<em>X only subscribes to Y, while Y subscribes and gives access to X.</em>

Differing comfort levels or usage of locked content, like [XBYS](User relationships#XBYS), but in reverse.

    1. XAYB

<em>X only gives access to Y, while Y subscribes and gives access to X.</em>

Just like [XBYA](User relationships#XBYA), except reversed.

    1. XBYB

<em>X and Y both subscribe and give access to each other. The equivalent of friending on LJ.</em>

Expected to be a very popular pattern, since mutual friending on LJ is the norm.

    1. XNYB

<em>X doesn't subscribe or give access to Y, but Y subscribes and gives access to X.</em>

    1. XSYN

<em>X doesn't subscribe or give access to Y, but Y subscribes and gives access to X.</em>

Like [XNYS](User relationships#XNYS), but in reverse.

    1. XAYN

<em>X gives access to Y, while Y doesn't subscribe or give access to X.</em>

Like [XNYA](User relationships#XNYA), but in reverse.

    1. XBYN

<em>X both subscribes and gives access to Y, while Y doesn't subscribe or give access to X.</em>

Like [XNYB](User relationships#XNYB), but in reverse.

    1. XNYN

<em>X and Y have no direct connections.</em>

At least...no OVERT connections.

  1. LJ Relationship Table

This is for comparison--relationships on LJ are much simpler!

<table style="width=100%" border="1" cellspacing="0" cellpadding="3">
<tr><th></th><th></th><th colspan="2">User X</th></tr>
<tr><th></th><th></th><th>Friend</th><th>Not Friend</th></tr>
<tr><th rowspan="2">User Y</th>
<th>Friend</th>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XFYF</div>X and Y have friended each other.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XNYF</div>X has not friended Y, but Y has friended X.</td></tr>
<tr><th>Not Friend</th>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XFYN</div>X has friended Y, but Y has not friended X.</td>
<td valign="top"><div style="float: right; font-style: italic; font-size: small;">XNYN</div>X and Y have no direct connections.</td>
</tr>
</table>