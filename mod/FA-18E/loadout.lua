-- Eleven Super Hornet stations, empty for the Phase 01 skeleton.
-- Station positions are temporary placeholders on the blockout model.
-- Phase 10 fills CLSIDs from the player's DCS install.

local function empty_station(number, order, x, y, z)
	return {
		Number = number,
		Order = order,
		Type = 0,
		X = x,
		Y = y,
		Z = z,
		DisplayName = tostring(number),
		UseFullConnectorPosition = false,
		connector = "Pylon" .. tostring(number),
	}
end

-- Left to right, stations 1 through 11. Coordinates are UNVERIFIED placeholders.
FA_18E_Pylons = {
	empty_station(1, 1, 0.4, -0.15, -6.70),
	empty_station(2, 2, -0.2, -0.35, -5.10),
	empty_station(3, 3, -0.4, -0.45, -3.70),
	empty_station(4, 4, -0.6, -0.50, -2.40),
	empty_station(5, 5, 0.2, -0.70, -1.15),
	empty_station(6, 6, -0.3, -0.85, 0.00),
	empty_station(7, 7, 0.2, -0.70, 1.15),
	empty_station(8, 8, -0.6, -0.50, 2.40),
	empty_station(9, 9, -0.4, -0.45, 3.70),
	empty_station(10, 10, -0.2, -0.35, 5.10),
	empty_station(11, 11, 0.4, -0.15, 6.70),
}
