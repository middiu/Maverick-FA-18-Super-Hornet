-- Phase 03 clickable device. The clickable element moves the cockpit argument.
-- Later phases replace this with the real electrical, engine, and gear logic.

dofile(LockOn_Options.script_path .. "command_defs.lua")

local dev = GetSelf()

local switches = {
	Keys.Battery,
	Keys.APU,
	Keys.CrankLeft,
	Keys.CrankRight,
	Keys.Gear,
	Keys.Flaps,
	Keys.Hook,
	Keys.LaunchBar,
	Keys.Canopy,
	Keys.Lights,
}

local arguments = {
	[Keys.Battery] = 101,
	[Keys.APU] = 102,
	[Keys.CrankLeft] = 103,
	[Keys.CrankRight] = 104,
	[Keys.Gear] = 105,
	[Keys.Flaps] = 106,
	[Keys.Hook] = 107,
	[Keys.LaunchBar] = 108,
	[Keys.Canopy] = 109,
	[Keys.Lights] = 110,
}

function post_initialize()
	for _, command in ipairs(switches) do
		dev:listen_command(command)
	end
	dev:listen_command(Keys.UFC1)
	dev:listen_command(Keys.UFC2)
	dev:listen_command(Keys.UFC3)
	dev:listen_command(Keys.UFC4)
	dev:listen_command(Keys.LDDI1)
	dev:listen_command(Keys.RDDI1)
	dev:listen_command(Keys.MPCD1)
	-- Temporary check: the next DCS retest needs to know the device started.
	print_message_to_user("FA-18E device ready", 20)
end

function SetCommand(command, value)
	local argument = arguments[command]
	if argument == nil then
		return
	end
	-- Temporary check: read the drawn cockpit argument after the clickable element moves it.
	local drawn = "missing"
	if get_cockpit_draw_argument_value ~= nil then
		drawn = string.format("%.3f", get_cockpit_draw_argument_value(argument))
	end
	print_message_to_user(string.format("FA-18E click command %d value %.3f drawn arg %s", command, value, drawn))
end

need_to_be_closed = false
