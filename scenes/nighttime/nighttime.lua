local se = engine

-- chardef consists of name,color when speaking,path to voice

local n = se:chardef("Narrator","gray","voice 3")
local l = se:chardef("Lola","magenta","voice 4")
local m = se:chardef("Moon","purple","voice 2")

-- itemdef consists of path to image,x,y,radius
-- this is the moon. since it's part of the background,
-- we give it an "empty" image

local moon = se:itemdef("moon", nil,75,75,100)
moon.spoken = false

local star = se:itemdef("star", nil,142 * 3,85 * 3,25)

se:scenedef({
    background = "backgrounds/backgroundNight.png",
    foreground = nil,
    music = "Under the Stars",
    width = 960,
    height = 720,
    playerX = 100,
    playerY = 520
})

-- basic dialogue looks like this
n:say(l.name .. " woke up. The night-time air was cold against her skin. The very last thing she could remember was the bedtime story told to her by her mother in the late hours of the night.")
n:say(l.name .. " couldn't shake the feeling that she had been taken from her bed by some terrible beast; whisked away from her family and brought into a nightmarish world of monsters and otherworldly sights.")
l:say("Brr! It's so cold!")

-- events can trigger dialogue like this
function moon.onclick()
    if not moon.spoken then
        moon.spoken = true
        n:say(l.name .. " noticed the full moon hanging overhead. She wondered aloud.")
        l:say("Did you bring me here, " .. m.name .. "?")
        n:say("To her great surprise, the moon spoke back.")
        m:say("Why yes, my dearest child. I did, indeed, bring you here.")
        n:say("The moon's voice was most sad, and " .. l.name .. " knew something was wrong.")
        l:say("Are you okay, " .. m.name .."? You sound very sad.")
        m:say("I need your help, dear child. Very soon the world will turn to chaos and I will become broken. When this happens, you must prevent my pieces from falling down upon the earth.")
        l:say("But, " .. m.name .. "! How can I stop your pieces from falling down? I am just a child!")
        m:say("My child, I know you can do this thing. It must be done. Good luck.")
        l:say("But, " .. m.name .. "!")
        n:say("The moon did not respond any more.")
        n:say("Just then, a great rumble echoed through the ground beneath " .. l.name .. "'s feet.")

        se:loadScene({ scene = "scenes/nighttime/evilnighttime.lua", withSFX = "rumble" })
    end
end

function star.onclick()
    l:say("That star is so much brighter than the other ones! It's so pretty!")
end