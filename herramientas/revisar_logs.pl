# Reads the game's logs after playing and writes herramientas/informe_logs.txt: our errors grouped by system,
# the in-game diagnostic results (MDR DIAG lines) and whether the game log ends cleanly.
# Run from the mod folder: perl herramientas/revisar_logs.pl
use strict; use warnings;
my $LOGS = $ENV{MDR_LOGS} // '../../logs';   # MDR_LOGS and MDR_OUT: to try the report on other logs
sub slurp { open my $h, '<:raw', $_[0] or return ''; local $/; my $t = <$h>; close $h; $t // '' }

my $err = slurp("$LOGS/error.log");
my $game = slurp("$LOGS/game.log");
my (%ours, %copy, %md, %base, %known); my $total = 0;

# Things that look like errors and are not.
my @false = (
	[qr/Unexpected token: context_type/, 'context_type en ventanas de Diplomacia: Millennium Dawn avisa que es falso'],
	[qr/Invalid supported_version/, 'supported_version en los .mod: el mismo aviso da Millennium Dawn'],
	[qr/Unknown promotion "mdr_pow_\d+"/, 'Filas vacias de prisioneros antes de capturar a alguien'],
	[qr/add_resource can't be called from a history file/, 'add_resource en la carga (inicio de 2020): a proposito, la economia de 2020 ya pone la produccion'],
	[qr/into small portrait does not exist/, 'retratos sin version chica (no se nota en el juego)'],
);
my %sys = (
	mdr_ammo=>'Municion', mdr_food=>'Comida', mdr_wheat=>'Comida', mdr_cropland=>'Comida', mdr_fertilizer=>'Comida',
	mdr_uranium=>'Uranio', mdr_rare_earth=>'Tierras raras', mdr_ree=>'Tierras raras', mdr_buildings=>'Edificios',
	mdr_climate=>'Clima', mdr_pollution=>'Clima', mdr_society=>'Sociedad', mdr_civil=>'Leyes civiles', mdr_retire=>'Leyes civiles', mdr_media=>'Ley de medios',
	mdr_economy=>'Economia', mdr_economic=>'Economia', mdr_shock=>'Shocks', mdr_trade=>'Comercio', mdr_strait=>'Estrechos', mdr_disaster=>'Desastres',
	mdr_covid=>'COVID', mdr_treat=>'Tratados', mdr_military=>'Militar', mdr_nuclear=>'Nuclear',
	mdr_pow=>'Prisioneros', mdr_prison=>'Prisioneros', mdr_sale=>'Venta de barcos', mdr_ship=>'Venta de barcos', mdr_sell=>'Venta de barcos',
	mdr_space=>'Espacio', mdr_org=>'Organizaciones', mdr_bri=>'Organizaciones', mdr_afu=>'Organizaciones', mdr_gcc=>'Organizaciones', mdr_sco=>'Organizaciones', mdr_ase=>'Organizaciones', mdr_arl=>'Organizaciones', mdr_alert=>'Alertas', mdr_demo=>'Demografia', mdr_diag=>'Diagnostico', mdr_arctic=>'Mapa', mdr_rule=>'Reglas', mdr_ai=>'IA', mdr_dpais=>'Paises: prueba automatica',
);
sub system_of { my $l = shift; for my $k (sort { length $b <=> length $a } keys %sys) { return $sys{$k} if $l =~ /\b$k/i; } 'Otros de Realpolitik' }

for my $l (split /\r?\n/, $err) {
	next unless $l =~ /\S/; $total++;
	(my $m = $l) =~ s/^\[[^\]]*\](?:\[[^\]]*\])?(?:\[[^\]]*\])?:?\s*//;
	my $hit = 0;
	for my $f (@false) { if ($m =~ $f->[0]) { $known{$f->[1]}++; $hit = 1; last } }
	next if $hit;
	if ($m =~ /mdr_|MDR_|Realpolitik|MD_Realismo/) { $ours{system_of($m)}{$m}++ }
	elsif ($m =~ m{((?:common|events|interface|localisation|gfx)/[^\s:"]+?\.\w+)} && -e $1) { $copy{$m}++ }
	elsif ($m =~ m{common/|events/|interface/|localisation/|gfx/}) { $md{$m}++ }
	else { $base{$m}++ }
}

my @out;
my $ours_n = 0; $ours_n += scalar keys %{$ours{$_}} for keys %ours;
push @out, "Informe de registros", "error.log: $total lineas. Nuestras (distintas): $ours_n. En copias de MD: ".scalar(keys %copy).". De MD o del juego: ".(scalar(keys %md) + scalar(keys %base)).".", '';

# What entered in 1.2.8, one line per feature (revisar_128.py): first of all in the report.
push @out, grep { length } split /\r?\n/, qx(python herramientas/revisar_128.py "$LOGS");
push @out, '';

# How the session ended.
my @tail = split /\r?\n/, $game; my $last = $tail[-1] // '';
push @out, "Ultima linea de game.log: ".substr($last,0,120);
my ($crash) = sort { -M $a <=> -M $b } grep { -d } glob("$LOGS/../crashes/*");
push @out, "ATENCION: el juego se cerro de golpe en esta sesion: $crash" if $crash && -e "$LOGS/game.log" && -M $crash <= -M "$LOGS/game.log";
push @out, '';

# Speed: game days per real minute, from the timestamps of game.log ([hh:mm:ss][yyyy.mm.dd.hh]). Pauses count as slow time.
{
	my (%first, @months, $prev, $wrap);
	my $late = $game =~ /MDR 2020 FIN/;   # loading a 2020 start logs the history since 2000
	for my $l (@tail) {
		next unless $l =~ /^\[(\d+):(\d+):(\d+)\]\[(\d+)\.(\d+)\.(\d+)\.\d+\]/;
		next if $late && $4 < 2020;
		my $s = $1*3600 + $2*60 + $3;
		$wrap += 86400 if defined $prev && $s < $prev - 3600;
		$prev = $s;
		my $m = "$4.$5";
		my $day = ($4*12 + $5)*30.44 + $6;
		push @months, $m unless exists $first{$m};
		$first{$m} //= [$s + ($wrap // 0), $day];
	}
	if (@months > 2) {
		push @out, "Velocidad (dias de juego por minuto real; las pausas cuentan como lentitud):";
		for my $i (0 .. $#months - 1) {
			my ($a, $b) = ($first{$months[$i]}, $first{$months[$i+1]});
			my $min = ($b->[0] - $a->[0]) / 60;
			push @out, sprintf("  %s: %.1f", $months[$i], $min > 0 ? ($b->[1] - $a->[1]) / $min : 0);
		}
		my ($a, $b) = ($first{$months[0]}, $first{$months[-1]});
		my $min = ($b->[0] - $a->[0]) / 60;
		push @out, sprintf("  Promedio: %.1f dias por minuto", $min > 0 ? ($b->[1] - $a->[1]) / $min : 0), '';
	}
}

# 2020 start: map, peace and countries (mdr_scenario_2020.txt), at the start, one hour in, and 30 and 130 days later.
if (my @y = grep { /MDR 2020 (OK|FALLA|DATO|FIN)/ } @tail) {
	my $runs = grep { /MDR 2020 FIN/ } @y; my @bad = grep { /MDR 2020 (FALLA|DATO)/ } @y;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	push @out, "== Inicio de 2020: $runs controles, ".scalar(grep { /FALLA/ } @bad)." fallas", (map { "  $_" } @bad), '';
}

# 2020 start: leaders, parties, elections and focuses (mdr_2020_politics.txt), at the start, one hour in and 30 days later.
if (my @y = grep { /MDR 2020 POL (OK|FALLA|FIN)/ } @tail) {
	my $runs = grep { /POL FIN/ } @y; my %seen; my @bad = grep { /POL FALLA/ } @y;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	push @out, "== Politica de 2020: $runs controles, ".scalar(@bad)." fallas", (map { "  $_" } grep { !$seen{$_}++ } @bad), '';
}

# 2020 start: factions and organisations (mdr_2020_factions.txt).
if (my @y = grep { /MDR 2020 FAC (OK|FALLA|AVISO|FIN)/ } @tail) {
	my $runs = grep { /FAC FIN/ } @y; my %seen; my @bad = grep { /FAC FALLA/ } @y; my @note = grep { /FAC AVISO/ } @y;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad, @note; s/^.*?(?=MDR 2020)// for @bad, @note;
	push @out, "== Facciones de 2020: $runs controles, ".scalar(@bad)." fallas", (map { "  $_" } grep { !$seen{$_}++ } @bad, @note), '';
}

# Inicio de 2020: espiritus nacionales (espiritus_2020.py)
if (my @y = grep { /MDR 2020 ESP (OK|FALLA|FIN)/ } @tail) {
	my $runs = grep { /ESP FIN/ } @y; my %seen; my @bad = grep { /ESP FALLA/ } @y;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	push @out, "== Espiritus de 2020: $runs controles, ".scalar(@bad)." fallas", (map { "  $_" } grep { !$seen{$_}++ } @bad), '';
}

# Inicio de 2020: tecnologias, agencias y leyes (make_2020_tech.py)
if (my @y = grep { /MDR 2020 TEC (OK|FALLA|FIN)/ } @tail) {
	my @bad = grep { /MDR 2020 TEC FALLA/ } @y; my $ok = grep { /MDR 2020 TEC OK/ } @y; my $runs = grep { /MDR 2020 TEC FIN/ } @y;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	push @out, "== Inicio de 2020, tecnologias y agencias: $runs controles, $ok paises bien, ".scalar(@bad)." fallas", (map { "  $_" } @bad), '';
}

# Inicio de 2020: economia (make_2020_economy.py)
if (my @e = grep { /MDR 2020 ECO (OK|FALLA|DETALLE|MUNDO|FIN)/ } @tail) {
	my @bad = grep { /MDR 2020 ECO (FALLA|DETALLE)/ } @e; my $n = grep { /FALLA/ } @bad; my $ok = grep { /MDR 2020 ECO OK/ } @e; my @sum = grep { /MDR 2020 ECO (MUNDO|FIN)/ } @e;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad, @sum;
	push @out, "== Inicio de 2020, economia: $ok paises bien, $n fallas", (map { "  $_" } @sum, @bad), '';
}

# Inicio de 2020: lo ya ocurrido y el COVID (make_2020_past.py)
if (my @v = grep { /MDR 2020 ORG / } @tail) { s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @v; push @out, "== Organizaciones regionales en el inicio de 2020", (map { "  $_" } @v), ''; }
if (my @p = grep { /MDR 2020 PAS (OK|FALLA|MUNDO|FIN)/ } @tail) {
	my @bad = grep { /MDR 2020 PAS FALLA/ } @p; my $ok = grep { /MDR 2020 PAS OK/ } @p; my @sum = grep { /MDR 2020 PAS (MUNDO|FIN)/ } @p;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad, @sum;
	push @out, "== Inicio de 2020, pasado y COVID: $ok controles bien, ".scalar(@bad)." fallas", (map { "  $_" } @sum, @bad), '';
}

if (my @y = grep { /MDR 2020 EJE (OK|FALLA|FIN)/ } @tail) {
	my @bad = grep { /MDR 2020 EJE FALLA/ } @y; my $ok = grep { /MDR 2020 EJE OK/ } @y; my $runs = grep { /MDR 2020 EJE FIN/ } @y;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	push @out, "== Inicio de 2020, ejercito: $runs controles, $ok paises bien, ".scalar(@bad)." fallas", (map { "  $_" } @bad), '';
}

if (my @y = grep { /MDR 2020 MAR (OK|FALLA|FIN)/ } @tail) {
	my @bad = grep { /MDR 2020 MAR FALLA/ } @y; my $ok = grep { /MDR 2020 MAR OK/ } @y; my $runs = grep { /MDR 2020 MAR FIN/ } @y;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	push @out, "== Inicio de 2020, marina y aviacion: $runs controles, $ok paises bien, ".scalar(@bad)." fallas", (map { "  $_" } @bad), '';
}

# Every vote of ours that closed, in any game (make_un_votes.py).
if (my @v = grep { /MDR ONU (ga|sc)/ } @tail) { s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @v; push @out, "== Votaciones de la ONU por crisis (41-46 Asamblea, 31-34 Consejo)", (map { "  $_" } @v), ''; }

# Inicio de 2020: sucesos y diplomacia (make_2020_after.py)
if (my @e = grep { /MDR 2020 SUC (OK|FALLA|SALTEADO|ELEGIDO|FIN)/ } @tail) {
	my $ok = grep { /MDR 2020 SUC OK/ } @e; my @bad = grep { /MDR 2020 SUC (FALLA|SALTEADO|ELEGIDO)/ } @e; my @fin = grep { /MDR 2020 SUC FIN/ } @e;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad, @fin;
	push @out, "== Inicio de 2020, sucesos: $ok bien", (map { "  $_" } @fin, @bad), '';
}

# In-game diagnostic.
my @diag = grep { /MDR DIAG/ } @tail;
# Newest systems (make_diag_recientes.py) and, in 2020, whether Russia arrives ready at its war: they do not need the long run below.
for my $q (['Recientes', 'Lo mas nuevo (make_diag_recientes.py)', '', ''], ['Ultimatums', 'Ultimatums historicos, cambios de gobierno', '', ''], ['Rusia', 'Rusia antes de Ucrania (2020, noviembre de 2021 a febrero de 2022)', '', '']) {
	my ($k, $t, $end, $hint) = @$q; my @u = grep { /MDR DIAG (OK|FALLA|INFO) $k:/ } @diag or next;
	my @bad = grep { /FALLA $k:/ } @u; my @inf = grep { /INFO $k:/ } @u; my $fin = !$end || grep { /$end/ } @diag;
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad, @inf;
	push @out, "== $t: ".scalar(grep { /OK $k:/ } @u)." bien, ".scalar(@bad)." fallas".($fin ? '' : ", SIN TERMINAR ($hint)"), (map { "  $_" } @bad, @inf), '';
}
# War AI: both starts, so it does not depend on the long run below.
	{ my @u = grep { /MDR DIAG (OK|FALLA|AVISO|PRUEBA) IA:|MDR DIAG IA FIN/ } @diag; my @bad = grep { /(FALLA|AVISO) IA:/ } @u; my ($g) = grep { /IA FIN/ } reverse @u; my $forced = grep { /PRUEBA IA:/ } @u;
	  s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	  push @out, "== IA de guerra (make_diag_ia.py): ".(!@u ? "no empezo (dia 20)" : scalar(grep { /OK IA:/ } @u)." bien, ".scalar(grep { /FALLA/ } @bad)." fallas, ".scalar(grep { /AVISO/ } @bad)." avisos".($g ? "" : $forced ? ", SIN TERMINAR (dejar correr hasta el dia 155)" : ", la guerra de prueba es el dia 147 del inicio de 2000")), map { "  $_" } @bad; }
push @out, '';
# Automatic mode: the whole session, not just the last run. Same message on other days counts once.
my @auto = grep { /MDR DIAG (FALLA|AVISO|PRUEBA|AUTO)/ } @diag;
if (grep { /MDR DIAG AUTO/ } @auto) {
	my (%n, @order);
	for (@auto) { (my $m = $_) =~ s/^\[[^\]]*\]\[[^\]]*\]:\s*//; my $k = $m; $k =~ s/\s*\[?\d{1,2} \w+,? \d{4}\]?.*$// if $k =~ /FALLA|AVISO/; push @order, $k unless $n{$k}++; }
	my @fa = grep { /FALLA/ } @order; my @av = grep { /AVISO/ } @order; my @pr = grep { /PRUEBA|AUTO/ } @order;
	my ($runs) = scalar grep { /MDR DIAG FIN/ } @diag;
	{ my ($g) = grep { /MDR DIAG GUERRAS FIN/ } reverse @diag; my $any = grep { /PRUEBA Guerras/ } @diag;
	  push @out, "== Guerras y OTAN forzadas: ".($g ? do { (my $x = $g) =~ s/^\[[^\]]*\]\[[^\]]*\]:\s*//; $x } : $any ? "SIN TERMINAR (dejar correr hasta el dia 300)" : "no empezaron (dia 238 del inicio de 2000)"); }
	{ my @u = grep { /MDR DIAG (OK|FALLA|PRUEBA) ONU|MDR DIAG ONU FIN/ } @diag; my @bad = grep { /FALLA ONU/ } @u; my ($g) = grep { /ONU FIN/ } reverse @u;
	  s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	  push @out, "== Votaciones de la ONU (make_un_votes.py): ".(!@u ? "no empezaron (dia 12 del inicio de 2000)" : scalar(grep { /OK ONU/ } @u)." bien, ".scalar(@bad)." fallas".($g ? "" : ", SIN TERMINAR (dejar correr hasta el dia 146)")), map { "  $_" } @bad; }
	{ my @u = grep { /MDR DIAG (OK|FALLA|PRUEBA) Novedades|MDR DIAG NOVEDADES FIN/ } @diag; my @bad = grep { /FALLA Novedades/ } @u; my ($g) = grep { /NOVEDADES FIN/ } reverse @u;
	  s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	  push @out, "== Novedades de la 1.2.7 (make_diag_novedades.py): ".(!@u ? "no empezaron (dia 2)" : scalar(grep { /OK Novedades/ } @u)." bien, ".scalar(@bad)." fallas".($g ? "" : ", SIN TERMINAR (dejar correr hasta el dia 162)")), map { "  $_" } @bad; }
	{ my @u = grep { /MDR DIAG (OK|FALLA) Gore|MDR DIAG GORE FIN/ } @diag; my @bad = grep { /FALLA Gore/ } @u; my ($g) = grep { /GORE FIN/ } reverse @u;
	  s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	  push @out, "== Eleccion de 2000 y Al Gore (make_gore.py): ".(!@u ? "no empezo (dia 300 del inicio de 2000)" : scalar(grep { /OK Gore/ } @u)." bien, ".scalar(@bad)." fallas".($g ? "" : ", SIN TERMINAR")), map { "  $_" } @bad; }
	{ my @u = grep { /MDR DIAG (OK|FALLA|PRUEBA) Organizaciones|MDR DIAG ORGANIZACIONES FIN/ } @diag; my @bad = grep { /FALLA Organizaciones/ } @u; my ($g) = grep { /ORGANIZACIONES FIN/ } reverse @u;
	  s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @bad;
	  push @out, "== Organizaciones regionales (make_orgs.py): ".(!@u ? "no empezaron (dia 236 del inicio de 2000)" : scalar(grep { /OK Organizaciones/ } @u)." bien, ".scalar(@bad)." fallas".($g ? "" : ", SIN TERMINAR (dejar correr hasta el dia 237)")), map { "  $_" } @bad; }
	push @out, "== Modo automatico: $runs controles completos, ".scalar(@fa)." fallas distintas, ".scalar(@av)." avisos distintos";
	push @out, "-- Fallas (xN = cuantas veces se repitio)", (map { "  x$n{$_}  $_" } @fa), '' if @fa;
	push @out, "-- Avisos (pueden ser casualidad; mirarlos)", (map { "  x$n{$_}  $_" } @av), '' if @av;
	my %det; for (@diag) { next unless /DETALLE (.+?): (.+?)(?: suma ([\d.]+))?\s*$/; $det{$1}{$2}[0]++; $det{$1}{$2}[1] = $3 }
	push @out, "-- Que paises (controles en que aparecen)", (map { my $k = $_; "  $k: ".join(', ', map { my $d = $det{$k}{$_}; "$_ x$d->[0]".(defined $d->[1] ? " (suma $d->[1])" : '') } sort { $det{$k}{$b}[0] <=> $det{$k}{$a}[0] } keys %{$det{$k}}) } sort keys %det), '' if %det;
	push @out, "-- Pruebas que corrieron", (map { "  $_" } @pr), '';
}
if (@diag) {
	my $st = 0; for my $i (0..$#diag) { $st = $i if $diag[$i] =~ /MDR DIAG INICIO/; }
	@diag = @diag[$st..$#diag];
	my @f = grep { /MDR DIAG FALLA/ } @diag; my @ok = grep { /MDR DIAG OK/ } @diag; my @info = grep { /MDR DIAG INFO/ } @diag;
	push @out, "== Autodiagnostico del juego (ultima corrida): ".scalar(@ok)." OK, ".scalar(@f)." FALLA";
	s/^\[[^\]]*\]\[[^\]]*\]:\s*// for @f, @info;
	push @out, (map { "  $_" } @f), '';
	push @out, "-- Datos", (map { "  $_" } @info), '' if @info;
}
else { push @out, "== Autodiagnostico: no se corrio en esta sesion (corre solo con la regla Activado).", ''; }

# Coverage: which options of our own events ran in this session, and which never did. The trees are counted below, with their forced run.
{
	my (%ran, %na); for (@tail) { $ran{$1}++ if /: ?(mdr_\w+\.\d+(?:\.\w+)?) executed/; if (/MDR OPCION (\S+) no corresponde/) { $na{$1}++ } elsif (/MDR OPCION (\S+)/) { $ran{$1}++ } }
	my $fin = grep { /MDR DIAG OPCIONES FIN/ } @tail; my $any = grep { /MDR OPCION / } @tail;
	my ($all, $done, @rows) = (0, 0);
	for my $f (sort glob('events/mdr_*events.txt')) {
		next if $f =~ /diag|argentina|mongolia|pakistan|mexico|taiwan|sudafrica|vietnam|filipinas/;
		my %o = map { $_ => 1 } slurp($f) =~ /: (mdr_\w+\.\d+(?:\.\w+)?) executed/g; my @o = sort keys %o or next;
		my @no = map { $na{$_} ? "$_(no corresponde)" : $_ } grep { !$ran{$_} } @o; $all += @o; $done += @o - @no; (my $n = $f) =~ s{events/mdr_|_events\.txt}{}g;
		push @rows, sprintf("  %-22s %3d de %3d", $n, @o - @no, scalar @o).(@no ? "   sin correr: ".join(' ', @no) : '');
	}
	push @out, "== Cobertura de nuestros eventos: $done de $all opciones corrieron".($fin ? ", con la corrida forzada completa" : $any ? ", corrida forzada SIN TERMINAR (dejar correr hasta el dia 305)" : "; la corrida forzada no empezo (dia 301 del inicio de 2000)"), @rows, '';
	# Errors inside the forced options: every option is one line of that file.
	my @lin = split /\n/, slurp('events/mdr_diag_opciones_events.txt'); my %e;
	for my $l (split /\r?\n/, $err) {
		next unless $l =~ m{mdr_diag_opciones_events\.txt}; my $ln = $l =~ /line\s*:?\s*(\d+)|\.txt:(\d+)/ ? ($1 // $2) : 0;
		my ($id) = ($lin[$ln - 1] // '') =~ /MDR OPCION ([^\s"]+)/; (my $m = $l) =~ s/^(?:\[[^\]]*\])+:?\s*//; $e{($id // "linea $ln").": ".substr($m, 0, 200)}++;
	}
	push @out, "  -- Errores al forzar opciones (mirar si fallan tambien en su situacion normal)", (map { "    x$e{$_}  $_" } sort keys %e), '' if %e;
}

# Countries with a tree of our own. Forced run (make_diag_countries.py): what had to run against what ran, and the errors of each one with
# the focus or event they belong to. Before it, or without it: which roads the AI took by itself, and whether any is an alternative one.
{
	my %c = (argentina=>'ARG', mongolia=>'MON', pakistan=>'PAK', mexico=>'MEX', taiwan=>'TAI', sudafrica=>'SAF', vietnam=>'VIE', filipinas=>'PHI', generico=>'COL');
	my ($forced, $done) = (0, 0); my (%before, %after, %opt, %na, @bad, $lastp);
	for my $l (@tail) {
		$forced = 1 if $l =~ /MDR PAIS INICIO/; $done++ if $l =~ /MDR PAIS FIN/;
		$lastp = $l if $l =~ /MDR PAIS|Focus mdr_/;
		if ($l =~ /Focus (mdr_\w+)/) { $forced ? $after{$1}++ : ($before{$1} //= ($l =~ /^\[[^\]]*\]\[(\d+\.\d+)/ ? $1 : '?')) }
		if ($l =~ /MDR PAIS opcion (\S+) no corresponde/) { $na{$1}++ } elsif ($l =~ /MDR PAIS opcion (\S+)/) { $opt{$1}++ }
		$opt{$1}++ if $l =~ /MDR OPCION (mdr_genx\.\S+)$/;   # the generic tree's events are forced with all the others (make_diag_opciones.py)
		if ($l =~ /(MDR PAIS FALLA .*)/) { push @bad, $1 }
	}
	my $plan = slurp('common/scripted_effects/mdr_diag_countries.txt') . slurp('events/mdr_diag_countries_events.txt');
	my %inplan = map { $_ => 1 } $plan =~ /complete_national_focus = (mdr_\w+)/g;
	my %block;   # file -> [line, id] of every focus and event
	push @out, "== Paises con arbol propio: ".($forced ? "corrida automatica".($done >= keys %c ? ' completa' : " SIN TERMINAR ($done de ".(keys %c)." paises; dejar correr hasta el dia 235)") : "la corrida automatica no empezo (regla de diagnostico, dia 163)");
	push @out, "  Ultima prueba antes del cierre: ".substr($lastp, 0, 160) if $crash && $forced && $lastp && -e "$LOGS/game.log" && -M $crash <= -M "$LOGS/game.log";
	my %path = map { /MDR CAMINO (\w+) (\w+)/ ? ($1 => $2) : () } @tail;   # game rule of herramientas/caminos_ia.py
	for my $n (sort keys %c) {
		my @files = ("common/national_focus/mdr_$n.txt", glob("events/mdr_${n}*events.txt"));
		my $tree = slurp($files[0]); my (@ids, %alt);
		for my $b (split /\n(?:\tfocus|shared_focus) = \{/, $tree) { my ($i) = $b =~ /^\r?\n\t{1,2}id = (\w+)/ or next; push @ids, $i; $alt{$i} = 1 if $b =~ /ai_will_do = \{.*mdr_ai_hist_war_blocked/s; }
		my %where;
		for my $f (@files) { my $i = 0; for (split /\n/, slurp($f)) { $i++; push @{$block{$f}}, [$i, $1] if /^\t{1,2}id = ([\w.]+)/; } }
		my (%e, $en);
		for my $l (split /\r?\n/, $err) {
			my ($f) = $l =~ m{((?:common/national_focus|events|common/ideas|common/scripted_effects|common/scripted_triggers)/mdr_$n\w*\.txt)} or next;
			my ($ln) = $l =~ /line\s*:?\s*(\d+)|\.txt:(\d+)/ ? ($1 // $2) : 0; my $id = '';
			for (@{$block{$f} // []}) { last if $_->[0] > $ln; $id = $_->[1] }
			(my $m = $l) =~ s/^(?:\[[^\]]*\])+:?\s*//; $e{($id ? "$id: " : '').$m}++; $en++;
		}
		my $line = sprintf "  %-10s %d enfoques", $n, scalar @ids;
		if ($forced) {
			my @miss = grep { !$after{$_} && !$before{$_} } @ids; my @stale = grep { !$inplan{$_} } @ids;
			my %o = map { $_ => 1 } join("\n", map { slurp($_) } @files[1..$#files]) =~ /\n\t\tname = (mdr_\w+\.\d+\.\w+)/g;
			my @om = grep { !$opt{$_} && !$na{$_} && $plan =~ /\Q$_\E / } sort keys %o;
			push @out, "$line, ".(@ids - @miss)." corrieron; ".scalar(keys %o)." opciones, ".(scalar(grep { $opt{$_} } keys %o))." corrieron, ".(scalar(grep { $na{$_} && !$opt{$_} } keys %o))." no correspondian; ".scalar(keys %e)." errores distintos";
			push @out, "    Enfoques que NO corrieron: ".join(' ', @miss) if @miss;
			push @out, "    Opciones que NO corrieron: ".join(' ', @om) if @om;
			push @out, "    El arbol cambio: volver a correr python herramientas/make_diag_countries.py" if @stale;
		}
		else { push @out, "$line; ".scalar(keys %e)." errores distintos" }
		push @out, map { "    ERROR x$e{$_}  ".substr($_, 0, 220) } sort keys %e;
		my @own = grep { $before{$_} } @ids; my @odd = grep { $alt{$_} } @own;
		push @out, "    Sin forzar: ".scalar(@own)." enfoques tomados en la partida".(@odd ? "; caminos ALTERNATIVOS (".($path{$c{$n}} ? "la regla de partida eligio $path{$c{$n}}" : "normal si lo juega una persona, raro en la IA")."): ".join(' ', map { "$_ ($before{$_})" } @odd) : ", ninguno alternativo") if @own;
	}
	# Errors inside the batches: every option is one line of that file, so the line says which one it was.
	my @lot = split /\n/, slurp('events/mdr_diag_countries_events.txt'); my %le;
	for my $l (split /\r?\n/, $err) {
		next unless $l =~ /mdr_diag_countries/; my $ln = $l =~ /line\s*:?\s*(\d+)|\.txt:(\d+)/ ? ($1 // $2) : 0;
		my ($id) = ($lot[$ln - 1] // '') =~ /(?:opcion|enfoque|complete_national_focus =) (mdr_[\w.]+)/;
		(my $m = $l) =~ s/^(?:\[[^\]]*\])+:?\s*//; $le{($id ? "$id: " : '').$m}++;
	}
	push @out, map { "    ERROR en un lote x$le{$_}  ".substr($_, 0, 220) } sort keys %le;
	my %u; push @out, map { "    $_" } grep { !$u{$_}++ } @bad;
	push @out, '';
}

# AI at war (MDR AI lines, monthly with the diagnostics rule): first and last month per country.
my (%war, @worder, %stance, %rule, %prev, %emp, @wrong, @clean);
for (grep { /MDR AI guerra/ } @tail) {
	my ($who) = /:\s*([^:]+?):\s*MDR AI guerra/ or next;
	my ($date) = /(\d{1,2} \w+,? \d{4})/;
	my %v = /(\w+) (-?[\d.]+)/g;
	push @worder, $who unless $war{$who};
	my $w = $war{$who} //= { first => {%v}, from => $date // '?', n => 0, cas => 0, short => 0 };
	$w->{last} = {%v}; $w->{to} = $date // '?'; $w->{n}++;
	$w->{cas} += $v{bajas_mes_k} // 0;
	$w->{short} = $v{escasez} if ($v{escasez} // 0) > $w->{short};
	$stance{$v{postura}}++ if defined $v{postura};
	if (defined $v{postura} && $date =~ /(February|March|April|May),? 2000/) { $clean[0]++; $clean[1] += $v{postura} == 4 || $v{postura} == 5; $clean[2] += $v{bajas_mes_k}; }
	# The stance has to agree with the numbers of its own line (mdr_war_ai.txt). 9 = no strength yet, or a player.
	if (defined $v{postura} && $v{postura} != 9) {
		my $w = $v{escasez} == 3 ? 0 : ($v{escasez} == 2 || $v{rendicion} >= 33) ? 1 : ($v{enemigos} < 0.63 && $v{combustible} > 0.2) ? 4 : ($v{enemigos} < 0.87 && $v{combustible} > 0.2) ? 5 : $v{bando} > 1.43 ? 3 : $v{bando} < 0.57 ? 1 : 2;
		my $edge = grep { abs($_) < 0.011 } $v{enemigos} - 0.63, $v{enemigos} - 0.87, $v{combustible} - 0.2, $v{bando} - 1.43, $v{bando} - 0.57;
		push @wrong, "$who ($date): postura $v{postura}, por sus numeros es $w" if $w != $v{postura} && !$edge && abs($v{rendicion} - 33) > 1;
	}
	# Undefended fronts: did the country gain states by the next month?
	if (my $p = $prev{$who}) {
		my $k = $p->{frente} ? ($p->{vacios} / $p->{frente} > 0.57 ? 'vacio' : 'defendido') : undef;
		if ($k) { $emp{$k}[0]++; $emp{$k}[1]++ if $v{estados} > $p->{estados}; $emp{$k}[2]++ if $v{estados} < $p->{estados}; }
	}
	$prev{$who} = defined $v{frente} ? {%v} : undef;
	if (defined $v{armas}) {
		$rule{'primer golpe'}++ if $v{golpe}; $rule{'su tierra primero'}++ if $v{casa}; $rule{'ayuda a un aliado'}++ if $v{ayuda};
		$rule{'recibe ayuda'}++ if $v{ayudantes}; $rule{'pocas armas (menos de 57%)'}++ if $v{armas} < 57;
		$rule{'marina fuerte'}++ if $v{marina} > 1.7; $rule{'marina debil'}++ if $v{marina} > 0 && $v{marina} < 0.43;
	}
}
if (@worder) {
	push @out, "== IA en guerra: ".scalar(@worder)." paises (meses, divisiones y estados al inicio -> al final, bajas en miles, bajas por estado ganado)";
	for my $c (@worder) {
		my $w = $war{$c}; my ($f, $l) = ($w->{first}, $w->{last});
		my $gain = ($l->{estados} // 0) - ($f->{estados} // 0);
		my $per = $gain > 0 ? sprintf('%.1f', $w->{cas} / $gain) : '-';
		push @out, sprintf "  %-22s %3d meses (%s a %s)  div %s->%s  estados %s->%s  bajas %.1f  por estado %s  territorio %s%%  rendicion %s%%  enemigos %s  bando %s  peor escasez %d",
			substr($c,0,22), $w->{n}, $w->{from}, $w->{to}, $f->{div} // '?', $l->{div} // '?', $f->{estados} // '?', $l->{estados} // '?',
			$w->{cas}, $per, $l->{territorio} // '?', $l->{rendicion} // '?', $l->{enemigos} // '?', $l->{bando} // '?', $w->{short};
	}
	if (%stance) {
		my @n = ([4, 'arrolladora'], [5, 'empuja con cuidado'], [3, 'ventaja'], [2, 'pareja'], [1, 'aguantar'], [0, 'sin municion'], [9, 'decide el motor']);
		my $all = 0; $all += $_ for values %stance;
		push @out, "  Posturas (meses de guerra de todos los paises): ".join(', ', map { sprintf "%s %d (%.0f%%)", $_->[1], $stance{$_->[0]}, 100 * $stance{$_->[0]} / $all } grep { $stance{$_->[0]} } @n);
	}
	if (%stance) {
		my $n = 0; $n += $_ for values %stance;
		my $hold = 100 * ($stance{1} // 0) / $n;
		# January to June of 2000, before the forced wars and trees: how much it really fights. Old games: 24 to 27% and 0.12 to 0.14.
		push @out, sprintf("  %s  ordena atacar en %.0f%% de los meses de guerra hasta mayo de 2000 (antes 24 a 27%%) y pierde %.2f mil hombres por mes (antes 0.12 a 0.14)", $clean[1] / $clean[0] >= 0.2 ? 'BIEN ' : 'MIRAR', 100 * $clean[1] / $clean[0], $clean[2] / $clean[0]) if $clean[0];
		push @out, sprintf("  %s  la IA aguanta sin avanzar %.0f%% de sus meses de guerra (antes 52 a 73%%; se busca menos de 45%%)", $hold < 45 ? 'BIEN ' : 'MIRAR', $hold);
		push @out, @wrong ? ("  FALLA  posturas que no coinciden con sus numeros: ".scalar(@wrong), map { "    $_" } @wrong[0 .. ($#wrong > 9 ? 9 : $#wrong)]) : "  BIEN   todas las posturas coinciden con sus numeros";
	}
	for my $k ('vacio', 'defendido') { push @out, sprintf("  Frente %s: %d meses, gano estados en %d y perdio en %d", $k, $emp{$k}[0], $emp{$k}[1] // 0, $emp{$k}[2] // 0) if $emp{$k}; }
	push @out, "  Reglas activas (meses de guerra): ".join(', ', map { "$_ $rule{$_}" } sort keys %rule) if %rule;
	push @out, map { "  ".substr($_, 0, 200) } grep { /MDR AI (ayuda a|conquista demasiado|termina la coalicion|pide la paz|acepta la paz)/ } @tail;
	push @out, '';
}
else { push @out, "== IA en guerra: no hay lineas MDR AI (hace falta la regla de diagnostico y alguna guerra).", ''; }

for my $s (sort keys %ours) {
	push @out, "== $s (".scalar(keys %{$ours{$s}}).")";
	push @out, map { "  x$ours{$s}{$_}  ".substr($_,0,190) } sort { $ours{$s}{$b} <=> $ours{$s}{$a} } keys %{$ours{$s}};
	push @out, '';
}
if (%known) { push @out, "== Avisos conocidos, no son errores"; push @out, map { "  x$known{$_}  $_" } sort keys %known; push @out, ''; }
if (%copy) { push @out, "== En archivos de MD que copiamos (mirar si tambien pasa en el original)"; push @out, map { "  x$copy{$_}  ".substr($_,0,170) } sort { $copy{$b} <=> $copy{$a} } keys %copy; push @out, ''; }
my @mdl = sort { $md{$b} <=> $md{$a} } keys %md;
push @out, "== De Millennium Dawn o del juego (las 25 mas repetidas; no son nuestras salvo que digan lo contrario)";
push @out, map { "  x$md{$_}  ".substr($_,0,170) } grep { defined } @mdl[0..24];
open my $o, '>:raw', $ENV{MDR_OUT} // 'herramientas/informe_logs.txt' or die; print $o join("\n",@out), "\n"; close $o;
print join("\n", @out[0..1]), "\n";
print map { "$_\n" } grep { /Pruebas de la 1\.2\.8|^  (BIEN|FALLA|NO CORRIO) |^              / } @out;
print map { sprintf "%-24s %d\n", $_, scalar keys %{$ours{$_}} } sort keys %ours;
print map { "$_\n" } grep { /Autodiagnostico|ATENCION|IA en guerra|IA de guerra|Paises con arbol|errores distintos/ } @out;
