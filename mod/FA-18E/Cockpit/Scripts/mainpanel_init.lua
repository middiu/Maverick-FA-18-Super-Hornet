-- Original F/A-18E cockpit. The Phase 03 shape is a Block II layout blockout, not a borrowed Hornet pit.

dofile(LockOn_Options.script_path .. "clickabledata.lua")

shape_name = "Cockpit_FA-18E"
is_EDM = true
new_model_format = true

ambient_light = {255, 255, 255}
ambient_color_day_texture = {72, 100, 160}
ambient_color_night_texture = {40, 60, 150}
ambient_color_from_devices = {50, 50, 40}
ambient_color_from_panels = {35, 25, 25}

dusk_border = 0.4
draw_pilot = false

day_texture_set_value = 0.0
night_texture_set_value = 0.1

external_model_canopy_arg = 38

Z_test = {
	near = 0.05,
	far = 4.0,
}

need_to_be_closed = true
