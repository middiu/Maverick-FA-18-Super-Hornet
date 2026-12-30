-- DCS cockpit click commands start at 3000. The first usable click command is 3001.
-- On 196d7b4, command 3000 printed no click line. On d00ef20, command 3001 moved the battery switch.
start_command = 3000
local command_counter = start_command

local function counter()
	command_counter = command_counter + 1
	return command_counter
end

Keys = {
	Battery = counter(),
	APU = counter(),
	CrankLeft = counter(),
	CrankRight = counter(),
	Gear = counter(),
	Flaps = counter(),
	Hook = counter(),
	LaunchBar = counter(),
	Canopy = counter(),
	Lights = counter(),
	UFC1 = counter(),
	UFC2 = counter(),
	UFC3 = counter(),
	UFC4 = counter(),
	LDDI1 = counter(),
	RDDI1 = counter(),
	MPCD1 = counter(),
}

device_commands = Keys
