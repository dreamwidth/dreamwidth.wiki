Returns a verbose list of information about a user's watch list (those that the user has subscribed to) and/or the user's trust list (those that the user has granted access to). Also can get the user's watched-by list, trusted-by list, content filters and trust groups.

  1. Inputs

<strong>includewatchedusers</strong>
<em>Scalar. Optional.</em>
If set to 1, you will get back the list of those to whom the user has subscribed.

<strong>includewatchedby</strong>
<em>Scalar. Optional.</em>
If set to 1, you will get back the list of those who have subscribed to the user.

<strong>includetrustedusers</strong>
<em>Scalar. Optional.</em>
If set to 1, you will get back the list of those to whom the user has granted access.

<strong>includetrustedby</strong>
<em>Scalar. Optional.</em>
If set to 1, you will get back the list of those who have granted access to the user.

<strong>includecontentfilters</strong>
<em>Scalar. Optional.</em>
If set to 1, you will get back the user's list of content filters.

<strong>includetrustgroups</strong>
<em>Scalar. Optional.</em>
If set to 1, you will get back the user's list of trust groups (same as the list returned by [gettrustgroups](XML-RPC Protocol Method: gettrustgroups)).

<strong>limit</strong>
<em>Scalar. Optional.</em>
If set to a numeric value greater than zero, this mode will only return the number of results indicated, up to a maximum set by the $LJ::MAX_WT_EDGES_LOAD variable. Applies to the trustedusers, trustedbys, watchedusers and watchedbys lists.

<strong>includebdays</strong>
<em>Scalar. Optional.</em>
If set to 1, you will also get back user birthdays with the results below.

  1. Example Request

<syntaxhighlight lang="xml">
FIX ME: add example
</syntaxhighlight>

  1. Outputs

<strong>trustedusers</strong>
<em>Array of structs. Optional.</em> If the <strong>includetrustedusers</strong> key was set, a struct with the following keys is returned for each of the trusted users (those to whom the user has granted access):

:*<strong>username</strong> <em>Scalar. Required.</em> The username of the trusted user.
:*<strong>fullname</strong> <em>Scalar. Required.</em> The full name of the trusted user.
:*<strong>identity_type</strong> <em>Scalar. Optional.</em> If the trusted user's type is identity: Type of identity user, OpenID, TypeKey, etc.
:*<strong>identity_value</strong> <em>Scalar. Optional.</em> If the trusted user's type is identity: Value for identity, OpenID is a URL.
:*<strong>identity_display</strong> <em>Scalar. Optional.</em> If the trusted user's type is identity: Pretty display name of an identity user.
:*<strong>birthday</strong> <em>Scalar. Optional.</em> The trusted user's birthday. This is returned only if that user has set their birthday to be publicly visible on their profile. To receive this field you will also need to request it, using the <strong>includebdays</strong> key.
:*<strong>fgcolor</strong> <em>Scalar. Required.</em> The foreground color assigned to the trusted user.
:*<strong>bgcolor</strong> <em>Scalar. Required.</em> The background color assigned to the trusted user.
:*<strong>groupmask</strong> <em>Scalar. Required.</em> If the trusted user's group mask is not "1" (just bit 0 set), then this variable is returned with a 32-bit unsigned integer with bit 0 always set, and bits 1-30 set for each group this trusted user is a part of. Bit 31 is reserved.
:*<strong>type</strong> <em>Scalar. Optional.</em> The trusted user's journal type. This value can be one of 'community', 'syndicated' or 'identity', depending on the journaltype of the account in question. The account is a normal personal account when this value is not sent.
:*<strong>status</strong> <em>Scalar. Optional.</em> The trusted user's status. This value can be one of 'deleted', 'suspended' or 'purged', depending on the status of the account in question. The account is in the normal visible state when this value is not sent.

<strong>trustedbys</strong>
<em>Array of structs. Optional.</em> If the <strong>includetrustedbys</strong> key was set, a struct with the following keys is returned for each of the trusting users (those who have granted access to the user):

:*<strong>username</strong> <em>Scalar. Required.</em> The username of the trusting user.
:*<strong>fullname</strong> <em>Scalar. Required.</em> The full name of the trusting user.
:*<strong>identity_type</strong> <em>Scalar. Optional.</em> If the trusting user's type is identity: Type of identity user, OpenID, TypeKey, etc.
:*<strong>identity_value</strong> <em>Scalar. Optional.</em> If the trusting user's type is identity: Value for identity, OpenID is a URL.
:*<strong>identity_display</strong> <em>Scalar. Optional.</em> If the trusting user's type is identity: Pretty display name of an identity user.
:*<strong>birthday</strong> <em>Scalar. Optional.</em> The trusting user's birthday. This is returned only if that user has set their birthday to be publicly visible on their profile. To receive this field you will also need to request it, using the <strong>includebdays</strong> key.
:*<strong>type</strong> <em>Scalar. Optional.</em> The trusting user's journal type. This value can be one of 'community', 'syndicated' or 'identity', depending on the journaltype of the account in question. The account is a normal personal account when this value is not sent.
:*<strong>status</strong> <em>Scalar. Optional.</em> The trusting user's status. This value can be one of 'deleted', 'suspended' or 'purged', depending on the status of the account in question. The account is in the normal visible state when this value is not sent.

<strong>watchedusers</strong>
<em>Array of structs. Optional.</em> If the <strong>includewatchedusers</strong> key was set, a struct with the following keys is returned for each of the watched users (those to whom the user has subscribed):

:*<strong>username</strong> <em>Scalar. Required.</em> The username of the watched user.
:*<strong>fullname</strong> <em>Scalar. Required.</em> The full name of the watched user.
:*<strong>identity_type</strong> <em>Scalar. Optional.</em> If the watched user's type is identity: Type of identity user, OpenID, TypeKey, etc.
:*<strong>identity_value</strong> <em>Scalar. Optional.</em> If the watched user's type is identity: Value for identity, OpenID is a URL.
:*<strong>identity_display</strong> <em>Scalar. Optional.</em> If the watched user's type is identity: Pretty display name of an identity user.
:*<strong>birthday</strong> <em>Scalar. Optional.</em> The watched user's birthday. This is returned only if that user has set their birthday to be publicly visible on their profile. To receive this field you will also need to request it, using the <strong>includebdays</strong> key.
:*<strong>fgcolor</strong> <em>Scalar. Required.</em> The foreground color assigned to the watched user.
:*<strong>bgcolor</strong> <em>Scalar. Required.</em> The background color assigned to the watched user.
:*<strong>groupmask</strong> <em>Scalar. Required.</em> If the watched user's group mask is not "1" (just bit 0 set), then this variable is returned with a 32-bit unsigned integer with bit 0 always set, and bits 1-30 set for each group this watched user is a part of. Bit 31 is reserved.
:*<strong>type</strong> <em>Scalar. Optional.</em> The watched user's journal type. This value can be one of 'community', 'syndicated' or 'identity', depending on the journaltype of the account in question. The account is a normal personal account when this value is not sent.
:*<strong>status</strong> <em>Scalar. Optional.</em> The watched user's status. This value can be one of 'deleted', 'suspended' or 'purged', depending on the status of the account in question. The account is in the normal visible state when this value is not sent.

<strong>watchedbys</strong>
<em>Array of structs. Optional.</em> If the <strong>includewatchedbys</strong> key was set, a struct with the following keys is returned for each of the watching users (those who have subscribed to the user):

:*<strong>username</strong> <em>Scalar. Required.</em> The username of the watching user.
:*<strong>fullname</strong> <em>Scalar. Required.</em> The full name of the watching user.
:*<strong>identity_type</strong> <em>Scalar. Optional.</em> If the watching user's type is identity: Type of identity user, OpenID, TypeKey, etc.
:*<strong>identity_value</strong> <em>Scalar. Optional.</em> If the watching user's type is identity: Value for identity, OpenID is a URL.
:*<strong>identity_display</strong> <em>Scalar. Optional.</em> If the watching user's type is identity: Pretty display name of an identity user.
:*<strong>birthday</strong> <em>Scalar. Optional.</em> The watching user's birthday. This is returned only if that user has set their birthday to be publicly visible on their profile. To receive this field you will also need to request it, using the <strong>includebdays</strong> key.
:*<strong>type</strong> <em>Scalar. Optional.</em> The watching user's journal type. This value can be one of 'community', 'syndicated' or 'identity', depending on the journaltype of the account in question. The account is a normal personal account when this value is not sent.
:*<strong>status</strong> <em>Scalar. Optional.</em> The watching user's status. This value can be one of 'deleted', 'suspended' or 'purged', depending on the status of the account in question. The account is in the normal visible state when this value is not sent.

<strong>contentfilters</strong>
<em>Array of structs. Optional.</em> If the <strong>includecontentfilters</strong> key was set, an array of the user's content filters is returned, listed in the order specified by each group's sortorder. A struct with the following keys is returned for each of the groups:

:*<strong>id</strong> <em>Scalar. Required.</em> The bit number for this content filter, from 1-30.
:*<strong>name</strong> <em>Scalar. Required.</em> The name of this content filter.
:*<strong>sortorder</strong> <em>Scalar. Required.</em> The sort integer for this content filter, from 0-255.
:*<strong>public</strong> <em>Scalar. Required.</em> Set to '1' if this content filter is public, otherwise set to '0'.
:*<strong>data</strong> <em>Scalar. Required.</em> String which contains a space-separated list of the usernames in this content filter.

<strong>trustgroups</strong>
<em>Array of structs. Optional.</em> If the <strong>includetrustgroups</strong> key was set, an array of the user's trust groups is returned, listed in the order specified by each group's sortorder. A struct with the following keys is returned for each of the groups:

:*<strong>id</strong> <em>Scalar. Required.</em> The bit number for this trust group, from 1-30.
:*<strong>name</strong> <em>Scalar. Required.</em> The name of this trust group.
:*<strong>sortorder</strong> <em>Scalar. Required.</em> The sort integer for this trust group, from 0-255.
:*<strong>public</strong> <em>Scalar. Required.</em> Set to '1' if this trust group is public, otherwise set to '0'.

  1. Example Response

<syntaxhighlight lang="xml">
FIX ME: add example
</syntaxhighlight>