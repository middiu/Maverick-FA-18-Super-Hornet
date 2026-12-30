-- Phase 03 clickable device. The clickable element moves the cockpit argument.
-- Later phases replace this with the real electrical, engine, and gear logic.

dofile(LockOn_Options.script_path .. "command_defs.lua")

local dev = GetSelf()

function post_initialize()
	dev:listen_command(Keys.Battery)
	dev:listen_command(Keys.APU)
	dev:listen_command(Keys.CrankLeft)
	dev:listen_command(Keys.CrankRight)
	dev:listen_command(Keys.Gear)
	dev:listen_command(Keys.Flaps)
	dev:listen_command(Keys.Hook)
	dev:listen_command(Keys.LaunchBar)
	dev:listen_command(Keys.Canopy)
	dev:listen_command(Keys.Lights)
	dev:listen_command(Keys.UFC1)
	dev:listen_command(Keys.UFC2)
	dev:listen_command(Keys.UFC3)
	dev:listen_command(Keys.UFC4)
	dev:listen_command(Keys.LDDI1)
	dev:listen_command(Keys.RDDI1)
	dev:listen_command(Keys.MPCD1)
end

function SetCommand(command, value)
end

need_to_be_closed = false
