-- Phase 03 clickable device. The clickable element moves the cockpit argument.
-- Later phases replace this with the real electrical, engine, and gear logic.

dofile(LockOn_Options.script_path .. "command_defs.lua")

local dev = GetSelf()
local update_time_step = 0.1
make_default_activity(update_time_step)

-- Temporary check: SetCommand can run before the clickable element finishes moving the argument.
local pending_command = nil
local pending_argument = nil
local pending_elapsed = 0

-- Temporary check: hold both gauges at 0, then set them so DCS can be checked for a drawn move.
local canopy_param = get_param_handle("FA18E_CANOPY_TEST")
local battery_param = get_param_handle("FA18E_BATTERY_TEST")
local gauge_elapsed = 0
local gauge_set = false
local gauge_reported = false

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
	if command == Keys.Battery or command == Keys.APU then
		pending_command = command
		pending_argument = argument
		pending_elapsed = 0
	end
end

local function drawn_arg(argument)
	if get_cockpit_draw_argument_value == nil then
		return "missing"
	end
	return string.format("%.3f", get_cockpit_draw_argument_value(argument))
end

function update()
	gauge_elapsed = gauge_elapsed + update_time_step
	if not gauge_set and gauge_elapsed >= 20.0 then
		canopy_param:set(1)
		battery_param:set(1)
		gauge_set = true
		print_message_to_user("FA-18E gauge set")
	elseif gauge_set and not gauge_reported and gauge_elapsed >= 21.0 then
		gauge_reported = true
		print_message_to_user(string.format("FA-18E gauge drawn canopy %s battery %s", drawn_arg(38), drawn_arg(101)))
	end
	if pending_argument == nil then
		return
	end
	pending_elapsed = pending_elapsed + update_time_step
	if pending_elapsed < 1.0 then
		return
	end
	local drawn = "missing"
	if get_cockpit_draw_argument_value ~= nil then
		drawn = string.format("%.3f", get_cockpit_draw_argument_value(pending_argument))
	end
	print_message_to_user(string.format("FA-18E delayed command %d drawn arg %s", pending_command, drawn))
	pending_argument = nil
	pending_command = nil
end

need_to_be_closed = false
