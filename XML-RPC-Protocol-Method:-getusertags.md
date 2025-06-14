Retrieves a list of the user's defined tags.

  1. Inputs

<strong>usejournal</strong>
<em>Scalar. Optional.</em>
Journal username that authenticating user has 'usejournal' access in, as given in the 'login' mode. Specify this key to get tags for another account that you have access to.

  1. Example Request

<syntaxhighlight lang="xml">
FIXME: add example
</syntaxhighlight>

  1. Outputs

<strong>tags</strong>
<em>Array of structs. Required.</em>
A list of structs for all of the returned tags. Containing keys:

:*<strong>name</strong> <em>Scalar. Required.</em> The name of the tag being returned.
:*<strong>security_level</strong> <em>Scalar. Required.</em> The security (visibility) of the tag being returned. This can be one of 'public', 'private', 'friends', or 'group'. Note that 'group' doesn't provide any information about which groups, but that can be inferred from the security breakdown elsewhere in the structure.
:*<strong>uses</strong> <em>Scalar. Optional.</em> If the tag has been used, returns the number of times it's been used overall.
:*<strong>display</strong> <em>Scalar. Optional.</em> If present and on, indicates that this tag is visible to the S2 style system. Tags with this value set to off are still usable, they're just not exposed to S2.
:*<strong>security</strong> <em>Struct. Optional.</em> Shows the breakdown of use by security category. Containing keys:
:**<strong>public</strong> <em>Scalar. Optional.</em> The number of times this tag has been used on a public post.
:**<strong>private</strong> <em>Scalar. Optional.</em> The number of times this tag has been used on a private post.
:**<strong>friends</strong> <em>Scalar. Optional.</em> The number of times this tag has been used on a Friends-only post.
:**<strong>groups</strong> <em>Struct. Optional.</em> Entries in the groups structure have the key being the id of the group (id as shown in [ gettrustgroups](XML-RPC Protocol Method: gettrustgroups ) mode) and the value being the number of times this tag has appeared on an entry secured to that group.

  1. Example Response

<syntaxhighlight lang="xml">
FIXME: add example
</syntaxhighlight>