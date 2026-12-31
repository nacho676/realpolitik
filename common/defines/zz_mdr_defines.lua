-- Loads after Millennium Dawn's MD_defines.lua (alphabetical order), so these values win.
NDefines.NBuildings.MAX_SHARED_SLOTS = 104 -- Millennium Dawn: 80. 104 fills 8 rows of 13 in the state view.
NDefines.NProduction.MAX_EQUIPMENT_RESOURCES_NEED = 5 -- Millennium Dawn: 4. Rare earths are one more material on modern designs.

-- Command and production limits. Defines are global: they apply to every country, AI included.
NDefines.NMilitary.CORPS_COMMANDER_DIVISIONS_CAP = 76 -- Millennium Dawn: 24
NDefines.NMilitary.FIELD_MARSHAL_DIVISIONS_CAP = 76 -- Millennium Dawn: 20
NDefines.NMilitary.FIELD_MARSHAL_ARMIES_CAP = 10 -- Millennium Dawn: 4

-- Resource caps. Millennium Dawn: political power 2500, experience 1000 (army, air, navy).
NDefines.NCountry.POLITICAL_POWER_UPPER_CAP = 3000 -- Millennium Dawn: 2500
NDefines.NMilitary.MAX_ARMY_EXPERIENCE = 1500 -- Millennium Dawn: 1000
NDefines.NMilitary.MAX_AIR_EXPERIENCE = 1500 -- Millennium Dawn: 1000
NDefines.NMilitary.MAX_NAVY_EXPERIENCE = 1500 -- Millennium Dawn: 1000
NDefines.NProduction.MAX_CIV_FACTORIES_PER_LINE = 20 -- vanilla 15. Fixed: the engine has no per-country or in-game control.
NDefines.NProduction.CONVOY_MAX_NAV_FACTORIES_PER_LINE = 50 -- Millennium Dawn: 15
NDefines.NProduction.DEFAULT_MAX_NAV_FACTORIES_PER_LINE = 30 -- Millennium Dawn: 5
NDefines.NProduction.CAPITAL_SHIP_MAX_NAV_FACTORIES_PER_LINE = 25 -- Millennium Dawn: 5
NDefines.NProduction.FLOATING_HARBOR_MAX_NAV_FACTORIES_PER_LINE = 30 -- vanilla 5 (Modular Causeway System and other floating harbors)
NDefines.NProduction.RAILWAY_GUN_MAX_MIL_FACTORIES_PER_LINE = 30 -- vanilla 5

-- Country colors and borders like Cold War Iron Curtain: a little more saturated, firmer borders, thinner center gradient.
NDefines.NGraphics.COUNTRY_COLOR_SATURATION_MODIFIER = 0.7 -- vanilla 0.6
NDefines.NGraphics.COUNTRY_COLOR_BRIGHTNESS_MODIFIER = 0.8 -- vanilla 0.8
NDefines.NGraphics.BORDER_WIDTH = 1.75 -- Millennium Dawn: 1.0
NDefines.NGraphics.GRADIENT_BORDERS_COUNTRY_CENTER_THICKNESS = 1.0 -- Millennium Dawn: 0

-- Stronger counter colors in the allegiance color mode.
NDefines.NGraphics.COUNTER_MODE_ALLEGIANCE_OURS = { 0.24, 0.84, 0.34, 1.0 }
NDefines.NGraphics.COUNTER_MODE_ALLEGIANCE_ALLIED = { 0.22, 0.6, 1.0, 1.0 }
NDefines.NGraphics.COUNTER_MODE_ALLEGIANCE_ENEMY = { 1.0, 0.22, 0.22, 1.0 }

-- Globe: the game stops the camera where its view reaches the map's edge plus this margin (Millennium Dawn: 100, base game: 200).
-- At full zoom-out the view goes from height / 3 behind the camera to height * 0.4913 ahead, so this keeps it away from the poles.
-- The one frame at each edge (map/ambient_object.txt) is 210 tall: more than that and the void shows past it.
-- SETTINGS.txt: with the globe off these two lines are commented out (herramientas/settings_apply.ps1), so Millennium Dawn's 100 applies.
NDefines.NGraphics.CAMERA_OUTSIDE_MAP_DISTANCE_TOP = 193.0
NDefines.NGraphics.CAMERA_OUTSIDE_MAP_DISTANCE_BOTTOM = 193.0

-- AI: fewer reckless attacks, fewer encirclements, motorize supply earlier.
-- ATTACK_HEAVILY_DEFENDED_LIMIT (MD 1.2, vanilla 0.5) is already cautious and is left alone.
NDefines.NAI.PLAN_ATTACK_DEPTH_FACTOR = 0.83 -- Millennium Dawn: 1.2, vanilla 0.5. Shorter thrusts that can't be cut off.
NDefines.NAI.GARRISON_FRACTION = 0.11 -- vanilla 0.0. Part of each front keeps holding the line while the rest attacks.
NDefines.NAI.PLAN_ATTACK_MIN_ORG_FACTOR_MED = 0.77 -- vanilla 0.7. Attack only with rested units.
NDefines.NAI.PLAN_ATTACK_MIN_STRENGTH_FACTOR_MED = 0.57 -- vanilla 0.5
NDefines.NAI.PLAN_ATTACK_MIN_ORG_FACTOR_HIGH = 0.53 -- vanilla 0.45
NDefines.NAI.PLAN_ATTACK_MIN_STRENGTH_FACTOR_HIGH = 0.37 -- vanilla 0.3
NDefines.NAI.DIVISION_SUPPLY_RATIO_TO_MOTORIZE = 0.93 -- vanilla 0.8. Trucks before units starve, not after.
NDefines.NAI.MAIN_ENEMY_FRONT_IMPORTANCE = 3.3 -- Millennium Dawn: 2.5, vanilla 4. The main front gets more units.
NDefines.NAI.PLAN_ATTACK_MIN_STRENGTH_FACTOR_LOW = 0.67 -- vanilla 0.6. Careful plans need better equipped units.
NDefines.NAI.PLAN_ACTIVATION_PLAYER_WEIGHT_FACTOR = 3.7 -- vanilla 50. AI allies no longer wait for the player's plan on the same front.
NDefines.NAI.PLAN_ACTIVATION_MAJOR_WEIGHT_FACTOR = 1.1 -- vanilla 1.5. Same, for a bigger ally of the AI.
NDefines.NAI.PLAN_ACTIVATION_SUPERIORITY_AGGRO = 0.73 -- Millennium Dawn: 0.1, vanilla 1. The engine decides the attacks of whoever has strong allies (mdr_war_ai.txt); 0.37 was too shy.
