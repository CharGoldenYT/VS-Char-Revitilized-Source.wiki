Basically, i wanted to be able to code multiple events into 1 reuseable event.

# <!--exclude--> Since [VS Char Revitalized vIndev-1](https://github.com/CharGoldenYT/VS-Char-Revitilized-Dev-Branch/commit/dddc44ec117147022dcd0e8e0d1253d6dd488731)

Song Triggers is a concept originally done in [Marios Madness](https://github.com/Dewott2501/Mario-Madness/blob/main/source/PlayState.hx#L9489) where, by tying hardcoded events to chart events you can use everything you already had access to in source, but can be set to only trigger on certain songs. i explained this badly im quite sure.

Accessed in lua (And HScript) scripts via

### `songNameToTrigger(songName)`

if in HScript: `songNameToTrigger(songName:String)`

`songName` Self explanatory, formatted to song data path

- This isn't neccassary to put in your scripts, but useful if you wanna make sure a song's triggers will actually trigger.


### `doTrigger(songTrigger, strumTime, value1, value2)`

if in HScript: `doTrigger(songTrigger:String, strumTime:Float, value1:Float, value2:Dynamic)`

`songTrigger`: Defaults to whatever the name is in Chart Editor <E.g. "Philly Nice" is "Triggers Philly Nice" and "triple-trouble" (Although in source it becomes "Triggers Triple Trouble") is "Triggers triple-trouble"> 

`strumTime` Unneeded except for triggerEvent() in source, which requires strumTime

`value1`: The trigger to look for

`value2`: If the trigger has arguments, specify here!

(WORKING ON THE ABILITY TO CHANGE THE NAME OF THE TRIGGERS!)


# Examples - doTrigger

# test ?

Example in lua:

```lua

function doTrigger(songTrigger, strumTime, value1, value2)
      if songTrigger == 'Triggers Dad Battle' then
             debugPrint('Dad Battle!')
      end
end
```

Example in Hscript:

```haxe

function doTrigger(songTrigger:String, strumTime:Float, value1:Float, value2:Dynamic) {
        if (songTrigger == 'Triggers Dad Battle') {
               debugPrint('Dad Battle!');
        }
}
```

# Examples - songNameToTrigger

Example in lua:


```lua

function songNameToTrigger(songName)
       if songName == 'dad-battle' then
              return 'Triggers Dad Battle'
       end
end
```

Example in Hscript:

```haxe

function songNameToTrigger(songName:String) {
       if (songName == 'dad-battle'){
              return 'Triggers Dad Battle';
       }
}
```