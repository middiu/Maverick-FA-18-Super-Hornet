-- Phase 03 clickable device. It stores the switch and moves the draw argument.
-- Later phases replace this with the real electrical, engine, and gear logic.

dofile(LockOn_Options.script_path .. "command_defs.lua")

local dev = GetSelf()

local switches = {
	[Keys.Battery] = 200,
	[Keys.APU] = 201,
	[Keys.CrankLeft] = 202,
	[Keys.CrankRight] = 203,
	[Keys.Gear] = 204,
	[Keys.Flaps] = 205,
	[Keys.Hook] = 206,
	[Keys.LaunchBar] = 207,
	[Keys.Canopy] = 208,
	[Keys.Lights] = 209,
}

local state = {}

-- Temporary check: see whether DCS moves the battery switch when the cockpit argument is set.
local arg_test = get_param_handle("FA18E_ARG200_TEST")
local elapsed = 0
make_default_activity(0.2)

function post_initialize()
	for command, argument in pairs(switches) do
		state[command] = 0
		dev:listen_command(command)
		set_aircraft_draw_argument_value(argument, 0)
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
	set_aircraft_draw_argument_value(argument, state[command])
	-- Temporary check: the next DCS retest needs to know whether the click reached the device.
	print_message_to_user(string.format("FA-18E click command %d value %.3f cockpit arg %s", command, value, tostring(get_cockpit_draw_argument_value(argument))))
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
	panel:set_argument_value(200, 1)
	panel:set_argument_value(38, 1)
	local battery = panel:get_argument_value(200)
	local canopy = panel:get_argument_value(38)
	print_message_to_user(string.format("FA-18E set cockpit arg 200 to 1 read %.3f canopy %.3f", battery, canopy), 20)
end

need_to_be_closed = false
