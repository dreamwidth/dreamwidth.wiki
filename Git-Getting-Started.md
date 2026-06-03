Dreamwidth uses Git for source code control, with the code being hosted on GitHub. 

## Learning Git: Resources
- *Git for Ages 4 and Up*: aka "The Tinker Toy Demonstration".  Probably one of the best ways to learn how Git works "under the hood". Many of the things Git does make much more sense once you know a little about what's happening behind the scenes.
  - LCA 2013: [Talk page with resources](https://lca2013.linux.org.au/wiki/Tutorials/Git_For_Ages_4_And_Up) [youtube video](http://www.youtube.com/watch?v=1ffBJ4sVUb4) [mp4 video download](http://mirror.internode.on.net/pub/linux.conf.au/2013/mp4/Git_For_Ages_4_And_Up.mp4)
- [Introduction to Git - video](http://vimeo.com/35778382)
- [Introduction to Git - slides](http://www.slideshare.net/RandalSchwartz/introduction-to-git-11451326)
- [Pro Git](http://git-scm.com/book) by Scott Chacon, available free of charge in many formats
- [OpenHatch's Intro to Git training mission](http://openhatch.org/missions/git)
- [Git for the nervous developer](http://beust.com/weblog/2010/04/06/git-for-the-nervous-developer/)
- [Why Git is better](http://thkoch2001.github.com/whygitisbetter/)
- [Github help documentation](https://help.github.com/)
- [Graphical web-based in-browser introduction to git branching](http://pcottle.github.io/learnGitBranching/)

If you'd like some *serious* extra-credit reading, have a look at [the Git documentation!](http://git.wiki.kernel.org/index.php/GitDocumentation)

## Installing Git
First of all, if you have a [Dreamhack](Dreamhacks), you skip this step -- Git is already installed for you. =)

If you want to develop on your own computer, there are a number of different ways to get hold of Git. 

**Linux/BSD/Other Unixen **
> The preferred way to install Git is through your distribution's package manager.  For Debian, Ubuntu, and other Debian-based dists: `apt-get install git`.
**Mac OS X **
> You can install Git with one of the OS X add-on package managers, like [homebrew](http://mxcl.github.io/homebrew/).  
> You can grab an installer package from [the main Git site](http://git-scm.com/downloads).
> Github [has a customized client of their own](https://help.github.com/articles/set-up-git), which includes Git. 
**Windows**
> You can grab an installer package from [the main Git site](http://git-scm.com/downloads).
> Github [has a customized client of their own](https://help.github.com/articles/set-up-git), which includes Git. 
**Building Git from Source**
> Finally, if you have a system where none of the above options will work for you -- for instance, a Mac running OS X Tiger (10.4.11) or earlier -- you can download the Git source code and build it yourself!  Compiling Git is actually fairly straightforward, at least compared to some open source packages.  Feel free to ask for help in the `#dreamwidth-dev` [IRC](IRC) channel if you need to go down this road -- [shadowspar](https://shadowspar.dreamwidth.org/) has been there before. 

## Using Git for Dreamwidth Development
- [Moving your Dreamwidth installation to use Github](Moving-your-Dreamwidth-installation-to-use-Github) -- If you're ready to start transitioning your dev environment
- [sample workflow](Dev-Getting-Started#finding-something-to-work-on)
- [Git How To](Git-How-To)
