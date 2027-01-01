# Millennium Dawn: Realpolitik

A realism submod for **Millennium Dawn (Developer Version)** for Hearts of Iron IV. Made for **Millennium Dawn 2.0.3** and Hearts of Iron IV **1.20**. Other versions may break it until the replaced files are updated.

It adds real-world economics, ammunition, food, uranium, rare earths, climate, disasters, sanctions, refugees, multinational companies, a space program and eight large focus trees. You can start in **2000** or in **2020**. All text is in English and Spanish.

- Steam Workshop: https://steamcommunity.com/sharedfiles/filedetails/?id=3865171287
- Discord: https://discord.com/invite/43uwzbYAbH

## Contents

- [Requirements](#requirements)
- [Installation](#installation)
- [Start dates](#start-dates)
- [Focus trees](#focus-trees)
- [Game rules](#game-rules)
- [Settings](#settings)
- [Systems](#systems)
- [Buildings](#buildings)
- [Testing and bug reports](#testing-and-bug-reports)
- [Development](#development)

## Requirements

You need one of these mods installed and enabled:

- Millennium Dawn: Developer Version
- Millennium Dawn: A Modern Day Mod

**Optional:** [MD: Semiconductor Industry Expanded](https://steamcommunity.com/sharedfiles/filedetails/?id=3849743730) is supported; its research tab shows up only when it is enabled. Use it with "A Modern Day Mod" and start a new game.

## Installation

Realpolitik is distributed through the Steam Workshop.

1. Subscribe to **Millennium Dawn: A Modern Day Mod** and to **Millennium Dawn: Realpolitik**.
2. In the Paradox Launcher, add both to your playset and start a game.

To change the options in `SETTINGS.txt`, open the mod's folder, which is `steamapps\workshop\content\394360\3865171287\` inside your Steam library folder. A Workshop update restores the default options, so apply them again after one.

## Start dates

| Start | What you get |
|---|---|
| **January 1, 2000** | Millennium Dawn's own start, with real GDP and debt for 2000 |
| **August 17, 2020** (beta) | A second start with the world of that day |

The 2020 start changes the whole world, not only the map:

- **Politics:** leaders, parties, elections, national spirits and laws of 225 countries.
- **Territory:** borders, breakaway regions, factions and the wars being fought that day.
- **Economy:** 2019 GDP, debt, population, buildings and interest rates, plus the COVID recession.
- **Military:** armies, more than 2,000 named ships, about 25,000 aircraft, technology and intelligence agencies.
- **Pandemic:** COVID is already under way, with vaccines and later variants on their real dates.

With historical events on, the AI follows real events from August 2020 to 2026: Nagorno-Karabakh, Kabul, Ukraine, Gaza, Syria and others. One date is invented: Ukraine's ceasefire is set for January 2027, because the war was still going on when this was written. Players are free to change history.

## Focus trees

Eight countries have their own tree, with historical paths, alternative ones and events that come back years later. The AI follows history.

| Country | Focuses |
|---|---|
| Mexico | 522 |
| Pakistan | 507 |
| Argentina | 499 |
| Mongolia | 487 |
| Taiwan | 435 |
| South Africa | 422 |
| Vietnam | 411 |
| Philippines | 377 |

Each of the eight also has three decisions of its own, tied to real problems (dredging the Paraná, load shedding, dengue and so on), with a cost and a trade-off. Not yet tested in game.

Every country without its own tree shares Millennium Dawn's generic tree, which grows from 158 to 300 focuses. The nine new branches sit under Millennium Dawn's own and cover security, health and housing, mining, food, the environment, debt, science, diplomacy, and sport and culture. What you can pick depends on your coast, deposits, debt and wars, and 53 new events bring the consequences later. The AI takes the road each country really took, around its real date, and in the 2020 start what had already happened is done.

All other trees get a small demographic reform branch.

## Game rules

Under the **Realpolitik** rule group you can choose:

| Rule | Options |
|---|---|
| World: historical or dynamic | Historical (default: treaties, crises and market shocks on their real dates) or dynamic (decisions and chance) |
| COVID | Historical (default), dynamic, original Millennium Dawn, or disabled |
| Natural disasters | Historical, dynamic, or disabled |
| World news | On (default) or off |
| Food, climate, ammunition, straits | Enabled (default) or disabled |
| Diagnostic mode (testing only) | Off (default) or on. The game tests itself, with nothing to press, and writes to `game.log` |

A second group, **Realpolitik: AI paths**, has one rule for each of the eight countries with their own tree (historical by default, alternative paths or random) and one for the US election of 2000. They only affect the AI.

## Settings

Some options cannot be game rules because the game loads them only once. They are in `SETTINGS.txt`:

- `performance`: less 3D detail when zoomed out, for more FPS. Off by default.
- `globe`: the map curves into a sphere when you zoom far out. On by default. DirectX only: with the OpenGL renderer the map stays flat.
- `map`: the map with the Arctic and Antarctica, or Millennium Dawn's own. The globe needs it on.
- `country_colors`, `borders`, `rivers`, `lakes`, `atmosphere`: map style.
- How often some checks run: `daily`, `weekly` or `monthly`.

To change one, close the game, edit and save `SETTINGS.txt`, double-click `SETTINGS_APPLY.bat` and wait for "Applied". **If the game runs slowly**, try `performance=on`, `globe=off` and `lakes=off`.

## Systems

### Economy and resources

| System | What it does |
|---|---|
| **Ammunition** | National stockpile in thousands of crates, shown in the top bar. Military factories produce it, and it is used in combat, in yearly maneuvers, and in peacetime training. Without ammunition, attack and defense are penalized. Countries can buy it abroad; the AI buys on its own |
| **Food** | Grain in thousands of tons: production minus consumption, plus imports minus exports, with storage. A world market price moves up and down. Hunger if supply runs out |
| **Cropland** | A building that gives 10 grain per level. Output depends on infrastructure, soil, and climate. Fertilizers add to it. Starting levels follow FAO data from 2000 |
| **Uranium** | A ninth resource. Nuclear enrichment plants and nuclear ICBM and IRBM lines consume it. Mines in any state, with rising costs per level. Its own market and price |
| **Rare earths** | An eleventh resource. Microchip plants, and weapons and electronics in the military factories, consume it. Complexes in any state, up to 20 levels. Historical context: China's 2010 export quotas, Mountain Pass, Mount Weld. China starts with about 58% of production |
| **Economy** | Situation in 2000, a stabilization fund, fuel subsidies, capital controls, price freezes, industrial subsidies, and oil booms and crises (Dutch disease). GDP and debt are calibrated to real 2000 data for about 180 countries |
| **Multinationals** | 61 real companies (28 from 2000, such as ExxonMobil, Shell, BP, Rio Tinto, Nestlé, Toyota, Intel and Foxconn, plus 33 that appear later or from other regions) with headquarters and presence levels in other countries. Host countries get royalties and taxes. A dedicated tab in International systems lets you nationalize or invite companies. The AI nationalizes extractive firms under communist or nationalist governments |
| **Market shocks** | Oil, grain, uranium, and rare earths with price multipliers that rise and fall. Historical (2007, 2008, 2010…) or dynamic, following the World rule |
| **Public debt** | A spirit with four levels (healthy, heavy, risky, crisis) that compares the weight of the debt with the confidence in the country. Austerity, IMF, debt swap or default, with dated crises such as Argentina 2001 and Greece 2009 |
| **Debt contagion** | A debt crisis or default spreads to indebted neighbours and trade partners, with limits so it never cascades. Seven ways to defend, each with its price, some felt years later |
| **Aid and loans** | Right-click a country to donate money, offer or ask for a loan paid back in 48 instalments, or forgive a debt. Amounts depend on both economies and giving brings influence. The AI helps friends in trouble when it has money to spare. Not yet tested in game |
| **Dot-com bubble** | 2000 start: the euphoria, the 3G licence sales, the crash and what each tech economy does with the wreckage |
| **World summits** | 22 real meetings on their real dates (Millennium Summit, G8, G20, NATO, climate). The host picks how to stage it and may face riots; every participant answers and the result has consequences: debt relief, stimulus, defence pledges, a membership plan for Ukraine and Georgia. The AI follows history by default |
| **Trade laws** | Isolated Economy (nothing is exported) and Protectionism (MD's "Closed Economy", renamed) |
| **Integrating states** | A button in the state view turns an owned state into a core for political power, for 1,500 political power (player), with 50% compliance and at peace; it takes from 67 days to 3 years depending on population |
| **Building slots** | Each state gets half its base slots once (×1.5), and the cap rises from 80 to 104 |
| **Wells and mines** | Oil wells and iron, aluminum and tungsten mines in states that already have the resource |
| **Human Development Index** | An index from 0 to 1 for each country, with its own map mode. Raising or cutting health, education and income changes corruption costs, resistance to ideology drift and training time; the level affects population growth |

### Politics and society

| System | What it does |
|---|---|
| **Media law** | Five levels, from free press to total control. Starting level per country |
| **Civil laws** | Assembly, civil society, unions, and surveillance. They move protests and can trigger hidden discontent |
| **Retirement age** | 60, 62, 65, 67, or 70. Higher ages mean more workforce and cheaper pensions, but protests |
| **Demography** | Aging from 2000 onward. A hidden reform branch is added to all focus trees |
| **Economy and Security laws** | Six new law groups: war economy, strategic resources, foreign investment, farm policy, climate policy and arms exports |
| **Border law and refugees** | People flee civil wars, occupation and hunger. Neighbors decide how many to let in, build camps or refuse |
| **Corruption and leaks** | Scandals to investigate, cover up or blame on a minister, including the Panama Papers |
| **Kremlin power struggle** | Russia only: the security services, the army and the oligarchs, with purges and coup attempts |
| **World Cups and Olympics** | 26 host selections from 2002 to 2034, with bids, building works and costs |

### Diplomacy and crises

| System | What it does |
|---|---|
| **Straits** | Bab el-Mandeb, Suez, Bosphorus, Malacca, Panama, Gibraltar, and Hormuz. Whoever controls their states can close them during war (up to 120 days). Closures reroute trade and raise oil prices |
| **Treaties** | NPT, CTBT, START, INF, ABM, CFE, Open Skies, Ottawa, cluster munitions, JCPOA, Kyoto, and Paris. Its own tab in "International systems" |
| **Sanctions** | SWIFT expulsion, frozen reserves, secondary sanctions and technology embargoes |
| **Gas cut-offs** | 32 supplier and buyer pairs. Buyers can pay, give in, hold out or invest in another source |
| **Ultimatums** | When a country attacks another or starts a nuclear program, the five powers can answer with an ultimatum, the Security Council, a condemnation or nothing. Any country can also send one from the right-click menu: end a war, hand over a claimed state, give up a nuclear program, lift an embargo, reopen a strait, change the government or cut the army, with the chance of acceptance shown first. For a player, a refusal gives a war goal only to a large power, a far stronger country or a claim on its own core; government and army demands need the same strength, and every acceptance makes the next ultimatum less likely. Not yet tested in game |
| **United Nations** | Crises such as Kosovo, Crimea, Ukraine, Gaza, Iran and North Korea are voted in Millennium Dawn's United Nations, and so is any invasion. You choose your vote; permanent members can veto. Sanctions reach multinationals, reserves, SWIFT and exports |
| **World news** | Debt crises, defaults, nationalizations, lifted sanctions and powers that rise or fall in the countries that matter to you, at most one every 23 days. A game rule turns them off |
| **UN votes** | Crises such as Crimea, Ukraine, Syria, Gaza, Iran or North Korea, and any other invasion that lasts, are voted on in the General Assembly or the Security Council. You vote, permanent members can veto, and with historical events on the AI votes as each country really did |
| **Expropriation reprisals** | Nationalizing a company can bring protests, tariffs or frozen funds. Compensation is possible |
| **NATO Article 5** | Members are only called when the attack touches Europe or North America, and each one decides how to help |
| **Historical ultimatums** | Ten real ones on their date, from the Taliban in 2001 to Ukraine, Venezuela and Cuba. Both sides choose, and giving in can stop a war. The AI follows history. Not yet tested in game |
| **Taking sides** | When an ultimatum is rejected, neighbours, guarantors and the big powers choose: stay out, back the threatened country, condemn the threat, go on alert or side with the one threatening. The threatened country chooses too, and decisions let you go further while the crisis lasts. If war comes, whoever promised support is asked to keep its word. Not yet tested in game |
| **Closing ranks** | A country that has just been sanctioned gains some war support for a few months, less where the press is free. Not yet tested in game |
| **Dependent states** | Support a subject's budget, audit its ministries or train its police. Not yet tested in game |
| **Election disinformation** | While another country is campaigning, help one of its parties with your own media, account farms or leaked documents, with the risk of being caught. It decides a close race, never a lopsided one. The target can answer and protect itself, and whoever is caught loses relations and may be sanctioned. The AI does it in the known cases (USA 2016, France 2017, Moldova and Romania among others). Not yet tested in game |
| **Regional organizations** | One button (Shift + I) opens your own organization, and arrows lead to the others: the EU, MERCOSUR, BRICS, the African Union, the Gulf Cooperation Council, the Shanghai Cooperation Organization, ASEAN and the Arab League. Each has offices, a rotating chair, joint actions, a fund and its own voting rule. Non-members can look but not vote. Not yet tested in game |
| **MERCOSUR** | Offices, parliament, council, bank and 41 laws to vote on |
| **Realistic factions** | The AI joins NATO, the EU, the euro and the CSTO as in reality. Players have no such limits |
| **Postwar** | Rebuild a defeated country, occupy it cheaply or leave |
| **The 2000 election** | Fight the Florida recount as the United States, or let the AI follow history. Al Gore brings Kyoto, a carbon tax and a different answer to 9/11 |
| **Regional crises** | Balkans, Kaliningrad, the 2005 FTAA summit and a chance to stop 9/11 |
| **Surplus arms** | Sell old equipment to militias and sanctioned countries, at the risk of a scandal |

### War and military

| System | What it does |
|---|---|
| **Military** | Reserves frozen by sanctions, recruitment crises, reservist mobilization, recruitment campaigns, desertion and military courts. Wounded return based on MD's health law |
| **Helicopters and drones** | Each helicopter engine generation is 2.4% faster on top of Millennium Dawn's values and the cheap piston engine is more reliable. Drone research of 2005, 2025 and 2045 lowers supply use |
| **War exhaustion** | From 0 to 30%, always visible in the top bar. It rises with casualties, occupied territory, bombed industry, shortages, and war duration. It drops slowly in peace. Above 15% it adds hidden discontent |
| **Area bombing** | A new raid for bombers in open war: far more damage than a precision strike, thousands of dead civilians and worldwide condemnation. Not yet tested in game |
| **Nuclear** | World reactions, embargoes, and radiation. Each bomb kills part of the target state's population and adds long-term radiation that damages resources and construction. The Politics window shows how many nuclear missiles you have, and real nuclear powers start with approximate real arsenals. |
| **Ship sales** | A window to sell or give ships, trade them in bulk, refit them with export designs, build new ones, buy from another fleet, and manage contracts. The AI sells to friends and offers to buy |
| **Captured generals** | Real generals from other countries can be captured when capitals or large states fall, or when their armies are destroyed. They can be used, put on public trial, executed, or exiled |

### Climate, disasters and health

| System | What it does |
|---|---|
| **Climate and pollution** | Pollution per state (spreading to neighbors), three levels with penalties, global warming that worsens disasters, Kyoto and Paris, and a map mode |
| **Disasters** | Earthquakes, tsunamis, storms, floods, wildfires, heat waves, industrial, nuclear and tornado accidents, with regional and seasonal risk. Early warning centers and dikes reduce damage |
| **COVID** | Outbreak in Hubei in December 2019, with a start date for each country. Vaccines from December 2020 |
| **Epidemics** | SARS, swine flu, Ebola and COVID variants, with quarantines, border closures and vaccine diplomacy |

### Science and space

| System | What it does |
|---|---|
| **Research** | Own technology lines for ammunition, clean technology, and climate adaptation, plus fertilizers and late genetics that offset pandemics |
| **Space program** | Stages 1 to 3, projects, missions that can fail, private companies, orbital debris, a solar system map, and colonies (Moon, Mars, Venus, Mercury, asteroids, Callisto, Titan). Spaceports use real 2000 sites where available. Budget from 0 to 5% of GDP |

### Map, AI and automation

| System | What it does |
|---|---|
| **Arctic map** | Map expanded to 85° N and to Antarctica, with 33 new polar states and Arctic terrain |
| **Globe (in development)** | Zooming far out curves the map into a sphere. It can be turned off in `SETTINGS.txt` |
| **Alerts** | Six alerts in MD's system: ammunition, food, discontent, straits, uranium, and rare earths |
| **AI** | One improved AI for every game, with no cheats. It weighs its allies' strength before attacking, concentrates its offensives, holds back without ammunition or weapons, defends its own land first, helps allies that are losing, and asks for peace when losing. Neighbors band together against a country that conquers too much |
| **Automation** | Automatic counter-terrorism, and an automatic plan that launches every type of satellite |

## Buildings

| Building | Type | Max | Effect |
|---|---|---|---|
| Uranium mine | State | 10 | +5 uranium per level |
| Early warning center | State | 1 | Less disaster damage |
| Coastal dikes | Province | 1 per province | Less tsunami, storm, and flood damage |
| Cropland soil | Hidden marker | 1 | Allows cropland |
| Cropland | State | 10 | +10 grain per level |
| Rare earth complex | State | 20 | +6 rare earths per level |
| Oil well | State | 5 | +4 oil per level, only where there is oil |
| Iron mine | State | 5 | +5 steel per level, only where there is iron |
| Aluminum mine | State | 5 | +4 light metals per level, only where the resource exists |
| Tungsten mine | State | 5 | +3 technology metals per level, only where the resource exists |
| Desalination plant | State, coastal | 1 | Improves dry state soil |
| Recycling plant | State | 3 | +1 steel and +1 aluminum, less pollution |
| Regional university | State | 2 | +0.4% research each and state growth |
| Electric steel mill | Shared | 2 | +4 steel with high energy use |
| Data center | Shared | 5 | Large GDP boost, high energy use, needs level 2 internet |
| Smart grid | Shared | 1 | Saves 15% of building energy in the state |
| Fishing port | Province, coastal | 1 per province | Fish for food |
| Fortified ammunition depot | Province | 1 per province | +60,000 crates of capacity |
| Science campus | Special project | 1 per state | +7% to its state's special project |

## Interface changes

- **Construction:** five columns, with our buildings' speed percentages.
- **State view:** wider, with more building and slot space, and the area in km².
- **Trade and economy:** new resources, a resource price row, and an automatic import panel.
- **Top bar:** ammunition, food, and war exhaustion boxes.
- **Politics:** "Society and Information" and "Economy and Security" law categories, and a pencil to rename the faction you lead (not yet tested in game).
- **Welcome window:** on the first day, with where everything is.
- **Music player:** a new Realpolitik radio station with marches, anthems and instrumental rock (not yet tested in game).
- **International systems:** tabs for treaties and multinational companies.
- **Map:** country colors, lakes, softer borders, and map modes for pollution, climate, soils, human development, sanctions, war exhaustion, debt risk, radiation, guarantees, dependent states, air bases and air defence.

## Testing and bug reports

**Current state:** this is a development version. The 2020 start has been played up to February 2022, and the later wars, the NATO rules and several of the newest systems still need testing in the game. Saved games may not work after an update.

To report a problem, open an issue in this repository. Say which start and country you played, and attach `error.log` and `game.log` from `Documents\Paradox Interactive\Hearts of Iron IV\logs\`. Copy them **before** opening the game again, because the game deletes them when it starts.

**Diagnostic mode** (a Realpolitik game rule) makes the mod test itself while the game runs. It forces events and wars, so do not use it in a normal game. Lines in `game.log` marked `MDR DIAG OK`, `FALLA` (failed), `AVISO` (warning) and `PRUEBA` (test) show the results.

## Development

- Technical guide (Spanish): [CLAUDE.md](CLAUDE.md)
- Files we replace, their MD5 hashes and what to do when Millennium Dawn updates (Spanish): [COMPATIBILIDAD.md](COMPATIBILIDAD.md)

Many files are generated by the scripts in `herramientas/`, so edit the script and not its output. Useful checks:

```
perl herramientas/revisar_mod.pl
python herramientas/validar_con_md.py
```

The first one looks for errors without opening the game. The second one runs Millennium Dawn's own validators on this mod.

## Credits

- **Millennium Dawn team:** this submod is based on their work and uses their art.
- **MD: Semiconductor Industry Expanded:** the semiconductor research tab layout in `interface/countrytechtreeview.gui` is adapted from [that mod](https://steamcommunity.com/sharedfiles/filedetails/?id=3849743730) by its author, under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); the adapted part stays under the same license. Changed: tab position and button art.
- **2020 portraits** (and those of Xi Jinping and Kim Jong-un in both start dates): photos from Wikimedia Commons, credited in [MDR_CREDITOS_2020.txt](gfx/leaders/MDR_CREDITOS_2020.txt).
- **World Cup and Olympics photos:** credited in [CREDITOS.txt](gfx/event_pictures/mdr_sport/CREDITOS.txt).
- **Radio music:** one station, "Realpolitik". Every track, performer and license is listed in [CREDITOS_MUSICA.txt](CREDITOS_MUSICA.txt). Rock by Kevin MacLeod (incompetech.com) and "Legionnaire" by Scott Buckley, both under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); the rest is public domain. All converted to OGG and volume-normalised.
- **Ideas and settings** from other mods: Core With Compliance (cores), Better Zoom Performance and MD Optimization (performance).

This submod is not an official product of Paradox Interactive or of the Millennium Dawn team.
