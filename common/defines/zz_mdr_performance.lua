-- Realpolitik performance settings. SETTINGS.txt "performance=on" keeps these lines, "off" comments them out.
-- Values from the Workshop mods "Better Zoom Performance" and "MD Optimization Submod". Only drawing and old history
-- records: nothing here changes the AI, the speeds or the rules. Millennium Dawn's own icon grouping is left alone.

-- 3D objects disappear sooner when zooming out
-- NDefines.NGraphics.TREE_FADE_NEAR = 180.0
-- NDefines.NGraphics.TREE_FADE_FAR = 220.0
-- NDefines.NGraphics.MAP_BUILDINGS_SHRINK_DISTANCE = 120
-- NDefines.NGraphics.DRAW_MAP_OBJECTS_CUTOFF = 700.0
-- NDefines.NGraphics.CITY_SPRAWL_SHRINK_DISTANCE = 160.0
-- NDefines.NGraphics.RAILWAY_CAMERA_CUTOFF = 250.0

-- shadows, reflections and weather
-- NDefines.NGraphics.DRAW_SHADOWS_CUTOFF = 150
-- NDefines.NGraphics.DRAW_SHADOWS_FADE_LENGTH = 20
-- NDefines.NGraphics.DRAW_REFRACTIONS_CUTOFF = 180
-- NDefines.NGraphics.WEATHER_DISTANCE_CUTOFF = 400
-- NDefines.NGraphics.WEATHER_DISTANCE_FADE_LENGTH = 150
-- NDefines.NGraphics.WEATHER_ZOOM_IN_CUTOFF = 600

-- map icons hidden sooner
-- NDefines.NGraphics.UNIT_ARROW_DISTANCE_CUTOFF = 700
-- NDefines.NGraphics.AIRBASE_ICON_DISTANCE_CUTOFF = 700
-- NDefines.NGraphics.FACILITY_DISTANCE_CUTOFF = 700
-- NDefines.NGraphics.RAILWAY_ICON_CUTOFF = 700
-- NDefines.NGraphics.SUPPLY_ICON_CUTOFF = 700
-- NDefines.NGraphics.RADAR_ICON_DISTANCE_CUTOFF = 800
-- NDefines.NGraphics.CRYPTOLOGY_MAP_ICON_DISTANCE_CUTOFF = 800
-- NDefines.NGraphics.RESISTANCE_MAP_ICON_DISTANCE_CUTOFF = 1000
-- NDefines.NGraphics.NAVAL_MISSION_ICONS_DISTANCE_CUTOFF = 1000
-- NDefines.NGraphics.NAVAL_MINES_DISTANCE_CUTOFF = 600
-- NDefines.NGraphics.ADJACENCY_RULE_DISTANCE_CUTOFF = 1000
-- NDefines.NMapMode.DEPLOYED_GENERAL_FRONT_LINE_MAX_CAMERA_HEIGHT = 280

-- no air combat animations, no bloom, still radar circles
-- NDefines.NAirGfx.MAX_MISSILE_BOMBING_SCENARIOS = 0
-- NDefines.NAirGfx.MAX_BOMBING_SCENARIOS = 0
-- NDefines.NAirGfx.MAX_PATROL_SCENARIOS = 0
-- NDefines.NAirGfx.MAX_DOGFIGHTS_SCENARIOS = 0
-- NDefines.NAirGfx.MAX_TRANSPORT_SCENARIOS = 0
-- NDefines.NGraphics.BLOOM_WIDTH = 0
-- NDefines.NGraphics.BLOOM_SCALE = 0
-- NDefines.NMapMode.RADAR_ROTATION_SPEED = 0.0
-- NDefines.NMapMode.AIR_RANGE_INDICATOR_ROTATION_SPEED = 0.0

-- shorter combat and convoy histories: smaller saves
-- NDefines.NGame.COMBAT_LOG_MAX_MONTHS = 12
-- NDefines.NNavy.NAVAL_COMBAT_RESULT_TIMEOUT_YEARS = 1
-- NDefines.NNavy.CONVOY_LOSS_HISTORY_TIMEOUT_MONTHS = 1
