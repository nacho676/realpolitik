# Reads SETTINGS.txt and applies each option to the files the game reads.
#   performance                                common/defines/zz_mdr_performance.lua
#   globe                                      gfx/FX/constants.fxh (MDR_GLOBE_ON) + camera margin lines in zz_mdr_defines.lua
#   country_colors, borders, rivers, lakes,    constants in gfx/FX/constants.fxh and lines in zz_mdr_defines.lua
#   atmosphere                                 (table $styles: the "on" value is Realpolitik's, the "off" value is the original's)
# To add an option: add its name and allowed values to $options and either a $styles entry or a $handlers entry.
# Everything is checked before anything is written, so a typo never leaves a half-applied state.
# ASCII only: Windows PowerShell 5.1 reads scripts without a BOM as ANSI.
$ErrorActionPreference = 'Stop'
trap { Write-Host ('ERROR: ' + $_.Exception.Message); exit 1 }
$root = Split-Path -Parent $PSScriptRoot
$cfg = Join-Path $root 'SETTINGS.txt'
$fxh = Join-Path $root 'gfx\FX\constants.fxh'
$lua = Join-Path $root 'common\defines\zz_mdr_defines.lua'
$enc = New-Object System.Text.UTF8Encoding($false)

# Map style: constants as @(name, value when on, value when off). Off = Millennium Dawn's value (diff of constants.fxh), or the
# base game's where the comment in constants.fxh says so. lua = lines that are commented out when off, so Millennium Dawn's apply.
$styles = [ordered]@{
    country_colors = @{
        fx  = @(
            @('GB_CAM_MAX_FILLING_CLAMP', '1.0f', '0.8f'), @('GB_THRESHOLD', '0.1f', '0.05f'), @('GB_OPACITY_FAR', '0.95f', '0.85f'),
            @('GB_STRENGTH_CH2', '0.8', '1.0'), @('GB_FIRST_LAYER_PRIORITY', '0.1', '0.4'),
            @('BORDER_LIGHT_REMOVAL_FACTOR', '0.2f', '0.8f'), @('GB_RELIEF', '0.23f', '0.0f'))
        lua = @('COUNTRY_COLOR_SATURATION_MODIFIER', 'COUNTRY_COLOR_BRIGHTNESS_MODIFIER')
    }
    borders = @{
        fx  = @(
            @('GB_OUTLINE_WIDTH_FAR', '8.5f / 255.0f', '18.0f / 255.0f'), @('GB_OUTLINE_DARKEN', '0.71f', '0.5f'),
            @('BORDER_NIGHT_DESATURATION_MAX', '0.4f', '0.2f'), @('BORDER_FOW_REMOVAL_FACTOR', '.845f', '.8f'))
        lua = @('BORDER_WIDTH', 'GRADIENT_BORDERS_COUNTRY_CENTER_THICKNESS')
    }
    rivers = @{
        fx  = @(
            @('RIVER_BLUE_STRENGTH', '0.75f', '0.0f'), @('RIVER_COUNTRY_TINT', '0.1f', '1.0f'), @('RIVER_WIDEN_FAR', '1.6f', '0.0f'),
            @('RIVER_BANK_FADE', '1.0f', '0.0f'), @('SHADOW_WEIGHT_RIVER', '0.2f', '0.4f'))
        lua = @()
    }
    lakes = @{
        fx  = @(, @('LAKE_KEEP_WATER', '0.93f', '0.0f'))
        lua = @()
    }
    atmosphere = @{
        fx  = @(
            @('NIGHT_AMBIENT_BOOST', '3.4f', '3.0f'), @('FOG_COLOR', 'float3( 0.32, 0.48, 0.65 )', 'float3( 0.12, 0.28, 0.6 )'),
            @('BORDER_SUN_INTENSITY', 'float3(1.0, 1.0, 1.1)', 'float3(1.5, 1.5, 1.6)'))
        lua = @()
    }
}

# Calendars: systems that only refresh or check something (common/scripted_effects/mdr_cadence.txt). Value: $true = players only.
# Each can run daily, weekly or monthly. Daily is for players: an all-country system set to daily gives the AI a weekly pass.
$cadence = [ordered]@{
    gui_refresh = $true; gdp_repair = $true; food_display = $true; desalination = $true; buildings = $true
    treaties_tab = $true; alerts = $true
    military = $false; media_law = $false; radiation = $false; pandemic_relief = $false
}
$triggersFile = Join-Path $root 'common\scripted_triggers\mdr_settings_gen.txt'

# Full map: on = Realpolitik's map (Arctic and Antarctica), off = Millennium Dawn's own map. Off moves the files that differ from
# Millennium Dawn's (map/ and history/states/) into herramientas/map_stash/ and copies Millennium Dawn's in their place; on moves them back.
# map/adjacency_rules.txt is the straits system, not part of the polar bands, so it stays.
$mapStash = Join-Path $root 'herramientas\map_stash'
$mapKeep = @('map\adjacency_rules.txt', 'map\terrain\border_country_0.dds', 'map\terrain\citylights_rgb_snowmask_a_0.dds',
    'map\terrain\citylights_rgb_snowmask_a_1.dds', 'map\terrain\citylights_rgb_snowmask_a_2.dds')

$perf = Join-Path $root 'common\defines\zz_mdr_performance.lua'
$options = [ordered]@{ performance = @('on', 'off'); globe = @('on', 'off'); map = @('on', 'off') }
foreach ($k in $styles.Keys) { $options[$k] = @('on', 'off') }
foreach ($k in $cadence.Keys) { $options[$k] = @('daily', 'weekly', 'monthly') }

function Get-FxPattern($name) { '(?m)^(static const \S+\s+' + $name + '\s*=\s*)([^;\r\n]*)(;)' }
function Get-LuaPattern($name) { '(?m)^(?:-- )?(NDefines\.NGraphics\.' + $name + ' = .*)$' }

# ---- read and check SETTINGS.txt
if (-not (Test-Path -LiteralPath $cfg)) { throw "SETTINGS.txt is missing in $root" }
$values = @{}
$n = 0
foreach ($line in [IO.File]::ReadAllLines($cfg, $enc)) {
    $n++
    $text = ($line -replace '#.*$', '').Trim()
    if ($text -eq '') { continue }
    if ($text -notmatch '^([a-z0-9_]+)\s*=\s*(\S+)$') { throw "SETTINGS.txt line ${n}: cannot read '$text'. Write it like: name = value" }
    $key = $Matches[1]
    $val = $Matches[2].ToLowerInvariant()
    if (-not $options.Contains($key)) { throw "SETTINGS.txt line ${n}: unknown option '$key'. Known options: $($options.Keys -join ', ')" }
    if ($options[$key] -notcontains $val) { throw "SETTINGS.txt line ${n}: '$val' is not valid for '$key'. Use: $($options[$key] -join ' / ')" }
    if ($values.ContainsKey($key)) { throw "SETTINGS.txt line ${n}: '$key' appears twice." }
    $values[$key] = $val
}
foreach ($key in $options.Keys) {
    if (-not $values.ContainsKey($key)) { throw "SETTINGS.txt has no line for '$key'." }
}

if ($values['globe'] -eq 'on' -and $values['map'] -eq 'off') {
    # The globe is built for the full map: with Millennium Dawn's map it is turned off instead of refusing to apply.
    $values['globe'] = 'off'
    Write-Host 'map=off: globe switched to OFF too (the globe needs the full map). SETTINGS.txt is not changed.'
}

# ---- preflight: every constant and line this script edits must exist, before anything is written
$fxText = [IO.File]::ReadAllText($fxh, $enc)
$luaText = [IO.File]::ReadAllText($lua, $enc)
if ($fxText -notmatch 'static const float MDR_GLOBE_ON = [01]\.0f;') { throw 'MDR_GLOBE_ON not found in constants.fxh' }
if ([regex]::Matches($luaText, (Get-LuaPattern 'CAMERA_OUTSIDE_MAP_DISTANCE_(?:TOP|BOTTOM)')).Count -ne 2) { throw 'The 2 camera margin lines were not found in zz_mdr_defines.lua' }
foreach ($k in $styles.Keys) {
    foreach ($c in $styles[$k].fx) {
        if (-not [regex]::IsMatch($fxText, (Get-FxPattern $c[0]))) { throw "$k : constant $($c[0]) not found in constants.fxh" }
    }
    foreach ($l in $styles[$k].lua) {
        if ([regex]::Matches($luaText, (Get-LuaPattern $l)).Count -ne 1) { throw "$k : line $l not found once in zz_mdr_defines.lua" }
    }
}

function Edit-File($path, [scriptblock]$change) {
    $text = [IO.File]::ReadAllText($path, $enc)
    $new = & $change $text
    if ($new -ne $text) { [IO.File]::WriteAllText($path, $new, $enc) }
}

# ---- globe: the shader constant, and the two camera margin lines (commented out when off: Millennium Dawn's 100 applies)
function Set-Globe($on) {
    $flag = if ($on) { '1.0f' } else { '0.0f' }
    $p = '(static const float MDR_GLOBE_ON = )[01]\.0f;'
    Edit-File $fxh { param($t) [regex]::Replace($t, $p, ('${1}' + $flag + ';')) }
    $q = Get-LuaPattern 'CAMERA_OUTSIDE_MAP_DISTANCE_(?:TOP|BOTTOM)'
    $prefix = if ($on) { '' } else { '-- ' }
    Edit-File $lua { param($t) [regex]::Replace($t, $q, ($prefix + '${1}')) }
    $okFxh = [regex]::IsMatch([IO.File]::ReadAllText($fxh, $enc), ('MDR_GLOBE_ON = ' + [regex]::Escape($flag)))
    $active = [regex]::Matches([IO.File]::ReadAllText($lua, $enc), '(?m)^NDefines\.NGraphics\.CAMERA_OUTSIDE_MAP_DISTANCE_(TOP|BOTTOM) = ').Count
    $okLua = if ($on) { $active -eq 2 } else { $active -eq 0 }
    if (-not ($okFxh -and $okLua)) { throw 'globe: something was not applied correctly. Check constants.fxh and zz_mdr_defines.lua.' }
}

# ---- map style
function Set-Style($name, $on) {
    $s = $styles[$name]
    foreach ($c in $s.fx) {
        $rhs = if ($on) { $c[1] } else { $c[2] }
        $p = Get-FxPattern $c[0]
        Edit-File $fxh { param($t) [regex]::Replace($t, $p, { param($m) $m.Groups[1].Value + $rhs + $m.Groups[3].Value }) }
        $now = [regex]::Match([IO.File]::ReadAllText($fxh, $enc), $p).Groups[2].Value.Trim()
        if ($now -ne $rhs) { throw "${name}: $($c[0]) is '$now', expected '$rhs'" }
    }
    $prefix = if ($on) { '' } else { '-- ' }
    foreach ($l in $s.lua) {
        $q = Get-LuaPattern $l
        Edit-File $lua { param($t) [regex]::Replace($t, $q, ($prefix + '${1}')) }
        $isOn = [regex]::IsMatch([IO.File]::ReadAllText($lua, $enc), ('(?m)^NDefines\.NGraphics\.' + $l + ' = '))
        if ($isOn -ne $on) { throw "${name}: line $l was not applied" }
    }
}

# ---- performance: every NDefines line of zz_mdr_performance.lua, commented out when off
function Set-Performance($on) {
    $prefix = if ($on) { '' } else { '-- ' }
    Edit-File $perf { param($t) [regex]::Replace($t, '(?m)^(?:-- )?(NDefines\.[^\r\n]*)', ($prefix + '${1}')) }
    $active = [regex]::Matches([IO.File]::ReadAllText($perf, $enc), '(?m)^NDefines\.').Count
    if (($active -gt 0) -ne $on) { throw 'performance: zz_mdr_performance.lua was not applied' }
}

# ---- full map
function Find-MillenniumDawn {
    # The launcher's .mod files next to this mod say where Millennium Dawn is (a local folder or the Workshop), then sibling folders.
    $modDir = Split-Path -Parent $root
    $tryPaths = New-Object System.Collections.Generic.List[string]
    foreach ($f in Get-ChildItem -LiteralPath $modDir -Filter '*.mod' -File) {
        $t = [IO.File]::ReadAllText($f.FullName)
        if ($t -notmatch '(?m)^\s*name\s*=\s*"([^"]*)"') { continue }
        $name = $Matches[1]
        if ($name -notmatch 'Millennium Dawn' -or $name -match 'Realpolitik') { continue }
        if ($t -match '(?m)^\s*path\s*=\s*"([^"]*)"') { $tryPaths.Add(($Matches[1] -replace '/', '\')) }
    }
    foreach ($dir in Get-ChildItem -LiteralPath $modDir -Directory) {
        $dm = Join-Path $dir.FullName 'descriptor.mod'
        if (-not (Test-Path -LiteralPath $dm)) { continue }
        $t = [IO.File]::ReadAllText($dm)
        if ($t -match '(?m)^\s*name\s*=\s*"([^"]*)"' -and $Matches[1] -match 'Millennium Dawn' -and $Matches[1] -notmatch 'Realpolitik') { $tryPaths.Add($dir.FullName) }
    }
    # Steam Workshop copies have no .mod file next to this mod: look in every Steam library's workshop folder for HOI4 (app 394360).
    $libs = New-Object System.Collections.Generic.List[string]
    foreach ($rk in @('HKCU:\Software\Valve\Steam', 'HKLM:\SOFTWARE\WOW6432Node\Valve\Steam', 'HKLM:\SOFTWARE\Valve\Steam')) {
        $v = Get-ItemProperty -LiteralPath $rk -ErrorAction SilentlyContinue
        if ($v) { foreach ($n in 'SteamPath', 'InstallPath') { if ($v.$n) { $libs.Add(($v.$n -replace '/', '\')) } } }
    }
    foreach ($l in @($libs)) {
        $vdf = Join-Path $l 'steamapps\libraryfolders.vdf'
        if (Test-Path -LiteralPath $vdf) {
            foreach ($m in [regex]::Matches([IO.File]::ReadAllText($vdf), '"path"\s+"([^"]+)"')) { $libs.Add(($m.Groups[1].Value -replace '\\\\', '\')) }
        }
    }
    foreach ($l in ($libs | Select-Object -Unique)) {
        $ws = Join-Path $l 'steamapps\workshop\content\394360'
        if (-not (Test-Path -LiteralPath $ws)) { continue }
        foreach ($dir in Get-ChildItem -LiteralPath $ws -Directory) {
            $dm = Join-Path $dir.FullName 'descriptor.mod'
            if (-not (Test-Path -LiteralPath $dm)) { continue }
            $t = [IO.File]::ReadAllText($dm)
            if ($t -match '(?m)^\s*name\s*=\s*"([^"]*)"' -and $Matches[1] -match 'Millennium Dawn' -and $Matches[1] -notmatch 'Realpolitik') { $tryPaths.Add($dir.FullName) }
        }
    }
    foreach ($p in $tryPaths) {
        if ((Test-Path -LiteralPath (Join-Path $p 'map\provinces.bmp')) -and ((Resolve-Path -LiteralPath $p).Path -ne (Resolve-Path -LiteralPath $root).Path)) { return (Resolve-Path -LiteralPath $p).Path }
    }
    throw 'map=off needs Millennium Dawn on this computer (its map is copied from there), and I could not find it next to this mod or in the Steam Workshop folders.'
}

function Get-Relative($sub) {
    $base = Join-Path $root $sub
    if (-not (Test-Path -LiteralPath $base)) { return @() }
    Get-ChildItem -LiteralPath $base -Recurse -File | ForEach-Object { $_.FullName.Substring($root.Length).TrimStart('\') }
}

function Test-Same($a, $b) {
    if ((Get-Item -LiteralPath $a).Length -ne (Get-Item -LiteralPath $b).Length) { return $false }
    return (Get-FileHash -LiteralPath $a -Algorithm SHA256).Hash -eq (Get-FileHash -LiteralPath $b -Algorithm SHA256).Hash
}

function Set-Map($on) {
    $manifest = Join-Path $mapStash 'manifest.txt'
    $files = Join-Path $mapStash 'files'
    if ($on) {
        if (-not (Test-Path -LiteralPath $manifest)) { return }  # nothing stashed: the files in place are Realpolitik's
        $rels = @([IO.File]::ReadAllLines($manifest, $enc) | Select-Object -Skip 1)
        foreach ($rel in $rels) {
            $s = Join-Path $files $rel
            $live = Join-Path $root $rel
            if (-not (Test-Path -LiteralPath $s)) { throw "map=on: the saved file $rel is missing from herramientas\map_stash\files. Cannot restore the full map from here." }
        }
        foreach ($rel in $rels) {
            $s = Join-Path $files $rel
            $live = Join-Path $root $rel
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $live) | Out-Null
            Move-Item -LiteralPath $s -Destination $live -Force
        }
        Remove-Item -LiteralPath $mapStash -Recurse -Force
        foreach ($rel in $rels) { if (-not (Test-Path -LiteralPath (Join-Path $root $rel))) { throw "map=on: $rel was not restored" } }
        return
    }
    $md = Find-MillenniumDawn
    if (-not (Test-Path -LiteralPath $manifest)) {
        $rels = New-Object System.Collections.Generic.List[string]
        foreach ($rel in @(Get-Relative 'map') + @(Get-Relative 'history\states')) {
            if ($mapKeep -contains $rel) { continue }
            # Millennium Dawn's own states with our 2020 block (make_scenario_2020.py): they fit both maps, so they stay.
            if ($rel -like 'history\states\*' -and [IO.File]::ReadAllText((Join-Path $root $rel)).Contains('# Realpolitik 2020 start')) { continue }
            $m = Join-Path $md $rel
            if ((-not (Test-Path -LiteralPath $m)) -or (-not (Test-Same (Join-Path $root $rel) $m))) { $rels.Add($rel) }
        }
        if ($rels.Count -eq 0) { throw 'map=off: no file differs from Millennium Dawn, there is nothing to switch.' }
        New-Item -ItemType Directory -Force -Path $files | Out-Null
        [IO.File]::WriteAllLines($manifest, [string[]](@('status=in-progress') + $rels), $enc)
    }
    $rels = @([IO.File]::ReadAllLines($manifest, $enc) | Select-Object -Skip 1)
    foreach ($rel in $rels) {
        $live = Join-Path $root $rel
        $s = Join-Path $files $rel
        if (-not (Test-Path -LiteralPath $s)) {
            if (-not (Test-Path -LiteralPath $live)) { throw "map=off: $rel is in neither place. Restore the mod files and run again." }
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $s) | Out-Null
            Move-Item -LiteralPath $live -Destination $s -Force
        }
        $m = Join-Path $md $rel
        if (Test-Path -LiteralPath $m) {
            New-Item -ItemType Directory -Force -Path (Split-Path -Parent $live) | Out-Null
            Copy-Item -LiteralPath $m -Destination $live -Force
        }
    }
    foreach ($rel in $rels) {
        $live = Join-Path $root $rel
        $m = Join-Path $md $rel
        if (Test-Path -LiteralPath $m) { if (-not (Test-Same $live $m)) { throw "map=off: $rel is not Millennium Dawn's after copying" } }
        elseif (Test-Path -LiteralPath $live) { throw "map=off: $rel should be gone" }
    }
    [IO.File]::WriteAllLines($manifest, [string[]](@('status=done') + $rels), $enc)
}

# ---- calendars: one file of triggers, exactly one of mdr_run_<name>_daily / _weekly / _monthly is true for each system
function Write-Cadence {
    $out = New-Object System.Collections.Generic.List[string]
    $out.Add('# Generated by herramientas/settings_apply.ps1 from SETTINGS.txt. Do not edit by hand.')
    $mapFull = if ($values['map'] -eq 'on') { 'always = yes' } else { 'always = no' }
    $out.Add("mdr_map_full = { $mapFull }")
    foreach ($name in $cadence.Keys) {
        $when = $values[$name]
        $playersOnly = $cadence[$name]
        $daily = if ($when -eq 'daily') { 'always = yes' } else { 'always = no' }
        $weekly = if ($when -eq 'weekly') { if ($playersOnly) { 'is_ai = no' } else { 'always = yes' } }
                  elseif ($when -eq 'daily' -and -not $playersOnly) { 'is_ai = yes' }
                  else { 'always = no' }
        $monthly = if ($when -eq 'monthly') { if ($playersOnly) { 'is_ai = no' } else { 'always = yes' } } else { 'always = no' }
        $out.Add("mdr_run_${name}_daily = { $daily }")
        $out.Add("mdr_run_${name}_weekly = { $weekly }")
        $out.Add("mdr_run_${name}_monthly = { $monthly }")
    }
    $text = ($out -join "`n") + "`n"
    $old = if (Test-Path -LiteralPath $triggersFile) { [IO.File]::ReadAllText($triggersFile, $enc) } else { '' }
    if ($text -ne $old) { [IO.File]::WriteAllText($triggersFile, $text, $enc) }
    if ([IO.File]::ReadAllText($triggersFile, $enc) -ne $text) { throw 'calendars: mdr_settings_gen.txt was not written correctly' }
}

# ---- apply
foreach ($key in $options.Keys) {
    if ($key -eq 'map') { Set-Map ($values[$key] -eq 'on') }
    elseif ($key -eq 'performance') { Set-Performance ($values[$key] -eq 'on') }
    elseif ($key -eq 'globe') { Set-Globe ($values[$key] -eq 'on') }
    elseif ($styles.Contains($key)) { Set-Style $key ($values[$key] -eq 'on') }
    Write-Host ('{0,-16} {1}' -f $key, $values[$key].ToUpper())
}
Write-Cadence
Write-Host ''
Write-Host 'Applied. Start the game (if it was open, close it and start it again).'
