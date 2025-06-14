1. Creating your fork

- not github (handled by bootstrap.pl?)
```
git clone git://github.com/dreamwidth/dw-free.git
git flow init # say yes to everything
git checkout develop
git pull origin develop
```

- github
1. Set up github account (need link)
1. go to http://github.com/dreamwidth/dw-free
1. fork it!
1. git clone $ssh_url
1. git flow init # say yes to everything
1. git checkout develop
1. git pull origin develop

    1. Starting a feature
 <!-- git flow feature abcabc does the same thing but help is easier to remember -->

```
git flow feature start [name]
```

Edit files and save your changes.

Commit the patch with the bug number and a clear description of what was changed. This will later on be publicly visible in the central dreamwidth repository, so be as descriptive as possible.

```
git commit -m "Bug 123. Change CSS class from .misspelled to .spelled-right"
```

    1. Making your feature public

```
git flow feature publish [name]
```

    1. Creating a pull request
1. Go to your feature branch on github. Something like https://github.com/[yourname]/dw-free/tree/feature/[featurename] (or go to your repo and select your feature branch from the dropdown -- need to describe clearly)
1. Click the "Pull Request" button
1. "Change Commits"
1. Change dreamwidth/dw-free @ master to dreamwidth/dw-free @ <strong>develop</strong>
1. Submit the pull request

This sends in a request to the central DW repository to review and integrate your changes. It makes your changes available for review / discussion.

Now, if you want to work on something else, you can start a new feature with "git flow feature start" (see above".

NOTE: needs something about upgrading to the updated version of the code before submitting

    1. Tweaking your pull request
Most pull requests will need to be further tweaked before the code can be integrated with the main repository. It might be something minor, like a typo, or something more major, like a security issue.

in any case, this is an expected part of the process, so here's how to submit additional changes.

1. start working on your feature:
```
git flow feature checkout [name]
```
1. edit your files, save your changes
1. ```
git commit -am "Bug 123. Fix typo"
```
1. git push

That's it! Your pull request is automatically updated on github, and the reviewers and committers will be able to see your further changes

    1. Updating your code