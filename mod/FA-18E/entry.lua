-- F/A-18E plugin entry. Standalone Saved Games module.
-- Temporary flight model: DCS SFM via SFM_Data in FA-18E.lua. Replaced by the EFM in Gate B.

local self_ID = "FA-18E"

declare_plugin(self_ID, {
	dirName = current_mod_path,
	displayName = _("F/A-18E Super Hornet"),
	shortName = "FA-18E",
	fileMenuName = _("F/A-18E"),
	state = "installed",
	developerName = "Maverick F/A-18E community project",
	info = _("Unofficial community F/A-18E Block II module. Phase 01 flyable skeleton with a temporary SFM."),
	version = "0.1.0",

	InputProfiles = {
		["FA-18E"] = current_mod_path .. "/Input/FA-18E",
	},

	Skins = {
		{
			name = "FA-18E",
			dir = "Theme",
		},
	},

	Missions = {
		{
			name = _("F/A-18E"),
			dir = "Missions",
			CLSID = "{FA-18E missions}",
		},
	},

	LogBook = {
		{
			name = _("F/A-18E"),
			type = "FA-18E",
		},
	},

	Options = {
		{
			name = _("F/A-18E"),
			nameId = "FA-18E",
			dir = "Options",
			CLSID = "{7C3E9A12-4B6F-4D21-9E55-FA18E0000001}",
		},
	},
})

mount_vfs_model_path(current_mod_path .. "/Shapes")
mount_vfs_model_path(current_mod_path .. "/Cockpit/Shapes")
mount_vfs_texture_path(current_mod_path .. "/Textures")
mount_vfs_texture_path(current_mod_path .. "/Cockpit/Textures")
mount_vfs_liveries_path(current_mod_path .. "/Liveries")
mount_vfs_sound_path(current_mod_path .. "/Sounds")

dofile(current_mod_path .. "/FA-18E.lua")
dofile(current_mod_path .. "/Views.lua")
make_view_settings("FA-18E", ViewSettings, SnapViews)

-- Classic SFM: the aircraft table carries SFM_Data. No EFM DLL and no FC3 donor cockpit.
FA_18E[1] = self_ID
make_flyable("FA-18E", current_mod_path .. "/Cockpit/Scripts/", FA_18E, current_mod_path .. "/comm.lua")

plugin_done()
