-- Cockpit startup. Phase 03 registers the clickable devices.
-- Later phases replace these creators with the real systems and keep the device ids.

dofile(LockOn_Options.script_path .. "devices.lua")

layoutGeometry = {}

MainPanel = {"ccMainPanel", LockOn_Options.script_path .. "mainpanel_init.lua", {}}

creators = {}
local clickable = LockOn_Options.script_path .. "Systems/clickable_device.lua"
creators[devices.ELECTRIC_SYSTEM] = {"avLuaDevice", clickable}
creators[devices.ENGINE] = {"avLuaDevice", clickable}
creators[devices.FLIGHT_CONTROLS] = {"avLuaDevice", clickable}
creators[devices.GEAR] = {"avLuaDevice", clickable}
creators[devices.UFCD] = {"avLuaDevice", clickable}
creators[devices.LDDI] = {"avLuaDevice", clickable}
creators[devices.RDDI] = {"avLuaDevice", clickable}
creators[devices.MPCD] = {"avLuaDevice", clickable}

indicators = {}

dofile(LockOn_Options.common_script_path .. "KNEEBOARD/declare_kneeboard_device.lua")
