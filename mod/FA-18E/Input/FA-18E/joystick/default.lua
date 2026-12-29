-- Minimal joystick axes so a HOTAS can fly the Phase 01 skeleton.
-- Full VelocityOne mapping is Phase 14.

local res = external_profile("Config/Input/Aircrafts/common_joystick_binding.lua")

join(res.axisCommands, {
	{action = iCommandPlanePitch, name = _("Pitch")},
	{action = iCommandPlaneRoll, name = _("Roll")},
	{action = iCommandPlaneRudder, name = _("Rudder")},
	{action = iCommandPlaneThrustCommon, name = _("Thrust")},
})

join(res.keyCommands, {
	{down = iCommandPlaneGear, name = _("Landing Gear Up/Down"), category = _("Systems")},
	{down = iCommandPlaneWheelBrakeOn, up = iCommandPlaneWheelBrakeOff, name = _("Wheel Brake")},
})

return res
