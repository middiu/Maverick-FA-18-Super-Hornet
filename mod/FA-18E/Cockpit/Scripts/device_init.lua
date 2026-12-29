-- Phase 01 cockpit startup. No avionics devices yet.
-- Later phases add creators[devices.*] entries without changing this layout.

dofile(LockOn_Options.script_path .. "devices.lua")

layoutGeometry = {}

MainPanel = {"ccMainPanel", LockOn_Options.script_path .. "mainpanel_init.lua", {}}

creators = {}
indicators = {}

dofile(LockOn_Options.common_script_path .. "KNEEBOARD/declare_kneeboard_device.lua")
