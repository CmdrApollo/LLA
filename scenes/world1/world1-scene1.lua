local se = engine

-- chardef consists of name,color when speaking,path to voice

local n = se:chardef("Narrator","gray","voice 3")
local l = se:chardef("Lola","magenta","voice 4")
local m = se:chardef("Moon Piece","salmon","voice 2")

-- itemdef consists of path to image,x,y,radius
-- this is the moon. since it's part of the background,
-- we give it an "empty" image

local moon = se:itemdef("moon piece","items/moonPiece1.png",960,240,50)
moon.spoken = false

se:scenedef({
    background = "backgrounds/backgroundWorld1.png",
    foreground = nil,
    music = "Under the Stars",
    width = 960 * 2,
    height = 720,
    playerX = 100,
    playerY = 520
})
