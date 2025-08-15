local se = engine

-- chardef consists of name,color when speaking,path to voice

local n = se:chardef("Narrator","gray","voice 3")
local l = se:chardef("Lola","magenta","voice 4")
local s = se:chardef("Star","yellow","voice 1")

se:scenedef({
    background = "backgrounds/backgroundStarRoad.png",
    foreground = nil,
    music = "Star Road",
    width = 960,
    height = 720,
    playerX = 120 * 3,
    playerY = 160 * 3,
})

n:say("Mr. Star carried " .. l.name .. " upon his back to a place known as star road. It was a place where the stars could travel freely. Mr. Star, being a good friend of Moon, used it often to visit them.")
n:say("As they ascended, " .. l.name .. " grew worried.")
l:say("We're so high up, Mr. Star!")
n:say("Mr. Star comforted her.")
s:say("Not to worry, little one. You are safe with me. I promised Moon that I would help you.")

se:loadScene({ scene = "scenes/world1/world1-scene1.lua", withSFX = "twinkle" })