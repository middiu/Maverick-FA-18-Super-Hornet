-- Cockpit eye point and external views.
-- CockpitLocalPoint is in the external-model frame: +X nose, +Y up, +Z right.
-- The cockpit model origin is the eye. DCS places that origin at CockpitLocalPoint.
-- EyePoint is the offset from that origin. The fuselage sill under the canopy is about 0.72 m.

ViewSettings = {
	Cockpit = {
		[1] = {
			CockpitLocalPoint = {6.15, 1.05, 0.0},
			CameraViewAngleLimits = {20.0, 140.0},
			CameraAngleRestriction = {false, 90.0, 0.5},
			CameraAngleLimits = {200.0, -90.0, 90.0},
			EyePoint = {0.0, 0.0, 0.0},
			ShoulderSize = 0.25,
			Allow360rotation = false,
			limits_6DOF = {
				x = {-0.05, 0.45},
				y = {-0.25, 0.10},
				z = {-0.22, 0.22},
				roll = 90.0,
			},
		},
	},
	Chase = {
		LocalPoint = {-18.0, 4.0, 6.0},
		AnglesDefault = {0.0, 0.0},
	},
	Arcade = {
		LocalPoint = {-28.0, 8.0, 0.0},
		AnglesDefault = {0.0, -8.0},
	},
}

SnapViews = {
	[1] = {
		[1] = {
			viewAngle = 60.0,
			hAngle = 0.0,
			vAngle = 0.0,
			x_trans = 0.0,
			y_trans = 0.0,
			z_trans = 0.0,
			rollAngle = 0.0,
		},
		[2] = {
			viewAngle = 60.0,
			hAngle = 0.0,
			vAngle = 0.0,
			x_trans = 0.0,
			y_trans = 0.0,
			z_trans = 0.0,
			rollAngle = 0.0,
		},
		[13] = {
			viewAngle = 80.0,
			hAngle = 0.0,
			vAngle = -8.0,
			x_trans = 0.0,
			y_trans = 0.0,
			z_trans = 0.0,
			rollAngle = 0.0,
		},
	},
}
