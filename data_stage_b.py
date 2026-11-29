"""Stage B dataset: Von messbaren Mengen zu messbaren Funktionen (Kapitel 2, 2.1–2.2, 15 entries)."""

ENTRIES = [
    # ---------- 2.1 Messbarkeit durch Niveaumengen (pp. 33–36) ----------
    {
        "id": "Definition 2.1",
        "type": "Definition",
        "name": "Lebesgue-messbare Funktion",
        "chapter": 2,
        "section": "2.1",
        "page": 33,
        "stage": "stage-functions",
        "subgroup": "sub-levelsets",
        "importance": "core",
        "order": 1,
        "inclusion_box": "fn-measurable",
        "summary": "$f : Omega -> overline(RR)$ messbar $<==> {f <= c} in cal(M)_d$ für alle $c in RR$",
        "prerequisites": ["$Omega subset RR^d$ Lebesgue-messbar ($Omega in cal(M)_d$)", "numerische Funktion $f : Omega -> overline(RR)$"],
        "statement": (
            "Zur Lebesgue-messbaren Menge $Omega subset RR^d$ heißt $f : Omega -> overline(RR)$ Lebesgue-Borel-messbar "
            "(kurz: Lebesgue-messbar), falls für alle $c in RR$ gilt:\n"
            "$f^(-1)([-oo, c]) = {x in Omega : f(x) <= c} in cal(M)_d$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Verbindet Kapitel 1 mit Kapitel 2: Messbarkeit einer Funktion heißt Messbarkeit ihrer Subniveaumengen."
    },
    {
        "id": "Korollar 2.2",
        "type": "Korollar",
        "name": "Äquivalente Niveaumengen-Kriterien",
        "chapter": 2,
        "section": "2.1",
        "page": 34,
        "stage": "stage-functions",
        "subgroup": "sub-levelsets",
        "importance": "supporting",
        "order": 2,
        "inclusion_box": "fn-measurable",
        "summary": "Äquivalenz von ${f <= c}$, ${f < c}$, ${f >= c}$, ${f > c} in cal(M)_d$",
        "prerequisites": ["$Omega in cal(M)_d$", "$f : Omega -> overline(RR)$"],
        "statement": (
            "Für $Omega in cal(M)_d$ und $f : Omega -> overline(RR)$ sind äquivalent:\n"
            "(i) $f$ ist Lebesgue-messbar (${f <= c} in cal(M)_d$)\n"
            "(ii) ${x in Omega : f(x) < c} in cal(M)_d$ für alle $c in RR$\n"
            "(iii) ${x in Omega : f(x) >= c} in cal(M)_d$ für alle $c in RR$\n"
            "(iv) ${x in Omega : f(x) > c} in cal(M)_d$ für alle $c in RR$"
        ),
        "proof": "Urbilder vertauschen mit Vereinigung, Durchschnitt und Komplement: ${f < c} = union.big_(n >= 1) {f <= c - 1/n}$, ${f >= c} = {f < c}^c$, ${f > c} = {f <= c}^c$, ${f <= c} = inter.big_(n >= 1) {f < c + 1/n}$ (über $cal(M)_d$ als $sigma$-Algebra).",
        "proved": True,
        "role_note": "Flexibles Werkzeug, das z. B. im Beweis von Satz 2.4 direkt genutzt wird."
    },
    {
        "id": "Lemma 2.3",
        "type": "Lemma",
        "name": "Stetige Funktionen sind messbar",
        "chapter": 2,
        "section": "2.1",
        "page": 34,
        "stage": "stage-functions",
        "subgroup": "sub-levelsets",
        "importance": "supporting",
        "order": 3,
        "inclusion_box": "fn-measurable",
        "summary": "Jede stetige Funktion $f : Omega -> overline(RR)$ auf $Omega in cal(M)_d$ ist messbar",
        "prerequisites": ["$Omega in cal(M)_d$", "$f : Omega -> overline(RR)$ stetig"],
        "statement": "Ist $Omega in cal(M)_d$, so ist jede stetige Funktion $f : Omega -> overline(RR)$ Lebesgue-messbar.",
        "proof": "$[-oo, c]$ ist abgeschlossen in $overline(RR)$, also ist ${f <= c} = Omega inter C$ für eine abgeschlossene Menge $C subset RR^d$ und nach Korollar 1.35 sowie Lemma 1.29 in $cal(M)_d$.",
        "proved": True,
        "role_note": "Sichert, dass alle klassischen stetigen Funktionen in die Theorie passen."
    },
    {
        "id": "Satz 2.4",
        "type": "Satz",
        "name": "Stabilität messbarer Funktionen",
        "chapter": 2,
        "section": "2.1",
        "page": 34,
        "stage": "stage-functions",
        "subgroup": "sub-levelsets",
        "importance": "core",
        "order": 4,
        "inclusion_box": "fn-measurable",
        "summary": "$f^plus.minus$, $f+g$, $|f|$, $f g$, $sup$, $inf$, $limsup$, $liminf$ bleiben messbar",
        "prerequisites": ["$Omega in cal(M)_d$", "$f, g, f_1, f_2, dots : Omega -> overline(RR)$ Lebesgue-messbar"],
        "statement": (
            "Sind $f, g, f_1, f_2, dots : Omega -> overline(RR)$ messbar, so sind auch messbar:\n"
            "(i) $f^+ = max{0, f}$, $f^- = max{0, -f}$\n"
            "(ii) $f + g$ (sofern punktweise definiert)\n"
            "(iii) $|f|$ und (iv) $f g$\n"
            "(v) $sup_(n in NN) f_n$, $inf_(n in NN) f_n$, $limsup_(n -> oo) f_n$, $liminf_(n -> oo) f_n$\n"
            "(vi) $phi(f, g)$ für stetiges $phi : RR^2 -> RR$ und reellwertige $f, g$"
        ),
        "proof": "ad (i): ${f^+ <= c}$ ist $emptyset$ ($c < 0$) bzw. ${f <= c}$ ($c >= 0$). ad (ii): ${f + g < c} = union.big_(q in QQ) ({f < q} inter {g < c - q})$ ist abzählbare Vereinigung messbarer Mengen, also messbar nach Korollar 2.2. ad (v): ${sup f_n <= c} = inter.big_(n >= 1) {f_n <= c}$ etc. ad (iv), (vi): Übung.",
        "proved": True,
        "role_note": "Erlaubt punktweise Grenzübergänge und Zerlegung in $f^+ - f^-$ ohne Verlust der Messbarkeit."
    },
    {
        "id": "Korollar 2.5",
        "type": "Korollar",
        "name": "Monotone Grenzwerte",
        "chapter": 2,
        "section": "2.1",
        "page": 36,
        "stage": "stage-functions",
        "subgroup": "sub-levelsets",
        "importance": "supporting",
        "order": 5,
        "inclusion_box": "fn-measurable",
        "summary": "Punktweiser Grenzwert monoton wachsender messbarer $f_n$ ist messbar",
        "prerequisites": ["$Omega in cal(M)_d$", "$f_n : Omega -> (-oo, +oo]$ messbar, punktweise monoton wachsend"],
        "statement": "Ist $(f_n)_(n in NN)$ eine punktweise monoton wachsende Folge messbarer Funktionen $f_n : Omega -> (-oo, +oo]$, so definiert $f = lim_(n -> oo) f_n$ eine Lebesgue-messbare Funktion.",
        "proof": "Wegen Monotonie existiert $f = sup_n f_n$ in $overline(RR)$, die Messbarkeit folgt unmittelbar aus Satz 2.4(v).",
        "proved": True,
        "role_note": "Direkt verwendet für die Konstruktion des Integrals nichtnegativer messbarer Funktionen (Kapitel 3.4)."
    },
    {
        "id": "Definition 2.6",
        "type": "Definition",
        "name": "Allgemeine $cal(F)$-$cal(F)'$-Messbarkeit",
        "chapter": 2,
        "section": "2.1",
        "page": 36,
        "stage": "stage-functions",
        "subgroup": "sub-levelsets",
        "importance": "supporting",
        "order": 6,
        "summary": "$f : Omega -> Omega'$ heißt $cal(F)$-$cal(F)'$-messbar, falls $f^(-1)(A') in cal(F)$",
        "prerequisites": ["$sigma$-Algebren $cal(F)$ über $Omega$ und $cal(F)'$ über $Omega'$"],
        "statement": "Sind $cal(F)$ und $cal(F)'$ $sigma$-Algebren über $Omega$ bzw. $Omega'$, so heißt $f : Omega -> Omega'$ $cal(F)$-$cal(F)'$-messbar, falls $f^(-1)(A') in cal(F)$ für alle $A' in cal(F)'$.",
        "proof": None,
        "proved": False,
        "role_note": "Abstrakte Fassung der Messbarkeit zwischen beliebigen Messräumen (konsistent mit Def. 2.1 für $cal(F)' = cal(B)_1$)."
    },

    # ---------- 2.2a Einfache und Treppenfunktionen (pp. 36–38) ----------
    {
        "id": "Definition 2.7",
        "type": "Definition",
        "name": "Einfache Funktion",
        "chapter": 2,
        "section": "2.2",
        "page": 36,
        "stage": "stage-functions",
        "subgroup": "sub-simple",
        "importance": "core",
        "order": 1,
        "inclusion_box": "fn-simple",
        "summary": "$f = sum_(n=1)^N a_n bb(1)_(A_n)$ mit $a_n in overline(RR)$, $A_n subset Omega$",
        "prerequisites": ["$Omega in cal(M)_d$"],
        "statement": "Eine Funktion $f : Omega -> overline(RR)$ auf $Omega in cal(M)_d$ heißt einfache Funktion, falls sie als $f = sum_(n=1)^N a_n bb(1)_(A_n)$ mit $a_n in overline(RR)$ und $A_n subset Omega$ geschrieben werden kann.",
        "proof": None,
        "proved": False,
        "role_note": "Endlichwertige Bausteine — noch ohne Endlichkeitsforderung an $ell_d(A_n)$ oder Reellwertigkeit."
    },
    {
        "id": "Bemerkung 2.8",
        "type": "Bemerkung",
        "name": "Standarddarstellung einfacher Funktionen",
        "chapter": 2,
        "section": "2.2",
        "page": 36,
        "stage": "stage-functions",
        "subgroup": "sub-simple",
        "importance": "supporting",
        "order": 2,
        "inclusion_box": "fn-simple",
        "summary": "Eindeutige Standarddarstellung: $a_n$ paarweise versch., $A_n$ Partition",
        "prerequisites": ["einfache Funktion $f = sum_(n=1)^N a_n bb(1)_(A_n)$"],
        "statement": "Fordert man, dass die Werte $a_n$ paarweise verschieden sind und die $A_n$ eine paarweise disjunkte Überdeckung von $Omega$ bilden, so ist die Darstellung eindeutig (Standarddarstellung).",
        "proof": None,
        "proved": False,
        "role_note": "Macht Niveaumengen $A_n = {f = a_n}$ eindeutig ablesbar."
    },
    {
        "id": "Korollar 2.9",
        "type": "Korollar",
        "name": "Messbarkeit einfacher Funktionen",
        "chapter": 2,
        "section": "2.2",
        "page": 36,
        "stage": "stage-functions",
        "subgroup": "sub-simple",
        "importance": "supporting",
        "order": 3,
        "inclusion_box": "fn-simple",
        "summary": "$f = sum a_n bb(1)_(A_n)$ ist messbar, falls alle $A_n in cal(M)_d$",
        "prerequisites": ["einfache Funktion $f = sum_(n=1)^N a_n bb(1)_(A_n)$"],
        "statement": "Eine einfache Funktion $f = sum_(n=1)^N a_n bb(1)_(A_n)$ ist Lebesgue-messbar, falls alle $A_n$ ($n=1,dots,N$) Lebesgue-messbar sind.",
        "proof": "Für paarweise disjunkte $A_n in cal(M)_d$ ist ${f <= c}$ die Vereinigung jener $A_n$ mit $a_n <= c$, also in $cal(M)_d$. Ohne Disjunktheit auf die von den $A_n$ erzeugten Elementarstücke übergehen (Satz 2.4).",
        "proved": True,
        "role_note": "Verknüpft die Messbarkeit der Mengen $A_n$ direkt mit der Messbarkeit der Funktion $f$."
    },
    {
        "id": "Bemerkung 2.10",
        "type": "Bemerkung",
        "name": "Standarddarstellung und Messbarkeit",
        "chapter": 2,
        "section": "2.2",
        "page": 37,
        "stage": "stage-functions",
        "subgroup": "sub-simple",
        "importance": "supporting",
        "order": 4,
        "inclusion_box": "fn-simple",
        "summary": "In Standarddarstellung: $f$ messbar $<==>$ alle $A_n$ messbar",
        "prerequisites": ["Standarddarstellung von $f$ (Bemerkung 2.8)"],
        "statement": "In Standarddarstellung gilt $A_n = {f = a_n}$; damit ist $f$ genau dann Lebesgue-messbar, wenn alle $A_n$ Lebesgue-messbar sind.",
        "proof": None,
        "proved": False,
        "role_note": "Schließt die Rückrichtung für die Standarddarstellung."
    },
    {
        "id": "Definition 2.11",
        "type": "Definition",
        "name": "Treppenfunktion $T(Omega)$",
        "chapter": 2,
        "section": "2.2",
        "page": 37,
        "stage": "stage-functions",
        "subgroup": "sub-simple",
        "importance": "core",
        "order": 5,
        "inclusion_box": "fn-step",
        "summary": "Reelle einfache Funktion in Standarddarstellung mit $ell_d(A_n) < +oo$ ($a_n != 0$)",
        "prerequisites": ["$Omega in cal(M)_d$", "einfache Funktion in Standarddarstellung"],
        "statement": (
            "Eine in Standarddarstellung geschriebene, reellwertige einfache Funktion $f = sum_(n=1)^N a_n bb(1)_(A_n)$ ($a_n in RR$) heißt Treppenfunktion ($f in T(Omega)$), "
            "wenn alle $A_n$ Lebesgue-messbar sind und $ell_d(A_n) < +oo$ für alle $n$ mit $a_n != 0$ gilt."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Echte Teilklasse der einfachen messbaren Funktionen: garantiert endliche Integrale in Stufe C (3.2)!"
    },
    {
        "id": "Lemma 2.12",
        "type": "Lemma",
        "name": "Vektorraum der Treppenfunktionen",
        "chapter": 2,
        "section": "2.2",
        "page": 37,
        "stage": "stage-functions",
        "subgroup": "sub-simple",
        "importance": "supporting",
        "order": 6,
        "inclusion_box": "fn-step",
        "summary": "$T(Omega)$ ist ein Vektorraum und abgeschlossen unter Produkten $f g$",
        "prerequisites": ["Treppenfunktionen $f, g in T(Omega)$", "$a in RR$"],
        "statement": "Für Treppenfunktionen $f, g : Omega -> RR$ und $a in RR$ ist auch $a f + g in T(Omega)$ ($T(Omega)$ ist ein Vektorraum). Ferner ist auch $f g in T(Omega)$.",
        "proof": "Durch gemeinsame Verfeinerung der Zerlegungen $A_n inter B_m$ erhält man eine Darstellung mit messbaren Mengen; für Werte $!= 0$ gilt $ell_d(A_n inter B_m) < oo$.",
        "proved": True,
        "role_note": "Stellt die lineare Struktur für das Treppenintegral (Satz 3.3) bereit."
    },

    # ---------- 2.2b Approximation & Regularität (pp. 38–41) ----------
    {
        "id": "Satz 2.13",
        "type": "Satz",
        "name": "Approximationssatz",
        "chapter": 2,
        "section": "2.2",
        "page": 38,
        "stage": "stage-functions",
        "subgroup": "sub-approx",
        "importance": "core",
        "order": 1,
        "summary": "Jede messbare Funktion ist punktweiser Limes von Treppenfunktionen",
        "prerequisites": ["$Omega in cal(M)_d$", "$f : Omega -> overline(RR)$ Lebesgue-messbar"],
        "statement": (
            "Zu jeder Lebesgue-messbaren Funktion $f : Omega -> overline(RR)$ existiert eine Folge $(f_n)_(n >= 1)$ in $T(Omega)$ mit $lim_(n -> oo) f_n(x) = f(x)$ für alle $x in Omega$.\n"
            "• Ist $f >= 0$, kann $(f_n)_n$ punktweise monoton wachsend gewählt werden ($0 <= f_n arrow.tr f$).\n"
            "• Ist $f$ beschränkt, konvergiert $(f_n)_n$ auf beschränkten Teilmengen von $Omega$ gleichmäßig."
        ),
        "proof": "Für $f >= 0$ definiert man dyadische Abschneidungen $f_n(x) = (2^n and floor(2^n f(x)) / 2^n) bb(1)_([-2^n, 2^n]^d)(x) in T(Omega)$; diese wachsen monoton und konvergieren punktweise (auf beschr. Mengen für beschr. $f$ gleichmäßig). Allgemeines $f = f^+ - f^-$ folgt durch getrennte Approximation.",
        "proved": True,
        "role_note": "Zentrales Scharnier von Kapitel 2 zu Kapitel 3: Legitimiert das Integral über Approximation durch Treppen- bzw. einfache Funktionen."
    },
    {
        "id": "Satz 2.14",
        "type": "Satz",
        "name": "Egoroff",
        "chapter": 2,
        "section": "2.2",
        "page": 39,
        "stage": "stage-functions",
        "subgroup": "sub-approx",
        "importance": "core",
        "order": 2,
        "summary": "Auf $ell_d(Omega) < oo$: f.ü. Konvergenz wird fast gleichmäßig",
        "prerequisites": ["$Omega in cal(M)_d$ mit $ell_d(Omega) < +oo$", "$f_n : Omega -> overline(RR)$ messbar", "$f(x) = lim_(n -> oo) f_n(x) in RR$ f.ü."],
        "statement": (
            "Gilt $f_n -> f$ punktweise fast überall auf $Omega$ mit $ell_d(Omega) < +oo$ und $f$ reellwertig f.ü., so existiert zu jedem $epsilon > 0$ eine messbare Menge $A subset Omega$ mit:\n"
            "$ell_d(Omega without A) < epsilon$ und $f_n -> f$ gleichmäßig auf $A$."
        ),
        "proof": "Beweis als Übung im Skript (Konstruktion über $E_(k,m) = union.big_(n >= m) {|f_n - f| >= 1/k}$ und Stetigkeit von außen des endlichen Maßes). Beispiel 8 zeigt, dass $ell_d(Omega) < +oo$ unverzichtbar ist.",
        "proved": True,
        "role_note": "Regularitätsresultat: Fast-überall-Konvergenz ist auf endlichem Maßraum bis auf $epsilon$-Restmengen gleichmäßig."
    },
    {
        "id": "Satz 2.15",
        "type": "Satz",
        "name": "Lusin",
        "chapter": 2,
        "section": "2.2",
        "page": 40,
        "stage": "stage-functions",
        "subgroup": "sub-approx",
        "importance": "core",
        "order": 3,
        "summary": "Messbare f.ü. endliche Funktionen sind fast überall stetig eingeschränkt",
        "prerequisites": ["$Omega in cal(M)_d$", "$f : Omega -> overline(RR)$ messbar mit $|f(x)| < +oo$ f.ü.", "$epsilon > 0$"],
        "statement": (
            "Zu jeder messbaren Funktion $f : Omega -> overline(RR)$ mit $|f| < +oo$ f.ü. und jedem $epsilon > 0$ existiert eine abgeschlossene Menge $C subset Omega$ mit:\n"
            "$ell_d(Omega without C) < epsilon$ und $f|_C$ ist stetig."
        ),
        "proof": "Beweisidee: Für Indikatorfunktionen $bb(1)_A$ nutzt man Regularität (Satz 1.46: kompaktes $B subset A subset U$ offen) und Tietze/Abstandsfunktion zur stetigen Erweiterung. Für allgemeines $f$ approximiert man mit Treppenfunktionen $f_n -> f$ aus Satz 2.13, wendet das Indikator-Resultat mit $2^(-n) epsilon$ an und schneidet abgeschlossene Mengen so, dass gleichmäßige Konvergenz (Egoroff bzw. Tietze-Idee) Stetigkeit auf $C$ vererbt.",
        "proved": True,
        "role_note": "Regularitätsresultat: Zeigt die innere Verwandtschaft messbarer und stetiger Funktionen (aufbauend auf Satz 1.46 und Satz 2.13)."
    },
]
