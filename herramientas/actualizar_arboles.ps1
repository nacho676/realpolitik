# Copies every Millennium Dawn focus tree into Realpolitik and adds the hidden demography branch (mdr_demo_root) to it.
# Run it again after each Millennium Dawn update, so the copies never fall behind:
#   powershell -ExecutionPolicy Bypass -File herramientas\actualizar_arboles.ps1
# Each copy differs from Millennium Dawn's file only by one line after every "focus_tree = {" plus the few listed in $patches;
# the script checks that and refuses to write a file that differs in anything else. It also places the branch right of each tree's last focus.
param(
	[string]$md = (Join-Path $PSScriptRoot '..\..\Millennium-Dawn-2.0.3'),
	[string]$mod = (Join-Path $PSScriptRoot '..')
)
$ErrorActionPreference = 'Stop'
$src = Join-Path $md 'common\national_focus'
$dst = Join-Path $mod 'common\national_focus'
$utf8 = New-Object Text.UTF8Encoding $false
$insert = "`tshared_focus = mdr_demo_root # Realpolitik: hidden demography branch (common/national_focus/mdr_demography.txt)"

# Small edits to single focuses (AI only, see common/scripted_triggers/mdr_triggers.txt). Each old text must occur exactly once
# in Millennium Dawn's file. After an MD update, if one stops matching the script throws: redo the edit here.
$patches = @(
	@{ file = '05_russia.txt'
	   old = "`t`t`tmodifier = { factor = 0 SOV_ai_not_national_bolshevik_path = yes }`n`t`t}`n`t}`n`n`tfocus = {`n`t`tid = SOV_nazbols_help_artsakh`n"
	   new = "`t`t`tmodifier = { factor = 0 SOV_ai_not_national_bolshevik_path = yes }`n`t`t`t# Realpolitik: an AI Russia does not absorb Belarus before 2035`n`t`t`tmodifier = { factor = 0 mdr_ai_blr_sov_blocked = yes }`n`t`t}`n`t}`n`n`tfocus = {`n`t`tid = SOV_nazbols_help_artsakh`n" },
	@{ file = '05_russia.txt'
	   old = "`t`t`tmodifier = { factor = 0 SOV_ai_not_nationalist_path = yes }`n`t`t}`n`t}`n`n`tfocus = {`n`t`tid = SOV_maintain_csto_1`n"
	   new = "`t`t`tmodifier = { factor = 0 SOV_ai_not_nationalist_path = yes }`n`t`t`t# Realpolitik: an AI Russia does not turn Belarus into a governorate before 2035`n`t`t`tmodifier = { factor = 0 mdr_ai_blr_sov_blocked = yes }`n`t`t}`n`t}`n`n`tfocus = {`n`t`tid = SOV_maintain_csto_1`n" },
	@{ file = '05_czech_republic.txt'
	   old = "`t`t`tjoining_the_euro = yes`n`t`t`tadd_stability = 0.03`n`t`t}`n`n`t`tai_will_do = {`n`t`t`tbase = 50`n"
	   new = "`t`t`tjoining_the_euro = yes`n`t`t`tadd_stability = 0.03`n`t`t}`n`n`t`tai_will_do = {`n`t`t`tbase = 50`n`t`t`t# Realpolitik: an AI Czechia adopts the euro only on a real calendar (mdr_eu.txt)`n`t`t`tmodifier = { factor = 0 mdr_euro_ai_blocked = yes }`n" },
	@{ file = '05_poland.txt'
	   old = "`t`t`tnewline = yes`n`t`t`tjoining_the_euro = yes`n`t`t`thidden_effect = {`n`t`t`t`tnews_event = poland_news.4`n`t`t`t}`n`t`t}`n`n`t`tai_will_do = {`n`t`t`tbase = 150`n"
	   new = "`t`t`tnewline = yes`n`t`t`tjoining_the_euro = yes`n`t`t`thidden_effect = {`n`t`t`t`tnews_event = poland_news.4`n`t`t`t}`n`t`t}`n`n`t`tai_will_do = {`n`t`t`tbase = 150`n`t`t`t# Realpolitik: an AI Poland adopts the euro only on a real calendar (mdr_eu.txt)`n`t`t`tmodifier = { factor = 0 mdr_euro_ai_blocked = yes }`n" }
)
# Generic tree: the lines that name our branches (common/national_focus/mdr_generico.txt). The text comes from herramientas/make_generico.py.
$genRefs = [IO.File]::ReadAllText((Join-Path $PSScriptRoot 'gen_ramas\referencias.txt')).Replace("`r`n", "`n")
$patches += @{ file = '00_generic.txt'
   old = "`tshared_focus = BNL_benelux_union_treaty`n"
   new = "`tshared_focus = BNL_benelux_union_treaty`n" + $genRefs }
# The continuous focus panel goes under the navy: our branches (PLACE in make_generico.py) take its old place.
$patches += @{ file = '00_generic.txt'
   old = "`tcontinuous_focus_position = { x = 5 y = 830 }`n"
   new = "`tcontinuous_focus_position = { x = 3900 y = 830 }`n" }
# Focus patches: insert one modifier as the first line of a focus's ai_will_do (the focus is found by id, so no long old text is needed).
# Iran: an AI Iran starts no wars or annexations from these focuses before 2030 (mdr_ai_hist_war_blocked); Myanmar: no handover to the NLD before 2011.
$focusPatches = @(
	@{ file = '05_armenia.txt'; mod = 'mdr_ai_hist_war_blocked'; ids = @('ARM_return_to_western_armenia') },
	@{ file = '05_iran.txt'; mod = 'mdr_ai_hist_war_blocked'; ids = @('PER_descend_on_iraq','PER_liberation_of_the_qods','PER_alawites_in_syria','PER_agitate_shias_in_bahrain','PER_ansar_allah','PER_blood_spilt_over_hormuz','PER_azeri_shias','PER_striking_the_great_satan','PER_a_new_dawn') },
	@{ file = '05_myanmar.txt'; mod = 'mdr_ai_brm_civil_blocked'; ids = @('BRM_cede_power_to_the_nld') },
	@{ file = '05_serbia.txt'; mod = 'mdr_formable_ai_blocked'; ids = @('SER_restore_yugoslavia') },
	@{ file = '05_kosovo.txt'; mod = 'mdr_formable_ai_blocked'; ids = @('KOS_restore_yugoslavia') },
	@{ file = '05_kosovo.txt'; mod = 'mdr_bal_ai_referendum_blocked'; ids = @('KOS_Referendum') },
	@{ file = '05_montenegro.txt'; mod = 'mdr_formable_ai_blocked'; ids = @('MNT_restore_yugoslavia') },
	@{ file = '05_algeria.txt'; mod = 'mdr_formable_ai_blocked'; ids = @('ALG_maghreb_joint_defense_pact') },
	@{ file = '05_india.txt'; mod = 'mdr_ai_bloc_blocked'; ids = @('RAJ_BRICS_as_polit_alliance','RAJ_sino_indian_alliance') },
	@{ file = '05_china.txt'; mod = 'mdr_ai_bloc_blocked'; ids = @('CHI_A_New_Alliance','CHI_Split_CSTO','CHI_Merge_with_CSTO') }
)

# Word for word in the whole file: without the DLC "No Compromise, No Surrender" the game knows no faction template (mdr_factions.txt).
$swaps = @(
	@{ file = '05_serbia.txt'; old = 'has_faction_template = faction_template_nato'; new = 'mdr_in_nato = yes' },
	@{ file = '05_serbia.txt'; old = 'has_faction_template = faction_template_csto'; new = 'mdr_in_csto = yes' },
	@{ file = '05_iraq.txt'; old = 'has_faction_template = faction_template_fao'; new = 'mdr_in_fao = yes' }
)

Add-Type -TypeDefinition @"
using System;
using System.Collections.Generic;
using System.Text;

public static class MdrFocusScan {
	public static Dictionary<string, double> X = new Dictionary<string, double>();
	public static Dictionary<string, string> Rel = new Dictionary<string, string>();
	// tree id -> focus ids defined inside it, and shared roots it references
	public static Dictionary<string, List<string>> TreeFocuses = new Dictionary<string, List<string>>();
	public static Dictionary<string, List<string>> TreeShared = new Dictionary<string, List<string>>();

	static List<string> Tokens(string text) {
		var t = new List<string>(); int i = 0, n = text.Length;
		while (i < n) {
			char c = text[i];
			if (c == '#') { while (i < n && text[i] != '\n') i++; continue; }
			if (char.IsWhiteSpace(c)) { i++; continue; }
			if (c == '{' || c == '}' || c == '=') { t.Add(c.ToString()); i++; continue; }
			if (c == '"') { int s = i++; while (i < n && text[i] != '"') i++; i++; t.Add(text.Substring(s, Math.Min(i, n) - s)); continue; }
			int b = i; while (i < n && !char.IsWhiteSpace(text[i]) && text[i] != '{' && text[i] != '}' && text[i] != '=' && text[i] != '#') i++;
			t.Add(text.Substring(b, i - b));
		}
		return t;
	}

	// Reads one block starting after its "{": returns top-level key = value pairs and the index after the closing "}".
	static int Block(List<string> t, int i, Action<string, string, int> onPair) {
		int depth = 1;
		while (i < t.Count && depth > 0) {
			if (t[i] == "{") { depth++; i++; continue; }
			if (t[i] == "}") { depth--; i++; continue; }
			if (i + 2 < t.Count && t[i + 1] == "=") {
				if (depth == 1) onPair(t[i], t[i + 2], i + 2);
				i += 2; continue;
			}
			i++;
		}
		return i;
	}

	static void ReadFocus(List<string> t, int open, List<string> into) {
		string id = null, rel = null; double x = 0;
		Block(t, open + 1, (k, v, at) => {
			if (k == "id") id = v;
			else if (k == "x") double.TryParse(v, System.Globalization.NumberStyles.Float, System.Globalization.CultureInfo.InvariantCulture, out x);
			else if (k == "relative_position_id") rel = v;
		});
		if (id == null) return;
		X[id] = x; if (rel != null) Rel[id] = rel;
		if (into != null) into.Add(id);
	}

	public static void Scan(string text) {
		var t = Tokens(text);
		for (int i = 0; i + 2 < t.Count; i++) {
			if (t[i + 1] != "=" || t[i + 2] != "{") continue;
			if (t[i] == "shared_focus") { ReadFocus(t, i + 2, null); continue; }
			if (t[i] != "focus_tree") continue;
			string treeId = null; var focuses = new List<string>(); var shared = new List<string>();
			int end = Block(t, i + 3, (k, v, at) => {
				if (k == "id") treeId = v;
				else if (k == "shared_focus" && v != "{") shared.Add(v);
				else if (k == "focus" && v == "{") ReadFocus(t, at, focuses);
			});
			if (treeId != null) { TreeFocuses[treeId] = focuses; TreeShared[treeId] = shared; }
			i = end - 1;
		}
	}

	public static double AbsX(string id) {
		double x = 0; int guard = 0;
		while (id != null && X.ContainsKey(id) && guard++ < 50) { x += X[id]; id = Rel.ContainsKey(id) ? Rel[id] : null; }
		return x;
	}

	static string Root(string id) {
		int guard = 0;
		while (Rel.ContainsKey(id) && guard++ < 50) id = Rel[id];
		return id;
	}

	// Rightmost absolute x of a tree, its own focuses and the shared branches it references.
	public static int MaxX(string tree) {
		double max = 0;
		foreach (var id in TreeFocuses[tree]) max = Math.Max(max, AbsX(id));
		var roots = new HashSet<string>(TreeShared[tree]);
		foreach (var id in X.Keys) if (roots.Contains(Root(id))) max = Math.Max(max, AbsX(id));
		return (int)Math.Ceiling(max);
	}
}
"@

$files = Get-ChildItem $src -Filter *.txt
foreach ($f in $files) { [MdrFocusScan]::Scan([IO.File]::ReadAllText($f.FullName)) }
$offsets = @()
foreach ($tree in ([MdrFocusScan]::TreeFocuses.Keys | Sort-Object)) {
	$offsets += "`t`toffset = { x = $([MdrFocusScan]::MaxX($tree) + 4) y = 0 trigger = { has_focus_tree = $tree } }"
}

# Copies with the one inserted line, checked against the original.
$copied = 0
foreach ($f in $files) {
	$orig = [IO.File]::ReadAllText($f.FullName)
	if ($orig -notmatch '(?m)^focus_tree = \{') { continue }
	$new = [regex]::Replace($orig, '(?m)^(focus_tree = \{[^\n]*\n)', { param($m) $m.Groups[1].Value + "$insert`n" })
	$mine = @($patches | Where-Object { $_.file -eq $f.Name })
	foreach ($fp in @($focusPatches | Where-Object { $_.file -eq $f.Name })) {
		foreach ($id in $fp.ids) {
			$start = $new.IndexOf("`n`tfocus = {`n`t`tid = $id ")
			if ($start -lt 0) { $start = $new.IndexOf("`n`tfocus = {`n`t`tid = $id`n") }
			if ($start -lt 0) { throw "Focus $id not found in $($f.Name)" }
			$ai = "ai_will_do = {`n"
			$at = $new.IndexOf($ai, $start)
			$nextFocus = $new.IndexOf("`n`tfocus = {`n", $start + 10)
			if ($at -lt 0 -or ($nextFocus -ge 0 -and $at -gt $nextFocus)) {
				# single-line form: ai_will_do = { base = 10 }
				$ai = "ai_will_do = { "
				$at = $new.IndexOf($ai, $start)
				if ($at -lt 0 -or ($nextFocus -ge 0 -and $at -gt $nextFocus)) { throw "Focus $id has no ai_will_do" }
				$oldText = $new.Substring($start, $at + $ai.Length - $start)
				$mine += @{ old = $oldText; new = $oldText + "modifier = { factor = 0 $($fp.mod) = yes } " }
				continue
			}
			$oldText = $new.Substring($start, $at + $ai.Length - $start)
			$mine += @{ old = $oldText; new = $oldText + "`t`t`t# Realpolitik: AI only, see mdr_triggers.txt`n`t`t`tmodifier = { factor = 0 $($fp.mod) = yes }`n" }
		}
	}
	foreach ($p in $mine) {
		if (([regex]::Matches($new, [regex]::Escape($p.old))).Count -ne 1) { throw "Patch for $($f.Name) no longer matches Millennium Dawn exactly once" }
		$new = $new.Replace($p.old, $p.new)
	}
	$words = @($swaps | Where-Object { $_.file -eq $f.Name })
	foreach ($s in $words) {
		if (-not $new.Contains($s.old)) { throw "Swap for $($f.Name) no longer found in Millennium Dawn" }
		$new = $new.Replace($s.old, $s.new)
	}
	$check = $new.Replace("$insert`n", '')
	foreach ($s in $words) { $check = $check.Replace($s.new, $s.old) }
	foreach ($p in $mine) { $check = $check.Replace($p.new, $p.old) }
	if ($check -ne $orig) { throw "Copy of $($f.Name) would differ from Millennium Dawn in more than the inserted line and the listed patches" }
	[IO.File]::WriteAllText((Join-Path $dst $f.Name), $new, $utf8)
	$copied++
}

# Positions of the branch: one offset per tree, written into the root focus between the markers.
$branch = Join-Path $dst 'mdr_demography.txt'
$text = [IO.File]::ReadAllText($branch)
$text = [regex]::Replace($text, '(?s)(\t\t# BEGIN offsets\n).*?(\t\t# END offsets)', { param($m) $m.Groups[1].Value + ($offsets -join "`n") + "`n" + $m.Groups[2].Value })
[IO.File]::WriteAllText($branch, $text, $utf8)
"$copied files copied, $([MdrFocusScan]::TreeFocuses.Count) trees, $($offsets.Count) offsets"

# Keep the scroll area of every tree tight: the branch goes right of narrow trees and below wide ones.
python "$PSScriptRoot\bajar_conjuntas.py"
python "$PSScriptRoot\make_generico.py" --gancho
python "$PSScriptRoot\demografia_offsets.py"
python "$PSScriptRoot\panel_continuo.py"
