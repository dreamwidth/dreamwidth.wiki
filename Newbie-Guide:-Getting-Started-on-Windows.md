1. Contributor Licensing Agreement

The very first thing you need to do is [read and sign a Contributor Licensing Agreement](Contributor_Licensing_Agreement) and mail it to Denise. If you don't agree with its terms Dreamwidth won't be able to accept your code; if you've submitted code but Denise doesn't have your CLA your code can't be used. So read it, think it over, sign it, mail it then wait until you're told it's been received. Now you can get started.

1. What do you need and why?

Because you're on Windows, you have to use quite a number of tools to access and manage things so this part might seem a little daunting. The good news is that 1) you're used to being flexible and resourceful, right? 2) once you've got everything set up things will be much simpler and intuitive.

So what do you need?

1. You need a github.com account to be able to fetch and copy the Dreamwith code, find issues to work on, and publish your code so it can be integrated to Dreamwidth. This is both where all the Dreamwidth code comes from and where your own code will end up but you won't do much work on the site itself.
1. You need a Dreamhack to see what your changes will do on the site for real. Think of a Dreamhack as an online mirror of the Dreamwidth site which you can do whatever you want with.
1. You need PuTTY to connect github.com to your Dreamhack, to connect your Dreamhack to github.com, and manage your work. Think of PuTTY as your command center.
1. You need WinSCP to visualize your Dreamhack files and be able to open them in a text editor. Think of WinSCP as a Dreamhack Explorer.
1. You need a text editor to edit your files.

  1. Create an account on GitHub

Go to [GitHub](https://github.com/) and create your account.

  1. On your GitHub account

You need to fork the Dreamwidth code onto your own account. Forking is like cloning and branching. It will copy the code and also label your copy as being a branch (a fork) of the original Dreamwidth code so that everybody knows the two are connected.

Dreamwidth is divided into two parts: an open-source part called 'dw-free', and a private part called 'dw-nonfree'. The private part is composed of elements which are specific to dreamwidth.org and can't be used on other sites (e.g. the logo) and external elements Dreamwidth is allowed to use on its own site but can't redistribute to other sites.

- To fork the free part go to https://github.com/dreamwidth/dw-free and click on Fork on the upper right corner.

- To fork the nonfree part go to to https://github.com/dreamwidth/dw-nonfree and do the same.

  1. Get a Dreamhack

Apply for a Dreamhack by [filling this form](http://hack.dreamwidth.net/apply.shtml). You can pick anything as your username. The email address you choose is used to send you important info and alerts.
  N.B. Some users like having a separate address for their dev work but it's entirely up to you!

Once you're done, you should get an email with your login username and a password. Don't lose it.

  1. Install PuTTY

- Download it at <http://www.chiark.greenend.org.uk/~sgtatham/putty/download.html> and install it.

- Run PuTTY. In the configuration window, enter "ssh-hack.dreamwidth.net" for the host name. Go to Connection/Data and enter the username/login given to you in the welcome e-mail. It should be something like dh-username.

- Click on Open. If you get a pop-up message about a key, click Yes.

- Enter the password given to you in the welcome email when asked. Note that characters aren't displayed and the cursor doesn't move. It's normal.

- Change your password by typing:
<syntaxhighlight lang="bash">passwd</syntaxhighlight>

- Your default Dreamhack account is called 'system'. Set its password with this command:

<syntaxhighlight lang="bash">$LJHOME/bin/upgrading/make_system.pl</syntaxhighlight>

  1. Install WinSCP

- Install it at <http://winscp.net/eng/download.php>. During the installation, you may be asked about the mode you prefer: Commander and Explorer. Commander works like an FTP client: a partitioned window with your computer files on one side and the Dreamhack files on the other. Explorer works like Windows Explorer and only displays your Dreamhack files. Either mode is fine. Pick what you're most used to.

- Use "ssh-hack.dreamwidth.net" for the host name. Enter your username and the password you typed when you did `passwd` on PuTTY. Click on Save then on Login.

  1. Get a good text editor

While you can use Notepad, I recommend [Notepad++](http://notepad-plus-plus.org/download/) instead. It's free, simple and will make editing much easier.

1. Set things up

  1. Further configuration steps

These are not mandatory but will certainly make your life easier.

    1. Change some git settings

In PuTTY, I suggest going through [all the steps mentioned in this section](Git_settings#Recommended_settings).

    1. Give special abilities to your system account

- Log in to your Dreamhack (http://www.USERNAME.hack.dreamwidth.net/) using system and your password for this account.

- Go to <http://www.USERNAME.hack.dreamwidth.net/admin/priv/>(http://www.USERNAME.hack.dreamwidth.net/admin/priv/). Click on 'payments' type 'system' in the User field then click on 'Make Changes'. The system account now has the ability (called 'privilege' or 'priv') to give paid time to any account.

- Go to <http://www.USERNAME.hack.dreamwidth.net/admin/pay>(http://www.USERNAME.hack.dreamwidth.net/admin/pay). Type 'system' in the Edit user field and click on Go. Make your account a seed one.

    1. Get rid of invite codes

- In WinSCP, go to `/dw/ext/local/etc/`, and double-click on `config.pl`. Find `$USE_ACCT_CODES = 1;` and change 1 to `0`. Save your file.

- If you're concerned about spam, you may want to create a promo code instead. Go to http://www.USERNAME.hack.dreamwidth.net/admin/invites/promo?state=active and click on 'Create New'. Enter a code name and a number (you can edit the number later if you're about to run out of invites).

    1. Customize PuTTY and Notepad++

See these articles for details: [ PuTTY](SSH_Client:_PuTTY), [ Notepad++](Editor:_Notepad_plus_plus ).

1. Update your code

<strong>--> in PuTTY</strong>

Code is committed by developers all the time. You must always update your repositories before you do anything else.

- Go to [ this article](Dev_Maintenance#dwu_-_Updating_the_repos ) and follow the instructions given there.

- Make sure to check for updates as the script occasionally changes.

  N.B. To create a new file open WinSCP, right click into the correct folder (`/bin` here) then click on New/File.

1. Make changes to your Dreamhack

  1. Find and claim issues

<strong>--> on github.com</strong>

Issues are listed at https://github.com/dreamwidth/dw-free/issues and https://github.com/dreamwidth/dw-nonfree/issues. You can use the search bar at the top to browse labels.
Once you've found something you like comment on the issue to 'claim' it.

  1. Create a branch stemming from develop

Important: in PuTTY, you can get explanations about bash commands using `help COMMAND` (e.g. `help cd`) and any git commands using `git COMMAND -h` (e.g `git pull -h`).

<strong>--> in PuTTY</strong>

- Pick the correct repository:
  - if you want to work in dw-free you need to be in `~/dw$`. If you're not type `cd $LJHOME`.
  - if you want to work in dw-nonfree you need to be in `~/dw/ext/dw-nonfree$`. If you're not type `cd $LJHOME/ext/dw-nonfree`

- Then make sure you're in the develop branch using the `checkout` command:

<syntaxhighlight lang="bash">git checkout develop</syntaxhighlight>

- Now you can create a new branch specifically dedicated to the issue you want to work on:

<syntaxhighlight lang="bash">git branch BRANCH_NAME</syntaxhighlight>

  N.B. Use the issue number and a short description as your branch name: `bug #xxx/short-description`

- Switch to your new branch:

<syntaxhighlight lang="bash">git checkout BRANCH_NAME</syntaxhighlight>

- And that's it. Now you can start coding!

  1. Work, work, work

<strong>--> in WinSCP and your text editor</strong>

- In WinSCP right click to edit the file you want to work on.

- Remember that the free part of the code is in `~/dw/*` while the non-free part is in `~/dw/ext/dw-nonfree/*`.

- Site pages are either [.bml](BML) or [.tt](TT) files. You can find them in `~dw/htdocs/` and `~dw/views/`. They may use .pm modules and widgets, found in `~dw/cgi-bin/LJ/` and `~dw/cgi-bin/DW/`.

- Text strings are in `~dw/htdocs/xxx.bml.text`, `~dw/views/xxx.tt.text`) or `~dw/bin/upgrading/en.dat`.

- For more specific searches, see [this article](Dev_Finding_Things) on how to use `rgrep` and `find`.

  1. Test your changes

<strong>--> on your Dreamhack</strong>

Go to your Dreamhack and test. Edit the files again in WinSCP if more changes are needed. Go through these steps again to test your new changes.

  N.B. In some rare instances, your changes won't go live instantly on your hack and you may need to [update your database first](Dev_Maintenance#Update_your_database).

  1. Mark your changes as ready to be committed

<strong>--> in PuTTY</strong>

Before being committed, work is moved to the index or staging area. Think of it as the "Ready? Steady?" before the "Go!". At this point nothing is definite and you can easily change things.

- To add the changes you've made on a specific file:

<syntaxhighlight lang="bash">git add FILE_NAME</syntaxhighlight>

- To add all files which have been edited or deleted at once:

<syntaxhighlight lang="bash">git add -u</syntaxhighlight>

- To add all files which have been added, deleted or edited at once:

<syntaxhighlight lang="bash">git add .</syntaxhighlight>

- If you realize you need to do some more work, edit the files again and use `add` when you're done. It's that simple.

  1. Commit your changes

<strong>--> in PuTTY</strong>

- If you think you're done with your work at this point you can commit your changes:

<syntaxhighlight lang="bash">git commit</syntaxhighlight>

- This will open the nano editor so you can type a commit message. Unfortunately, nano isn't very easy to type into (you can't use the number pad for instance) so I advise you to type your commit message in your text editor then paste it in nano (right click in PuTTY to paste).

- Here's an example of commit message:

`Bug #123. Short subject

Fixes #123.

Patch description

Description can go on several short lines.`

- Hit Ctrl+X, 'y' then Enter to save your message.

- If you you need to do some more work later you can update your commit:

<syntaxhighlight lang="bash">git commit --amend</syntaxhighlight>

  N.B. You can also do this if you need to edit your commit message.

- If you want to pace yourself or be easily able to go back to a certain point in your work you can do successive commits instead of one big final one.

1. Publish your code

  1. Push your code to your github.com repository

<strong>--> in PuTTY</strong>

You should only push your changes to your develop branch on github.com once you're happy with your patch as things are a bit harder to change at this point. Once you've finished your work use the `push` command and the branch name:

<syntaxhighlight lang="bash">git push origin BRANCH_NAME</syntaxhighlight>

  1. Request your code to be pulled into the original Dreamwidth repository

<strong>--> on github.com</strong>

Go to your profile page on GitHub. Select the Public Activity tab. Spot the line where it says you've created a new branch. Click on the branch name then on Compare and Pull Request. Once you've checked things over, click on Send Pull Request on the right side.
Finally, comment on the pull request to say it 'fixes #xxx' where #xxx is the issue number.

  N.B. If there's an unusual delay between the moment you pushed your branch and the moment it appears on GitHub, [check the status page](https://status.github.com/).

  1. What now?

<strong>--> on github.com</strong>

- You'll get a notification once your pull request has been merged into the original develop branch, and the issue will be closed if no more work is needed.

- On your profile your request will be marked as merged.

- That's it! You're done. Congratulations!

1. Help!

If something's wrong you can always ask for help at <dwcomm>dw_dev_training</dwcomm> or on the #dreamwidth-dev [IRC](:Category:IRC) channel.

1. Reading / References

To understand things better, I suggest reading [the GitHub Workflow guide from github.com](http://guides.github.com/overviews/flow/), relevant sections of [Git - The Simple Guide](http://rogerdudler.github.com/git-guide/index.html), watching part of <em>Git for Ages 4 and Up</em> ([Watch on YouTube](http://www.youtube.com/watch?v=1ffBJ4sVUb4) or [Download](http://mirror.internode.on.net/pub/linux.conf.au/2013/mp4/Git_For_Ages_4_And_Up.mp4)), and reading the first three chapters of [Pro Git](http://git-scm.com/book).

For lots of useful commands, see [Git How To](Git How To).

Other useful references:

- [Moving to GitHub](Moving_your_Dreamwidth_installation_to_use_Github)
- [Development Maintenance](Dev_Maintenance)
- [Bash commands](http://ss64.com/bash/)
- [Git: Getting Started](Git_Getting_Started)
- [Pro Git](http://git-scm.com/book)
- [Pro Git - Index of Commands](http://git-scm.com/book/commands)
- [Git Reference](http://git-scm.com/docs)