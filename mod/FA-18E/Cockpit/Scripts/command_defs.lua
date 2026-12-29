-- Custom cockpit commands start at 10000. Phase 01 has no clickables yet.
-- Later phases add commands here and keep this start value.

start_command = 10000
local command_counter = start_command - 1

local function counter()
	command_counter = command_counter + 1
	return command_counter
end

device_commands = {}
