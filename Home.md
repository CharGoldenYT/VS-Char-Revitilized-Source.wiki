Those are the versions of my libraries, if you're struggling to get it to compile, you should try them out, as it's confirmed that they're functional on the experimental branch (VS Char 0.4-Revitilized Alpha 1):

[Haxe 4.2.5](https://haxe.org/download/version/4.2.5/)

`discord_rpc: git, to install, use: haxelib git discord_rpc https://github.com/Aidan63/linc_discord-rpc.git`

`flixel-addons: 3.0.2`

`flixel-tools: 1.5.1`

`flixel-ui: 2.5.0`

`flixel: 5.2.2`

`SScript: 6.1.80 (VERSION NOT AVAILABLE ANYMORE, USE 5.2.0 AND IGNORE THE HAXE 5.3.x WARNING, ITS FINE)`

`tjson: 1.4.0`

`hxCodec: the only thing different i think is that im using the haxelib repo's: 2.6.1`

`lime: 8.0.1`

`linc_luajit: git, to install, use: haxelib git linc_luajit https://github.com/superpowers04/linc_luajit.git`

`openfl: 9.2.1`

If you want to install a specific version of Haxe's default libraries (like Flixel for example), use haxelib set library version, here's an example:
`haxelib set flixel 5.2.2`
(only if you've already installed them, else, use something like
`haxelib install flixel 5.2.2`
)

anything that works in psych 0.7.1h also works here so yeah