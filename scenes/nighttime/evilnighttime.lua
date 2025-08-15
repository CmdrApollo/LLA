local se = engine

-- chardef consists of name,color when speaking,path to voice

local n = se:chardef("Narrator","gray","voice 3")
local l = se:chardef("Lola","magenta","voice 4")
local m = se:chardef("Moon","purple","voice 2")

local moon = se:itemdef("moon", nil,75,75,100)
moon.spoken = false

local star = se:itemdef("star", nil,142 * 3,85 * 3,25)

se:scenedef({
    background = "backgrounds/backgroundEvilNight.png",
    foreground = nil,
    music = "Under the Broken Moon",
    width = 960,
    height = 720,
    playerX = 100,
    playerY = 520
})

-- basic dialogue looks like this
l:say("Oh no! " .. m.name .. ", are you okay?")
n:say("But the moon did not respond.")

-- events can trigger dialogue like this
function moon.onclick()
    if not moon.spoken then
        moon.spoken = true
        n:say(l.name .. " looked up once more at the broken moon, holding back tears.")
        l:say("I hope they will be okay...")
        n:say("Only then did she remember what the moon had told her. She remembered it telling her, \"you must prevent my pieces from falling down upon the earth.\"")
        n:say("But " .. l.name .. " still didn't know how to prevent this most terrible fate. It felt like mere minutes prior she was listening to the bedtime story from her mother. She knew she had to try and stop the fragments of the moon from wrecking havoc upon the earth.")
        l:say("Okay, " .. m.name .. ". We've got this.")
    end
end

function star.onclick()
    n:say(l.name .. " noticed something in the dark-red sky. One of the ominous green stars was brighter than the others, and growing brighter by the second. Simultaneously, it was growing larger at a rapid rate. Only then did she realize what was happening.")
    l:say("It's going to crash!")
    n:say("She cried out as the gigantic star crashed down into the earth.")

    se:loadScene({
        scene = "scenes/starcrash/starcrash.lua",
        withSFX = "crash"
    })
end