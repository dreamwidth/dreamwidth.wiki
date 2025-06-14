See [this post](http://dw-dev.dreamwidth.org/10769.html) for original details.

Will need this package:

 apt-get install dh-make-perl

Then:

 # perl -MCPAN -e shell
 > look Net::OpenID::Consumer
 # dh-make-perl --build
 # mv ../*.deb /root
 # exit
 > look Net::OpenID::Server
 # dh-make-perl --build
 # mv ../*.deb /root
 # exit
 > exit
 # cd /root
 # dpkg -i libnet-openid-*.deb