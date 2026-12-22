"""Argentina: events of the new roads of the tree (called by make_argentina.py). Writes events/mdr_argentina_ramas_events.txt."""
from mdr_gen import O, Mod, influence, money


def write():
    m = Mod("mdr_argx", "argentina_eventos.py (run by make_argentina.py)")
    op = lambda tag, mod: f"if = {{ limit = {{ country_exists = {tag} }} {tag} = {{ add_opinion_modifier = {{ target = ROOT modifier = {mod} }} }} }}"
    m.ev(1, ("La banda, el día que tocaba", "The Sash, on the Right Day"),
         ("El 10 de diciembre de 2003 hay sol, granaderos y un presidente que se va caminando. Ningún helicóptero. Los canales no saben con qué abrir el noticiero.",
          "On 10 December 2003 there is sunshine, grenadiers and a president who leaves on foot. No helicopter. The networks do not know what to open the news with."),
         [O(("Que se haga costumbre", "Let it become a habit"), "add_stability = 0.05 add_political_power = 37", "base = 100")], pic="GFX_politics_negotiations")
    m.ev(3, ("Nadie atiende en Washington", "Nobody Picks Up in Washington"),
         ("Los bancos piden dólares y la imprenta está a ocho mil kilómetros. El ministro propone tres salidas y ninguna le gusta.",
          "The banks are asking for dollars and the printing press is eight thousand kilometres away. The minister proposes three ways out and likes none of them."),
         [O(("Aguantar: recortar hasta que cierre", "Hold on: cut until it adds up"), "add_stability = -0.05 " + money(2.1) + " add_timed_idea = { idea = mdr_arg_ajuste days = 540 }", "base = 50"),
          O(("Volver al peso", "Return to the peso"), "remove_ideas = mdr_arg_dolar_pleno clr_country_flag = mdr_arg_dolarizada add_stability = -0.07 add_political_power = 23 " + money(-2.9), "base = 30",
            tt=("Recuperamos moneda y tasa propias. La primera semana es larguísima.", "We recover our own currency and rate. The first week is very long.")),
          O(("Pedirle a un vecino", "Ask a neighbour"), money(1.7) + " if = { limit = { country_exists = BRA } BRA = { " + money(-1.7) + " } " + influence("BRA", "ARG", 5.7) + " } hidden_effect = { set_temp_variable = { mdr_mer_add = 9 } mdr_mer_integ_add = yes }", "base = 20",
            tt=("Brasil presta y gana influencia. Sube nuestro integracionismo en el MERCOSUR.", "Brazil lends and gains influence. Our integrationism in MERCOSUR rises."))], pic="GFX_politics_protest")
    m.ev(4, ("Tres salares y una mesa", "Three Salt Flats and One Table"),
         ("Argentina propone vender el litio con un precio común. El sobre trae un mapa del altiplano y una pregunta escrita a mano: ¿cuánto nos pagan a cada uno?",
          "Argentina proposes selling lithium at a common price. The envelope contains a map of the altiplano and a handwritten question: how much are they paying each of us?"),
         [O(("Comparar los contratos", "Compare the contracts"), "add_political_power = 17 add_timed_idea = { idea = mdr_argx_litio days = 1825 } hidden_effect = { if = { limit = { original_tag = BOL } ARG = { set_country_flag = mdr_arg_lit_bol } } else = { ARG = { set_country_flag = mdr_arg_lit_chl } } ARG = { country_event = { id = mdr_argx.5 days = 2 } } }",
            "base = 55 modifier = { factor = 1.7 mdr_mer_left = yes } modifier = { factor = 0.4 mdr_mer_right = yes } modifier = { factor = 0.3 has_opinion = { target = ARG value < 0 } }"),
          O(("Cada uno con su salar", "To each his own salt flat"), money(0.7) + " " + op("ARG", "mdr_mer_vetoed"), "base = 35")], pic="GFX_report_event_Tavolo_Trattative_1")
    m.ev(5, ("El triángulo tiene dos lados", "The Triangle Has Two Sides"),
         ("[From.GetNameWithFlag] mandó sus contratos. Pagaban la mitad que nosotros por la misma tonelada, y nosotros la mitad que Australia.",
          "[From.GetNameWithFlag] sent its contracts. They were being paid half what we got for the same tonne, and we were getting half of what Australia did."),
         [O(("Ahora sabemos sumar", "Now we can add up"), "add_political_power = 13", "base = 100")], pic="GFX_report_event_Tavolo_Trattative_1")
    m.ev(6, ("Una carpa para dos banderas", "One Tent, Two Flags"),
         ("Argentina propone un comando antártico conjunto. Los reclamos se superponen casi enteros; las tormentas también.",
          "Argentina proposes a joint Antarctic command. The claims overlap almost entirely; so do the storms."),
         [O(("Aceptar y compartir la pista", "Accept, and share the runway"), "add_political_power = 11 army_experience = 5 hidden_effect = { ARG = { set_country_flag = mdr_arg_antar_chl add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } country_event = { id = mdr_argx.7 days = 2 } } }",
            "base = 60 modifier = { factor = 0.4 has_opinion = { target = ARG value < 0 } }"),
          O(("Punta Arenas se basta sola", "Punta Arenas can manage alone"), "add_political_power = 7 " + op("ARG", "mdr_mer_vetoed"), "base = 30")], pic="GFX_report_event_Tavolo_Trattative_2")
    m.ev(7, ("Chile dice que sí", "Chile Says Yes"),
         ("En Base Marambio se cena centolla magallánica y se discute de quién es. Es el mejor tratado de la semana.",
          "At Marambio Base they dine on Magellan king crab and argue over whose it is. It is the best treaty of the week."),
         [O(("Un brindis a veinte bajo cero", "A toast at twenty below"), "add_political_power = 17 navy_experience = 7", "base = 100")], pic="GFX_report_event_Tavolo_Trattative_2")
    m.ev(8, ("La estafeta de las Orcadas", "The Post Office of the Orkneys"),
         ("Para el centenario, un filatelista trae un matasellos de 1904: el correo más austral del mundo funcionaba en una casilla de piedra, sin barco que se llevara las cartas hasta el año siguiente. En los reclamos de soberanía, un sello postal pesa más que un cañón.",
          "For the centenary a stamp collector brings a postmark from 1904: the southernmost post office in the world worked out of a stone hut, with no ship to take the letters until the following year. In sovereignty claims, a postmark weighs more than a cannon."),
         [O(("Presentarlo ante el Tratado Antártico", "Submit it to the Antarctic Treaty"), "add_political_power = 23 add_war_support = 0.007", "base = 60"),
          O(("Emitir una estampilla nueva", "Issue a new stamp"), "add_stability = 0.013", "base = 40")], pic="GFX_letter_event", comment="Real: Argentina has run the Orcadas base without a break since 22 February 1904.")
    m.ev(10, ("El Atlántico Sur se cierra", "The South Atlantic Closes"),
         ("Uruguay, Brasil y Chile dejan de atender barcos con bandera de las Falklands. El vuelo semanal desde Punta Arenas ya no despega. En Stanley, el supermercado raciona los tomates; en Londres, alguien pregunta cuánto cuesta un portaaviones por día.",
          "Uruguay, Brazil and Chile stop serving ships that fly the Falklands flag. The weekly flight from Punta Arenas no longer takes off. In Stanley the supermarket is rationing tomatoes; in London someone asks what an aircraft carrier costs per day."),
         [O(("Un puente aéreo desde Ascensión", "An airlift from Ascension"), money(-1.9) + " add_political_power = -13 hidden_effect = { ARG = { set_country_flag = mdr_arg_bloqueo_dia } }", "base = 70"),
          O(("Mandar un destructor y un príncipe", "Send a destroyer and a prince"), "add_war_support = 0.037 add_political_power = 11 navy_experience = 11 " + op("ARG", "mdr_mer_insulted") + " hidden_effect = { ARG = { set_country_flag = mdr_arg_bloqueo_dia add_war_support = 0.03 } }", "base = 25"),
          O(("Tantear a Montevideo", "Sound out Montevideo"), money(-0.7) + " if = { limit = { country_exists = URG } " + influence("ENG", "URG", 4.3) + " URG = { country_event = { id = mdr_argx.11 days = 9 } } } hidden_effect = { ARG = { set_country_flag = mdr_arg_bloqueo_dia } }", "base = 25")],
         pic="GFX_hol_asw_fregat_ship_event_picture")
    m.ev(11, ("Una oferta en el puerto de Montevideo", "An Offer at the Port of Montevideo"),
         ("Un agente marítimo inglés, muy correcto, ofrece ampliar un muelle. A cambio, que los pesqueros de las islas carguen gasoil de noche, sin bandera.",
          "A very proper English shipping agent offers to extend a pier. In return, the islands' trawlers would refuel at night, flying no flag."),
         [O(("De noche todos los barcos son pardos", "At night all ships are grey"), money(1.1) + " hidden_effect = { ARG = { clr_country_flag = mdr_arg_bloqueo_dia set_country_flag = mdr_arg_bloqueo_dia add_opinion_modifier = { target = ROOT modifier = mdr_mer_insulted } } set_temp_variable = { mdr_mer_add = 1 } mdr_mer_breach_add = yes }", "base = 35 modifier = { factor = 2 mdr_mer_right = yes }",
            tt=("El bloqueo pierde fuerza y vuelve a contar desde cero. Sumamos un incumplimiento en el MERCOSUR.", "The blockade weakens and starts counting from zero. We add a breach in MERCOSUR.")),
          O(("Acá se firmó otra cosa", "That is not what was signed here"), "add_political_power = 17 " + op("ARG", "mdr_mer_grateful"), "base = 65")], pic="GFX_hol_vlissingen_ship_event_picture")
    m.ev(12, ("Una carta sin membrete", "A Letter without Letterhead"),
         ("«No queremos ser argentinos. Queremos naranjas, un médico cardiólogo y que nuestros hijos puedan volar a la universidad.» La firma es de ocho vecinos de Stanley. No tienen mandato para escribirla.",
          "We do not want to be Argentine. We want oranges, a cardiologist and flights so our children can go to university. It is signed by eight residents of Stanley. They have no mandate to write it."),
         [O(("Mandar el médico primero", "Send the doctor first"), "add_political_power = 19 add_stability = 0.02 set_country_flag = mdr_arg_islas_confian if = { limit = { country_exists = ENG } ENG = { add_opinion_modifier = { target = ROOT modifier = mdr_mer_grateful } } }", "base = 70"),
          O(("Publicarla en los diarios", "Publish it in the papers"), "add_war_support = 0.031 add_political_power = 37 set_country_flag = mdr_arg_islas_traicion", "base = 30",
            tt=("Los ocho vecinos se arrepienten de haber escrito. Londres también tendrá memoria.", "The eight residents regret writing. London will remember too."))], pic="GFX_letter_event")
    m.ev(13, ("Dos banderas en el mismo mástil", "Two Flags on One Pole"),
         ("Argentina propone administrar las islas entre los dos durante cincuenta años. El Foreign Office saca de un cajón un borrador muy parecido, fechado en 1974.",
          "Argentina proposes that both countries administer the islands for fifty years. The Foreign Office takes a very similar draft out of a drawer. It is dated 1974."),
         [O(("Los isleños ya votaron: no", "The islanders have voted: no"), "add_political_power = 13 add_stability = 0.013 hidden_effect = { ARG = { country_event = { id = mdr_argx.15 days = 3 } } }", "base = 75"),
          O(("Aceptar el condominio", "Accept the condominium"), "add_stability = -0.05 add_political_power = -61 " + influence("ARG", "ENG", 5.7) + " " + money(1.9) + " hidden_effect = { ARG = { country_event = { id = mdr_argx.14 days = 3 } } }",
            "base = 3 modifier = { add = 17 ARG = { has_country_flag = mdr_arg_islas_confian } } modifier = { factor = 0 ARG = { has_country_flag = mdr_arg_islas_traicion } } modifier = { factor = 0 mdr_ai_hist_war_blocked = yes }")],
         pic="GFX_report_event_Tavolo_Trattative_2", comment="Real: London drafted a condominium proposal in 1974 and dropped it.")
    m.ev(14, ("El condominio del Atlántico Sur", "The South Atlantic Condominium"),
         ("A las nueve de la mañana suben dos banderas en Stanley, o en Puerto Argentino: el cartel de la entrada ahora dice las dos cosas. Llueve de costado. Nadie aplaude mucho y nadie se va.",
          "At nine in the morning two flags go up in Stanley, or Puerto Argentino: the sign at the entrance now says both. The rain falls sideways. Nobody claps much, and nobody leaves."),
         [O(("Novecientos nombres para leer en voz alta", "Nine hundred names to read aloud"), "add_ideas = mdr_argx_condominio add_stability = 0.071 add_political_power = 97 " + op("ENG", "mdr_mer_partner"), "base = 100")], pic="GFX_argentinian_flag")
    m.ev(15, ("Londres dice que no", "London Says No"),
         ("La respuesta tiene cuatro líneas y un «gracias». El bloqueo cuesta plata, las islas siguen ahí y el tiempo, por primera vez, no parece estar de nuestro lado.",
          "The reply has four lines and a thank you. The blockade costs money, the islands are still there and time, for once, does not seem to be on our side."),
         [O(("Seguir, en silencio", "Carry on, quietly"), "add_political_power = -17", "base = 70"),
          O(("Levantar el bloqueo", "Lift the blockade"), "if = { limit = { has_idea = mdr_arg_bloqueo_regional } remove_ideas = mdr_arg_bloqueo_regional } clr_country_flag = mdr_arg_bloqueo_dia add_stability = -0.031 " + op("ENG", "mdr_mer_grateful"), "base = 30")], pic="GFX_letter_event")
    m.idea("mdr_argx_litio", "generic_partnership", {"resource_export_multiplier_modifier": 0.05}, "Contratos comparados", "Contracts Compared", "El comprador ya no puede decirle a cada uno que es el que menos cobra.", "The buyer can no longer tell each seller that they are the most expensive.")
    m.idea("mdr_argx_condominio", "national_unity", {"stability_factor": 0.05, "foreign_influence_modifier": 0.05, "tax_gain_multiplier_modifier": 0.02}, "Condominio del Atlántico Sur", "South Atlantic Condominium", "Medio siglo de paciencia firmada.", "Half a century of signed patience.")
    m.write_events("mdr_argentina_ramas_events")
    m.write_ideas("mdr_argentina_ramas_ideas")
    m.write_loc("mdr_argentina_ramas")
    m.check_sprites()
