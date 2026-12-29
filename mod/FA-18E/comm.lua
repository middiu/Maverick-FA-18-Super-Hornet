-- Radio command menu. Uses the stock DCS fighter radio pages.
-- Phase 07 replaces this with the ARC-210 / UFCD path.

local function _(text)
	return text
end

data.menu = {}

utils.verifyChunk(utils.loadfileIn("Scripts/UI/RadioCommandDialogPanel/Config/LockOnAirplane.lua", getfenv()))({
	fighter = true,
	radar = false,
	ECM = false,
	refueling = false,
})

utils.verifyChunk(utils.loadfileIn("Scripts/UI/RadioCommandDialogPanel/Config/Common/ATC.lua", getfenv()))(5, {[Airbase.Category.AIRDROME] = true})
utils.verifyChunk(utils.loadfileIn("Scripts/UI/RadioCommandDialogPanel/Config/Common/Ground Crew.lua", getfenv()))(8)
