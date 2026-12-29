-- F/A-18E Block II aircraft definition.
-- Mass, wing, and thrust planning values come from docs/04-AIRCRAFT-SPECIFICATION.md.
-- SFM_Data is a temporary Gate A flight model so the jet can load and move.
-- Gate B replaces this SFM with the EFM DLL. Do not treat these coefficients as the production FM.

dofile(current_mod_path .. "/loadout.lua")
dofile(current_mod_path .. "/weapons.lua")

-- Public planning values.
local M_EMPTY = 14552 -- kg
local M_FUEL = 6668 -- kg, F/A-18E internal
local M_MAX = 29937 -- kg
local WING_AREA = 46.5 -- m^2
local WING_SPAN = 13.62 -- m
local LENGTH = 18.31 -- m
local HEIGHT = 4.88 -- m

-- Navy fact file / Wikipedia class: 22,000 lbf afterburner each.
-- Dry thrust stays at the specification value of 13,000 lbf. Boeing's 17,000 lbf figure is unresolved.
local LBF_TO_N = 4.4482216153
local THRUST_DRY_N = 2 * 13000 * LBF_TO_N
local THRUST_AB_N = 2 * 22000 * LBF_TO_N

-- Temporary inertia from empty mass and the public span/length. Not a measured inertia.
local inertia_roll = M_EMPTY * (WING_SPAN / 4) * (WING_SPAN / 4)
local inertia_pitch = M_EMPTY * (LENGTH / 4) * (LENGTH / 4)
local inertia_yaw = inertia_pitch

FA_18E = {
	Name = "FA-18E",
	DisplayName = _("F/A-18E"),
	Cannon = "yes",
	HumanCockpit = true,
	HumanCockpitPath = current_mod_path .. "/Cockpit/",
	Shape = "FA-18E",
	Rate = 50,
	WorldID = WSTYPE_PLACEHOLDER,

	shape_table_data = {
		{
			file = "FA-18E",
			life = 18,
			vis = 3,
			desrt = "FA-18E-crush",
			fire = {300, 2},
			username = "FA-18E",
			index = WSTYPE_PLACEHOLDER,
			classname = "lLandPlane",
			positioning = "BYNORMAL",
		},
		{
			name = "FA-18E-crush",
			file = "FA-18E-crush",
			fire = {240, 2},
		},
	},

	net_animation = {
		0, -- nose gear
		1, -- nose gear compression
		2, -- nose wheel steering
		3, -- right main gear
		4, -- right main compression
		5, -- left main gear
		6, -- left main compression
		9, -- right flap
		10, -- left flap
		11, -- right aileron
		12, -- left aileron
		15, -- right stabilator
		16, -- left stabilator
		17, -- right rudder
		18, -- left rudder
		21, -- speed brake
		25, -- hook
		38, -- canopy
		8, -- wing fold
		13, -- right leading-edge flap
		14, -- left leading-edge flap
		28, -- right afterburner
		29, -- left afterburner
		39, -- refueling probe
		85, -- launch bar
		89, -- right nozzle
		90, -- left nozzle
		120, -- right LEX spoiler
		123, -- left LEX spoiler
	},

	mapclasskey = "P0091000024",
	attribute = {wsType_Air, wsType_Airplane, wsType_Fighter, wsType_Battleplane, "Battleplanes", "Refuelable", "Datalink", "Link16"},
	Categories = {"{78EFB7A2-FD52-4b57-A6A6-3BF0E1D6555F}", "Interceptor"},
	Countries = {"USA", "Australia"},

	M_empty = M_EMPTY,
	M_nominal = M_EMPTY + M_FUEL * 0.5,
	M_max = M_MAX,
	M_fuel_max = M_FUEL,
	-- Temporary equal split of the public 6,668 kg internal fuel. Tank geometry is not a public breakdown.
	M_fuel_per_tank = {M_FUEL / 2, M_FUEL / 2},
	defFuelRatio = 1.0, -- mission editor default: full internal fuel
	H_max = 15240, -- m, 50,000 ft planning ceiling
	average_fuel_consumption = 0.35, -- temporary AI estimate, kg/s class; not a measured TSFC
	CAS_min = 60,
	V_opt = 230, -- m/s, temporary AI cruise
	V_take_off = 75, -- m/s, temporary
	V_land = 70, -- m/s, temporary
	V_max_sea_level = 360, -- m/s, about Mach 1.06 planning gate
	V_max_h = 530, -- m/s, temporary high-altitude AI limit
	Vy_max = 228, -- m/s, about 44,900 ft/min planning climb, temporary for AI
	Mach_max = 1.8, -- planning gate; Boeing marketing lists Mach 1.6
	Ny_min = -3.0,
	Ny_max = 7.5,
	Ny_max_e = 7.5,
	AOA_take_off = 0.16,
	bank_angle_max = 60,

	has_afteburner = true,
	has_speedbrake = true,
	has_differential_stabilizer = true,
	tand_gear_max = 0.577,
	wheel_steering_angle_max = math.rad(30),

	-- Gear stations match the Phase 02 model axles. Still unverified against a flight test.
	main_gear_pos = {-0.85, -1.82, 1.70},
	nose_gear_pos = {5.40, -1.92, 0.0},
	nose_gear_amortizer_direct_stroke = 0.0,
	nose_gear_amortizer_reversal_stroke = -0.25,
	nose_gear_amortizer_normal_weight_stroke = -0.10,
	main_gear_amortizer_direct_stroke = 0.0,
	main_gear_amortizer_reversal_stroke = -0.30,
	main_gear_amortizer_normal_weight_stroke = -0.12,
	nose_gear_wheel_diameter = 0.56, -- UNVERIFIED placeholder
	main_gear_wheel_diameter = 0.76, -- UNVERIFIED placeholder

	wing_area = WING_AREA,
	wing_span = WING_SPAN,
	wing_chord = WING_AREA / WING_SPAN,
	wing_type = 2, -- foldable wing; fold animation arrives in Phase 02
	thrust_sum_max = THRUST_DRY_N / 9.80665, -- kgf, DCS aircraft-table convention
	thrust_sum_ab = THRUST_AB_N / 9.80665,
	length = LENGTH,
	height = HEIGHT,
	flaps_maneuver = 0.5,
	range = 2000, -- km, temporary AI figure
	RCS = 5.0, -- temporary, not a measured RCS
	IR_emission_coeff = 0.8,
	IR_emission_coeff_ab = 1.6,
	wing_tip_pos = {-1.55, 0.12, WING_SPAN / 2},
	engines_count = 2,
	engines_nozzles = {
		[1] = {
			pos = {-8.95, 0.10, -0.52},
			elevation = 0,
			diameter = 0.85,
			exhaust_length_ab = 4.5,
			exhaust_length_ab_K = 0.76,
			smokiness_level = 0.05,
			engine_number = 1,
		},
		[2] = {
			pos = {-8.95, 0.10, 0.52},
			elevation = 0,
			diameter = 0.85,
			exhaust_length_ab = 4.5,
			exhaust_length_ab_K = 0.76,
			smokiness_level = 0.05,
			engine_number = 2,
		},
	},

	crew_size = 1,
	crew_members = {
		[1] = {
			ejection_seat_name = 17,
			drop_canopy_name = 0,
			pos = {6.15, 1.05, 0.0},
			canopy_pos = {6.4, 1.2, 0.0},
			pilot_name = "pilot_f15",
			can_be_playable = true,
			role = "pilot",
			role_display_name = _("Pilot"),
		},
	},

	fires_pos = {
		[1] = {-7.6, 0.2, -0.55},
		[2] = {-7.6, 0.2, 0.55},
		[3] = {-0.4, 0.1, -3.2},
		[4] = {-0.4, 0.1, 3.2},
		[5] = {2.0, 0.2, 0.0},
	},

	CanopyGeometry = {
		azimuth = {-160.0, 160.0},
		elevation = {-40.0, 90.0},
	},

	-- Radar and RWR names are added in later phases, after the stock sensor inventory.
	Sensors = {
	},

	HumanRadio = {
		frequency = 305.0,
		editable = true,
		minFrequency = 225.0,
		maxFrequency = 399.975,
		modulation = MODULATION_AM,
	},

	panelRadio = {
		[1] = {
			name = _("COMM 1"),
			range = {
				{min = 225.0, max = 399.975},
			},
			channels = {
				[1] = {name = _("Channel 1"), default = 305.0, modulation = _("AM"), connect = true},
			},
		},
	},

	Pylons = FA_18E_Pylons,

	-- Cell indices follow Scripts\Aircrafts\_Common\Damage.lua.
	-- Collision shell names in the EDM must match these cells.
	Damage = {
		[35] = {critical_damage = 8}, -- WING_L_IN
		[36] = {critical_damage = 8}, -- WING_R_IN
		[56] = {critical_damage = 6}, -- TAIL_LEFT_SIDE
		[57] = {critical_damage = 6}, -- TAIL_RIGHT_SIDE
		[82] = {critical_damage = 10}, -- FUSELAGE_BOTTOM
	},

	Tasks = {
		aircraft_task(CAP),
		aircraft_task(Intercept),
		aircraft_task(Escort),
		aircraft_task(FighterSweep),
		aircraft_task(CAS),
		aircraft_task(GroundAttack),
		aircraft_task(PinpointStrike),
		aircraft_task(RunwayAttack),
		aircraft_task(AntishipStrike),
	},
	DefaultTask = aircraft_task(CAP),

	SFM_Data = {
		-- Temporary aerodynamics for Gate A bring-up. Not the production flight model.
		aerodynamics = {
			Cy0 = 0.0,
			Mzalfa = 4.6,
			Mzalfadt = 0.8,
			kjx = 2.4,
			kjz = 0.00125,
			Czbe = -0.014,
			cx_gear = 0.027,
			cx_flap = 0.05,
			cy_flap = 0.30,
			cx_brk = 0.06,
			table_data = {
				-- M, Cx0, Cya, B, B4, Omxmax, Aldop, Cymax
				{0.0, 0.021, 0.085, 0.106, 0.12, 1.2, 28.0, 1.55},
				{0.2, 0.021, 0.086, 0.106, 0.12, 2.0, 26.0, 1.55},
				{0.4, 0.021, 0.088, 0.106, 0.12, 2.6, 24.0, 1.50},
				{0.6, 0.022, 0.090, 0.110, 0.13, 3.0, 22.0, 1.45},
				{0.8, 0.024, 0.092, 0.120, 0.14, 3.2, 20.0, 1.40},
				{0.9, 0.028, 0.090, 0.140, 0.16, 3.0, 18.0, 1.30},
				{1.0, 0.040, 0.082, 0.180, 0.18, 2.6, 16.0, 1.15},
				{1.2, 0.038, 0.074, 0.190, 0.20, 2.2, 14.0, 1.00},
				{1.4, 0.036, 0.066, 0.200, 0.22, 1.8, 12.0, 0.90},
				{1.6, 0.034, 0.058, 0.210, 0.24, 1.5, 11.0, 0.80},
				{1.8, 0.033, 0.052, 0.220, 0.26, 1.2, 10.0, 0.72},
				{2.0, 0.032, 0.046, 0.230, 0.28, 1.0, 9.0, 0.64},
			},
		},
		engine = {
			Nmg = 67.5,
			MinRUD = 0,
			MaxRUD = 1,
			MaksRUD = 0.85,
			ForsRUD = 0.91,
			typeng = 1, -- E_TURBOJET_AB. Public SFM notes say turbofan type 4 is unused.
			hMaxEng = 19.5,
			dcx_eng = 0.0114,
			cemax = 1.24,
			cefor = 2.56,
			dpdh_m = 2800,
			dpdh_f = 4200,
			table_data = {
				-- M, Pmax (N, both engines, military), Pfor (N, both engines, afterburner)
				-- Sea-level planning thrust. Mach lapse is temporary and untuned.
				{0.0, THRUST_DRY_N, THRUST_AB_N},
				{0.2, THRUST_DRY_N * 0.98, THRUST_AB_N * 1.02},
				{0.4, THRUST_DRY_N * 0.97, THRUST_AB_N * 1.06},
				{0.6, THRUST_DRY_N * 0.98, THRUST_AB_N * 1.12},
				{0.8, THRUST_DRY_N * 1.02, THRUST_AB_N * 1.20},
				{0.9, THRUST_DRY_N * 1.05, THRUST_AB_N * 1.24},
				{1.0, THRUST_DRY_N * 1.08, THRUST_AB_N * 1.28},
				{1.2, THRUST_DRY_N * 1.04, THRUST_AB_N * 1.26},
				{1.4, THRUST_DRY_N * 0.98, THRUST_AB_N * 1.20},
				{1.6, THRUST_DRY_N * 0.92, THRUST_AB_N * 1.12},
				{1.8, THRUST_DRY_N * 0.86, THRUST_AB_N * 1.04},
				{2.0, THRUST_DRY_N * 0.70, THRUST_AB_N * 0.90},
			},
		},
	},

	-- Used if a later FM path reads inertia from the aircraft table.
	moment_of_inertia = {inertia_roll, inertia_yaw, inertia_pitch},
	center_of_mass = {0.0, 0.0, 0.0},
}

add_aircraft(FA_18E)
