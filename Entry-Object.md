The two main objects the Dreamwidth source code uses are Entry and User. The Entry object stores information about a Dreamwidth post. Its definition resides in cgi-bin/LJ/Entry.pm and if you want to create a new object of this type you need to do so by calling LJ::Entry. I will summarize some of the important methods and attributes here.

1. Creating an Entry object

  1. Function: new

```perl
LJ::Entry->new($u, jitemid => $jitemid)
```

will return an Entry object. So will

```perl
LJ::Entry->new($u, ditemid => $ditemid)
```

provided that $u is the User object of the user this entry belongs to (in the case of communities, this is the community, not the poster) and $jitemid or $ditemid is the ID of an existing entry.

Please note that this can also create a 'zombie-entry' if the ID does not actually exist , so you need to make sure it is the correct one.

  1. Function: new_from_url

Sometimes it is useful to just construct a new Entry object from the URL of the entry. This can be done by calling

```perl
LJ::Entry->new($uri)
```

where $uri is the URL of the entry.

1. Entry object functions

For the purpose of this section, $entry will always be our Entry object.

  1. Function: ditemid

```perl
$entry->ditemid
```

returns the ditemid of that entry.

  1. Function: jitemid

```perl
$entry->jitemid
```

returns the jitemid of that entry.

  1. Function: user/userid

```perl
$entry->user
```

returns the User object of the account this entry was posted in, which is not necessarily the User object of the account this entry was posted by. For communities, the community's User object is returned.

```perl
$entry->userid
```

just returns the user ID of that user.

  1. Function: poster/posterid

```perl
$entry->poster
```

returns the User object of the account this entry was posted by, which is not necessarily the User object of the account this entry was posted in.

```perl
$entry->posterid
```

just returns the user ID of that user.

  1. Function: reply_url

```perl
$entry->reply_url
```

returns the correct ?mode=reply URL of your entry.

  1. Function: security

```perl
$entry->security
```

returns the security level of the entry as a string. This can be 'public', 'private', or 'usemask', which is members-only/access-locked in some way, including custom access filters.

  1. Function: subject_html

```perl
$entry->subject_html
```

returns the entry's subject as a string with HTML tags.

  1. Function: subject_text

```perl
$entry->subject_html
```

returns the entry's subject as a plain-text string.

  1. Function: url

```perl
$entry->url
```

returns the permalink (the one without any arguments) to the entry.

However, it can also be passed arguments. The most-often used are:

```perl
$entry->url(mode => 'reply')
```

which returns the link to the ?mode=reply page, just as

```perl
$entry->reply_url
```

does; and

```perl
$entry->url( anchor => "comments" )
```

which returns the link to the #comments anchor.

  1. Function: userpic

```perl
$entry->userpic
```

returns a LJ::Userpic object for this post, or undef if it was posted without an icon selected.

  1. Function: valid

As it is possible to construct 'zombie-entries' with invalid item IDs, you can check whether an entry actually exists using

```perl
$entry->valid
```

which will return either 1 or 0.

  1. Function: visible_to

If you want to check whether an entry is visible to a user $remote, where $remote is an User object, you can do this with

```perl
$entry->visible_to($remote)
```

which will return either 1 or 0.

1. Deleting an Entry Object

If you want to delete an entry, you can do this by calling

```perl
LJ::Entry->delete_entry($u, $jitemid)
```

This can only be done using the jitemid of the entry, not with the ditemid. The function return 1 if it succeeded, else it returns 0.