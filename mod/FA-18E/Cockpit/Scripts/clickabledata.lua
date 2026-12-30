-- class_type is defined in clickable_common.lua. Without it, mainpanel_init fails and DCS drops the cockpit.
dofile(LockOn_Options.common_script_path .. "clickable_common.lua")
dofile(LockOn_Options.script_path .. "command_defs.lua")
dofile(LockOn_Options.script_path .. "devices.lua")

cursor_mode = {
	CUMODE_CLICKABLE = 0,
	CUMODE_CLICKABLE_AND_CAMERA = 1,
	CUMODE_CAMERA = 2,
}
-- TF-51D starts in clickable-only mode. Clickable-and-camera left the mouse click reporting 1.375.
clickable_mode_initial_status = cursor_mode.CUMODE_CLICKABLE
use_pointer_name = true

elements = {}

-- Hover uses the connector box. A click uses the listed box sides.
-- Buttons keep every side. The working TF-51D two-position switch uses only the Z sides.
local click_sides = {
	BOX_SIDE_X_top,
	BOX_SIDE_X_bottom,
	BOX_SIDE_Y_top,
	BOX_SIDE_Y_bottom,
	BOX_SIDE_Z_top,
	BOX_SIDE_Z_bottom,
}

local function clickable(name, device, command, argument, hint)
	-- Match the TF-51D default_2_position_tumb fields. That switch moves on this DCS install.
	elements[name] = {
		class = { class_type.TUMB, class_type.TUMB },
		hint = hint,
		device = device,
		action = { command, command },
		arg = { argument, argument },
		arg_value = { 1, -1 },
		arg_lim = { { 0, 1 }, { 0, 1 } },
		updatable = true,
		use_OBB = true,
		side = { { BOX_SIDE_Z_bottom }, { BOX_SIDE_Z_top } },
	}
end

local function button(name, device, command, hint)
	elements[name] = {
		class = { class_type.BTN },
		hint = hint,
		device = device,
		action = { command },
		arg = { 0 },
		arg_value = { 0 },
		arg_lim = { { 0.0, 1.0 } },
		updatable = true,
		use_OBB = true,
		side = { click_sides },
	}
end

clickable("PNT_BATTERY", devices.ELECTRIC_SYSTEM, Keys.Battery, 101, "Battery")
clickable("PNT_APU", devices.ENGINE, Keys.APU, 102, "APU")
clickable("PNT_CRANK_L", devices.ENGINE, Keys.CrankLeft, 103, "Left engine crank")
clickable("PNT_CRANK_R", devices.ENGINE, Keys.CrankRight, 104, "Right engine crank")
clickable("PNT_GEAR", devices.GEAR, Keys.Gear, 105, "Landing gear")
clickable("PNT_FLAPS", devices.FLIGHT_CONTROLS, Keys.Flaps, 106, "Flaps")
clickable("PNT_HOOK", devices.GEAR, Keys.Hook, 107, "Arresting hook")
clickable("PNT_LAUNCH", devices.GEAR, Keys.LaunchBar, 108, "Launch bar")
clickable("PNT_CANOPY", devices.ELECTRIC_SYSTEM, Keys.Canopy, 109, "Canopy")
clickable("PNT_LIGHTS", devices.ELECTRIC_SYSTEM, Keys.Lights, 110, "Lights")

button("PNT_UFC_1", devices.UFCD, Keys.UFC1, "UFCD 1")
button("PNT_UFC_2", devices.UFCD, Keys.UFC2, "UFCD 2")
button("PNT_UFC_3", devices.UFCD, Keys.UFC3, "UFCD 3")
button("PNT_UFC_4", devices.UFCD, Keys.UFC4, "UFCD 4")
button("PNT_LDDI_1", devices.LDDI, Keys.LDDI1, "Left DDI")
button("PNT_RDDI_1", devices.RDDI, Keys.RDDI1, "Right DDI")
button("PNT_MPCD_1", devices.MPCD, Keys.MPCD1, "MPCD")
