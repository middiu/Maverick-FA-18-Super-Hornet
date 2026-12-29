-- Eleven Super Hornet stations. Positions follow the Phase 02 connectors.
-- DCS frame: +X nose, +Y up, +Z right.
-- Weapon CLSIDs are filled in Phase 10 from the player's DCS install.

local function empty_station(number, order, x, y, z)
	return {
		Number = number,
		Order = order,
		Type = 0,
		X = x,
		Y = y,
		Z = z,
		DisplayName = tostring(number),
		UseFullConnectorPosition = true,
		connector = "Pylon" .. tostring(number),
		-- me_loadout.lua iterates pylon.Launchers. An empty station still needs the clean entry.
		Launchers = {
			{ CLSID = " ", arg_value = 0 },
		},
	}
end

FA_18E_Pylons = {
	empty_station(1, 1, -1.55, -0.05, -6.76),
	empty_station(2, 2, -1.15, -0.28, -5.55),
	empty_station(3, 3, -0.85, -0.38, -4.15),
	empty_station(4, 4, -0.55, -0.48, -2.85),
	empty_station(5, 5, 0.15, -0.72, -1.15),
	empty_station(6, 6, -0.20, -0.85, 0.00),
	empty_station(7, 7, 0.15, -0.72, 1.15),
	empty_station(8, 8, -0.55, -0.48, 2.85),
	empty_station(9, 9, -0.85, -0.38, 4.15),
	empty_station(10, 10, -1.15, -0.28, 5.55),
	empty_station(11, 11, -1.55, -0.05, 6.76),
}
