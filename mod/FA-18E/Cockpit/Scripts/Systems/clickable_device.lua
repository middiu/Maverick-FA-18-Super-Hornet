-- Phase 03 clickable device. It stores the switch and moves the draw argument.
-- Later phases replace this with the real electrical, engine, and gear logic.

dofile(LockOn_Options.script_path .. "command_defs.lua")

local dev = GetSelf()

local switches = {
	[Keys.Battery] = 450,
	[Keys.APU] = 451,
	[Keys.CrankLeft] = 452,
	[Keys.CrankRight] = 453,
	[Keys.Gear] = 454,
	[Keys.Flaps] = 455,
	[Keys.Hook] = 456,
	[Keys.LaunchBar] = 457,
	[Keys.Canopy] = 458,
	[Keys.Lights] = 459,
}

local state = {}

-- Temporary check: see whether DCS moves the battery switch when the cockpit argument is set.
local arg_test = get_param_handle("FA18E_ARG450_TEST")
local elapsed = 0
make_default_activity(0.2)

function post_initialize()
	for command, argument in pairs(switches) do
		state[command] = 0
		dev:listen_command(command)
	end
	dev:listen_command(Keys.UFC1)
	dev:listen_command(Keys.UFC2)
	dev:listen_command(Keys.UFC3)
	dev:listen_command(Keys.UFC4)
	dev:listen_command(Keys.LDDI1)
	dev:listen_command(Keys.RDDI1)
	dev:listen_command(Keys.MPCD1)
	print_message_to_user("FA-18E device ready", 20)
end

function SetCommand(command, value)
	local argument = switches[command]
	if argument == nil then
		return
	end
	if value > 0.5 then
		state[command] = 1
	else
		state[command] = 0
	end
	local panel = GetDevice(0)
	if panel ~= nil then
		panel:set_argument_value(argument, state[command])
	end
	-- Temporary check: the next DCS retest needs to know whether the click reached the device.
	local cockpit_arg = "missing"
	if panel ~= nil then
		cockpit_arg = string.format("%.3f", panel:get_argument_value(argument))
	end
	print_message_to_user(string.format("FA-18E click command %d value %.3f cockpit arg %s", command, value, cockpit_arg))
end

function update()
	elapsed = elapsed + 0.2
	if elapsed < 8 or arg_test:get() > 0.5 then
		return
	end
	arg_test:set(1)
	local panel = GetDevice(0)
	if panel == nil then
		print_message_to_user("FA-18E main panel missing")
		return
	end
	panel:set_argument_value(450, 1)
	panel:set_argument_value(38, 1)
	local battery = panel:get_argument_value(450)
	local canopy = panel:get_argument_value(38)
	print_message_to_user(string.format("FA-18E set cockpit arg 450 to 1 read %.3f canopy %.3f", battery, canopy), 20)
end

need_to_be_closed = false
