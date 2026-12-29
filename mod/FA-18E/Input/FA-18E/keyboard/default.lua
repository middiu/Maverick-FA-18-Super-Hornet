-- Phase 01 keyboard profile: pitch, roll, yaw, throttle, gear, plus brake so the jet can stop.

local res = external_profile("Config/Input/Aircrafts/common_keyboard_binding.lua")

join(res.keyCommands, {
	{combos = {{key = "Up"}}, down = iCommandPlaneUpStart, up = iCommandPlaneUpStop, name = _("Aircraft Pitch Down"), category = _("Flight Control")},
	{combos = {{key = "Down"}}, down = iCommandPlaneDownStart, up = iCommandPlaneDownStop, name = _("Aircraft Pitch Up"), category = _("Flight Control")},
	{combos = {{key = "Left"}}, down = iCommandPlaneLeftStart, up = iCommandPlaneLeftStop, name = _("Aircraft Bank Left"), category = _("Flight Control")},
	{combos = {{key = "Right"}}, down = iCommandPlaneRightStart, up = iCommandPlaneRightStop, name = _("Aircraft Bank Right"), category = _("Flight Control")},
	{combos = {{key = "Z"}}, down = iCommandPlaneLeftRudderStart, up = iCommandPlaneLeftRudderStop, name = _("Aircraft Rudder Left"), category = _("Flight Control")},
	{combos = {{key = "X"}}, down = iCommandPlaneRightRudderStart, up = iCommandPlaneRightRudderStop, name = _("Aircraft Rudder Right"), category = _("Flight Control")},

	{combos = {{key = "Num+"}}, pressed = iCommandThrottleIncrease, up = iCommandThrottleStop, name = _("Throttle Up"), category = _("Flight Control")},
	{combos = {{key = "Num-"}}, pressed = iCommandThrottleDecrease, up = iCommandThrottleStop, name = _("Throttle Down"), category = _("Flight Control")},
	{combos = {{key = "PageUp"}}, down = iCommandPlaneAUTIncreaseRegime, name = _("Throttle Step Up"), category = _("Flight Control")},
	{combos = {{key = "PageDown"}}, down = iCommandPlaneAUTDecreaseRegime, name = _("Throttle Step Down"), category = _("Flight Control")},

	{combos = {{key = "G"}}, down = iCommandPlaneGear, name = _("Landing Gear Up/Down"), category = _("Systems")},
	{combos = {{key = "W"}}, down = iCommandPlaneWheelBrakeOn, up = iCommandPlaneWheelBrakeOff, name = _("Wheel Brake On"), category = _("Systems")},
	{combos = {{key = "B"}}, down = iCommandPlaneAirBrake, name = _("Airbrake"), category = _("Systems")},
	{combos = {{key = "F"}}, down = iCommandPlaneFlaps, name = _("Flaps Up/Down"), category = _("Systems")},
})

return res
