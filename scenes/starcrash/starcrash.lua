local se = engine

-- chardef consists of name,color when speaking,path to voice

local n = se:chardef("Narrator","gray","voice 3")
local l = se:chardef("Lola","magenta","voice 4")
local s = se:chardef("Star","yellow","voice 1")

local star = se:itemdef("bigStar", "items/bigStar.png",215*3,165*3,150)
local starCounter = 1

local rope = se:itemdef("rope", "items/rope.png",600*3,175*3,50)

local collider = se:coldef(215 * 3 - 200, 165 * 3 + 50, 450, 50)

se:scenedef({
    background = "backgrounds/backgroundStarCrash.png",
    foreground = nil,
    music = "Under the Broken Moon",
    width = 960 * 2,
    height = 720,
    playerX = 100,
    playerY = 520
})

function star.onclick()
    if starCounter == 1 then
        l:say("Can you help me please, Mr. Star? My friend, Moon, needs my help, but I don't know how to help them!")
        s:say("Yes, my friend. Moon sent me to help you to stop their pieces from falling down to the earth.")
        starCounter = starCounter + 1
    else
        l:say("How are you going to help me, Mr. Star? You appear to be stuck!")
        s:say("It seems I fell down too quickly and got stuck. Maybe there is something nearby that you can use to free me. That way, I can take you up to where Moon is and you can stop their pieces from falling.")
        l:say("Okay!")
    end
end

function star.oninteract(itemName)
    if itemName == "rope" then
        se:removeItem(itemName)
        l:say("Look, Mr. Star! I found a rope! I can pull you free with this!")
        s:say("Good job! Once you free me, hop on and I'll take you on the star road to where Moon's first piece is!")

        se:loadScene({
            scene = "scenes/starroad/starroad1.lua"
        })
    end
end

function rope.onclick()
    if rope.distanceToPlayer() < 100 then
        l:say("I can use this to help Mr. Star!")
        n:say(l.name .. " retrieved the rope.")

        se:getItem(rope)
    else
        l:say("There's a rope over there! I can use that to help Mr. Star!")
    end
end