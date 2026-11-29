"""Stage C dataset: Das Lebesgueintegral aufbauen (Kapitel 3.1–3.5, 21 entries)."""

ENTRIES = [
    # ---------- 3.2 Integral für Treppenfunktionen (pp. 45–46) ----------
    {
        "id": "Definition 3.1",
        "type": "Definition",
        "name": "Integral für Treppenfunktionen",
        "chapter": 3,
        "section": "3.2",
        "page": 45,
        "stage": "stage-integral",
        "subgroup": "sub-step",
        "importance": "core",
        "order": 1,
        "summary": "$integral_Omega f dif ell_d := sum_(n=1)^N a_n ell_d(A_n)$ für $f in T(Omega)$",
        "prerequisites": ["$Omega in cal(M)_d$", "Treppenfunktion $f = sum_(n=1)^N a_n bb(1)_(A_n) in T(Omega)$"],
        "statement": (
            "Für eine Treppenfunktion $f = sum_(n=1)^N a_n bb(1)_(A_n) in T(Omega)$ definieren wir:\n"
            "$integral_Omega f dif ell_d := sum_(n=1)^N a_n ell_d(A_n) in RR$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Erste Treppenstufe der Integralkonstruktion: endliche gewichtete Maßsumme (immer reell, da $ell_d(A_n) < oo$ für $a_n != 0$)."
    },
    {
        "id": "Bemerkung 3.2",
        "type": "Bemerkung",
        "name": "Darstellungsunabhängigkeit und Verallgemeinerung",
        "chapter": 3,
        "section": "3.2",
        "page": 45,
        "stage": "stage-integral",
        "subgroup": "sub-step",
        "importance": "supporting",
        "order": 2,
        "summary": "Unabhängig von Darstellung, reellwertig, auf beliebige Maßräume übertragbar",
        "prerequisites": ["Definition 3.1", "Konvention $0 dot (+oo) = 0$"],
        "statement": (
            "1) Das Integral hängt nicht von der konkreten Darstellung von $f$ ab.\n"
            "2) Es ist stets eine reelle Zahl ($ell_d(A_n) = +oo$ nur bei $a_n = 0$).\n"
            "3) Die Definition überträgt sich unverändert auf vektorwertige Treppenfunktionen und beliebige Maßräume."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Sichert Wohldefiniertheit der ersten Treppenstufe."
    },
    {
        "id": "Satz 3.3",
        "type": "Satz",
        "name": "Eigenschaften des Treppenintegrals",
        "chapter": 3,
        "section": "3.2",
        "page": 45,
        "stage": "stage-integral",
        "subgroup": "sub-step",
        "importance": "core",
        "order": 3,
        "summary": "Linearität, Monotonie und Normierung $integral_Omega 1 dif ell_d = ell_d(Omega)$",
        "prerequisites": ["$f, g in T(Omega)$", "$Omega in cal(M)_d$", "$a in RR$"],
        "statement": (
            "Für Treppenfunktionen $f, g in T(Omega)$ und $a in RR$ gelten:\n"
            "(i) Linearität: $integral_Omega (a f + g) dif ell_d = a integral_Omega f dif ell_d + integral_Omega g dif ell_d$\n"
            "(ii) Monotonie: $f(x) <= g(x) forall x in Omega ==> integral_Omega f dif ell_d <= integral_Omega g dif ell_d$\n"
            "(iii) Normierung: $integral_Omega 1 dif ell_d = ell_d(Omega)$ (für $ell_d(Omega) < oo$)"
        ),
        "proof": "(i) Übung über gemeinsame Verfeinerung (wie Lemma 2.12). (ii) folgt aus (i), angewandt auf $g - f >= 0$ in Standarddarstellung. (iii) direkt für $f = bb(1)_Omega$.",
        "proved": True,
        "role_note": "Vererbt die Grundeigenschaften eines Integrals an alle höheren Stufen der Konstruktion."
    },

    # ---------- 3.3 Nicht-negative einfache messbare Funktionen (pp. 46–48) ----------
    {
        "id": "Definition 3.4",
        "type": "Definition",
        "name": "Integral nichtnegativer einfacher Funktionen",
        "chapter": 3,
        "section": "3.3",
        "page": 46,
        "stage": "stage-integral",
        "subgroup": "sub-simple-nonneg",
        "importance": "core",
        "order": 1,
        "summary": "$integral_Omega f dif ell_d = sum_(k=1)^K y_k ell_d({f = y_k}) in [0, +oo]$",
        "prerequisites": ["$Omega in cal(M)_d$", "$f : Omega -> [0, +oo]$ messbar und einfach"],
        "statement": (
            "Für eine messbare einfache Funktion $f : Omega -> [0, +oo]$ mit paarweise verschiedenen Werten $y_1, dots, y_K in [0, +oo]$ definieren wir:\n"
            "$integral_Omega f dif ell_d := sum_(k=1)^K y_k ell_d({f = y_k}) in [0, +oo]$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Zweite Treppenstufe: Lässt Mengen mit Maß $+oo$ sowie den Funktionswert $+oo$ zu, da $f >= 0$ ($0 dot (+oo) = 0$, keine Differenzen $+oo - oo$)."
    },
    {
        "id": "Bemerkung 3.5",
        "type": "Bemerkung",
        "name": "Darstellung und Eigenschaften bei nichtneg. einfachen Fktn.",
        "chapter": 3,
        "section": "3.3",
        "page": 46,
        "stage": "stage-integral",
        "subgroup": "sub-simple-nonneg",
        "importance": "supporting",
        "order": 2,
        "summary": "Darstellungsunabhängig, pos. linear ($a >= 0$), monoton, normiert",
        "prerequisites": ["Definition 3.4"],
        "statement": "Auch für nichtnegative einfache Funktionen gilt $integral_Omega f dif ell_d = sum_(n=1)^N a_n ell_d(A_n)$ unabhängig von der Darstellung; positive Linearität ($a >= 0$), Monotonie und Normierung gelten analog.",
        "proof": None,
        "proved": False,
        "role_note": "Erweitert Satz 3.3 auf nichtnegative einfache Funktionen."
    },
    {
        "id": "Satz 3.6",
        "type": "Satz",
        "name": "Monotone Konvergenz für einfache Funktionen",
        "chapter": 3,
        "section": "3.3",
        "page": 46,
        "stage": "stage-integral",
        "subgroup": "sub-simple-nonneg",
        "importance": "core",
        "order": 3,
        "summary": "$0 <= f_n arrow.tr f$ (alle einfach messbar) $==> integral_Omega f_n -> integral_Omega f$",
        "prerequisites": ["$f_n : Omega -> [0, +oo]$ messbar, einfach mit $0 <= f_n arrow.tr f$", "$f$ einfach messbar"],
        "statement": (
            "Sind $f_1, f_2, dots : Omega -> [0, +oo]$ messbare einfache Funktionen mit $0 <= f_n <= f_(n+1)$ und ist $f = lim_(n -> oo) f_n$ wieder einfach, so gilt:\n"
            "$integral_Omega f dif ell_d = lim_(n -> oo) integral_Omega f_n dif ell_d$."
        ),
        "proof": "Monotonie gibt $I := lim integral f_n <= integral f$. Für die Umkehrung betrachtet man zu $lambda in (0,1)$ die Mengen $B_n = {f_n >= lambda f}$: diese wachsen gegen $Omega$ an; Stetigkeit von innen (Satz 1.42) auf jedem Niveau ${f = y_k}$ liefert $I >= lambda integral f$, dann $lambda arrow.tr 1$.",
        "proved": True,
        "role_note": "Vorläufer von Satz 3.12 und direktes Werkzeug für den Beweis von Satz 3.9 und Satz 3.12!"
    },
    {
        "id": "Satz 3.7",
        "type": "Satz",
        "name": "Induziertes Maß für einfache Funktionen",
        "chapter": 3,
        "section": "3.3",
        "page": 48,
        "stage": "stage-integral",
        "subgroup": "sub-simple-nonneg",
        "importance": "supporting",
        "order": 4,
        "summary": "$F(Omega) := integral_Omega f dif ell_d$ ist $sigma$-additiv auf $cal(M)_d$",
        "prerequisites": ["$f : RR^d -> [0, +oo]$ messbar und einfach"],
        "statement": "Für eine messbare einfache Funktion $f : RR^d -> [0, +oo]$ ist die Mengenfunktion $F : cal(M)_d -> [0, +oo]$, $F(Omega) = integral_Omega f dif ell_d$, $sigma$-additiv.",
        "proof": "Zerlege $f bb(1)_(A_n)$ auf disjunkten $A_n in cal(M)_d$ in $y_k bb(1)_({f = y_k} inter A_n)$ und nutze die $sigma$-Additivität von $ell_d$ (Satz 1.34).",
        "proved": True,
        "role_note": "Bereitet Satz 3.14 (Dichte-Maße) vor."
    },

    # ---------- 3.4 Nicht-negative messbare Funktionen (pp. 49–52) ----------
    {
        "id": "Definition 3.8",
        "type": "Definition",
        "name": "Integral nichtnegativer messbarer Funktionen",
        "chapter": 3,
        "section": "3.4",
        "page": 49,
        "stage": "stage-integral",
        "subgroup": "sub-nonneg",
        "importance": "core",
        "order": 1,
        "summary": "$integral_Omega f dif ell_d := sup { integral_Omega g dif ell_d : g \" einfach, \" 0 <= g <= f }$",
        "prerequisites": ["$Omega in cal(M)_d$", "$f : Omega -> [0, +oo]$ Lebesgue-messbar"],
        "statement": (
            "Für eine Lebesgue-messbare Funktion $f : Omega -> [0, +oo]$ definieren wir:\n"
            "$integral_Omega f dif ell_d := sup { integral_Omega g dif ell_d : g \" einfache messbare Funktion mit \" 0 <= g <= f \" auf \" Omega } in [0, +oo]$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Dritte Treppenstufe: Erweiterung auf beliebige nichtnegative messbare Funktionen mittels Supremum von Untersummen."
    },
    {
        "id": "Satz 3.9",
        "type": "Satz",
        "name": "Approximationsdarstellung des Integrals",
        "chapter": 3,
        "section": "3.4",
        "page": 49,
        "stage": "stage-integral",
        "subgroup": "sub-nonneg",
        "importance": "supporting",
        "order": 2,
        "summary": "$0 <= f_n arrow.tr f$ ($f_n$ einfach messbar) $==> integral_Omega f = lim integral_Omega f_n$",
        "prerequisites": ["$f : Omega -> [0, +oo]$ messbar", "$(f_n)$ nichtnegative einfache messbare Fktn. mit $f_n arrow.tr f$"],
        "statement": (
            "Sind $f : Omega -> [0, +oo]$ Lebesgue-messbar und $(f_n)_(n >= 1)$ eine Folge nichtnegativer messbarer einfacher Funktionen mit $f_n arrow.tr f$, so gilt:\n"
            "$integral_Omega f dif ell_d = lim_(n -> oo) integral_Omega f_n dif ell_d$."
        ),
        "proof": "$>=$ gilt per Supremum-Definition (Definition 3.8). Für beliebiges einfaches messbares $g <= f$ gilt $g_n := f_n and g arrow.tr g$; Satz 3.6 und Monotonie liefern $integral g = lim integral g_n <= lim integral f_n$.",
        "proved": True,
        "role_note": "Verbindet Definition 3.8 mit Satz 2.13 und ermöglicht den Beweis der Linearität in Satz 3.11."
    },
    {
        "id": "Bemerkung 3.10",
        "type": "Bemerkung",
        "name": "Youngsche Untersummen und alternative Definition",
        "chapter": 3,
        "section": "3.4",
        "page": 49,
        "stage": "stage-integral",
        "subgroup": "sub-nonneg",
        "importance": "supporting",
        "order": 3,
        "summary": "Satz 2.13 sichert existierende $f_n arrow.tr f$ (auch als Def. nutzbar)",
        "prerequisites": ["Definition 3.8", "Satz 3.9", "Approximationssatz 2.13"],
        "statement": "Satz 2.13 garantiert die Existenz einer monoton approximierenden Folge $f_n arrow.tr f$; Satz 3.9 erlaubt daher auch, $lim integral f_n$ als Integraldefinition zu verwenden.",
        "proof": None,
        "proved": False,
        "role_note": "Erklärt die Äquivalenz von Supremum- und Grenzwert-Zugang."
    },
    {
        "id": "Satz 3.11",
        "type": "Satz",
        "name": "Positive Linearität und Monotonie",
        "chapter": 3,
        "section": "3.4",
        "page": 49,
        "stage": "stage-integral",
        "subgroup": "sub-nonneg",
        "importance": "core",
        "order": 4,
        "summary": "$integral (a f + g) = a integral f + integral g$ ($a >= 0$) und Monotonie",
        "prerequisites": ["$f, g : Omega -> [0, +oo]$ messbar", "$a in [0, +oo]$"],
        "statement": (
            "Für messbare $f, g : Omega -> [0, +oo]$ und $a in [0, +oo]$ gelten:\n"
            "(i) Positive Linearität: $integral_Omega (a f + g) dif ell_d = a integral_Omega f dif ell_d + integral_Omega g dif ell_d$\n"
            "(ii) Monotonie: $f <= g ==> integral_Omega f dif ell_d <= integral_Omega g dif ell_d$"
        ),
        "proof": "ad (i): Approximiere $f$ und $g$ monoton von unten durch einfache Funktionen $f_n arrow.tr f$, $g_n arrow.tr g$; dann gilt $a f_n + g_n arrow.tr a f + g$, und Satz 3.9 überträgt die positive Linearität einfacher Funktionen (Bemerkung 3.5) auf den Limes. ad (ii) direkt aus Definition 3.8.",
        "proved": True,
        "role_note": "Sichert Linearität und Monotonie auf der vollen Klasse nichtnegativer messbarer Funktionen."
    },
    {
        "id": "Satz 3.12",
        "type": "Satz",
        "name": "Monotone Konvergenz (Beppo Levi)",
        "chapter": 3,
        "section": "3.4",
        "page": 50,
        "stage": "stage-integral",
        "subgroup": "sub-nonneg",
        "importance": "core",
        "order": 5,
        "summary": "$0 <= f_n arrow.tr f$ messbar $==> integral_Omega f dif ell_d = lim integral_Omega f_n dif ell_d$",
        "prerequisites": ["$Omega in cal(M)_d$", "$f_n : Omega -> [0, +oo]$ messbar mit $f_n <= f_(n+1)$", "$f = lim_(n -> oo) f_n$"],
        "statement": (
            "Sind $f_1, f_2, dots : Omega -> [0, +oo]$ Lebesgue-messbar mit $f_n(x) <= f_(n+1)(x)$ und $f(x) := lim_(n -> oo) f_n(x)$, so gilt:\n"
            "$integral_Omega f dif ell_d = lim_(n -> oo) integral_Omega f_n dif ell_d$."
        ),
        "proof": "Monotonie liefert $lim integral f_n <= integral f$. Für die Umkehrung reduziert man zunächst über Fall 1 (einfache $f_n$, mittels Satz 3.6 auf $f_n and g arrow.tr g$) und approximiert dann allgemeines $f_n$ durch ein Diagonalschema einfacher Funktionen $g_(n,k) arrow.tr f_n$ (Satz 2.13) sowie $h_l := max_(n <= l) g_(n,l) <= f_l$ mit $h_l arrow.tr f$.",
        "proved": True,
        "role_note": "Zentraler Struktursatz der gesamten Integrationstheorie: Legitimiert Grenzwerttausch bei monotonen Folgen und speist Fatou, Fubini/Tonelli und Transformationsformel."
    },
    {
        "id": "Korollar 3.13",
        "type": "Korollar",
        "name": "Vertauschung von Integral und Reihe",
        "chapter": 3,
        "section": "3.4",
        "page": 51,
        "stage": "stage-integral",
        "subgroup": "sub-nonneg",
        "importance": "supporting",
        "order": 6,
        "summary": "$integral_Omega (sum_(k=1)^oo g_k) dif ell_d = sum_(k=1)^oo integral_Omega g_k dif ell_d$ ($g_k >= 0$)",
        "prerequisites": ["$g_1, g_2, dots : Omega -> [0, +oo]$ Lebesgue-messbar"],
        "statement": "Für nichtnegative messbare Funktionen $g_k : Omega -> [0, +oo]$ gilt $integral_Omega (sum_(k=1)^oo g_k) dif ell_d = sum_(k=1)^oo integral_Omega g_k dif ell_d$.",
        "proof": "Übung: Anwendung von Satz 3.12 (Monotone Konvergenz) auf die Partialsummen $f_n = sum_(k=1)^n g_k$ mit Satz 3.11.",
        "proved": True,
        "role_note": "Unmittelbare Reihen-Anwendung von Satz 3.12."
    },
    {
        "id": "Satz 3.14",
        "type": "Satz",
        "name": "Integral als $sigma$-additives Maß",
        "chapter": 3,
        "section": "3.4",
        "page": 52,
        "stage": "stage-integral",
        "subgroup": "sub-nonneg",
        "importance": "supporting",
        "order": 7,
        "summary": "$F(Omega) := integral_Omega f dif ell_d$ ist $sigma$-additiv für messbares $f >= 0$",
        "prerequisites": ["$f : RR^d -> [0, +oo]$ messbar"],
        "statement": "Für messbares $f : RR^d -> [0, +oo]$ ist $F : cal(M)_d -> [0, +oo]$, $F(Omega) = integral_Omega f dif ell_d$, $sigma$-additiv.",
        "proof": "Übung (vgl. Satz 3.7, mit Korollar 3.13 für $f bb(1)_(union.dot A_n) = sum f bb(1)_(A_n)$).",
        "proved": True,
        "role_note": "Erweitert Satz 3.7 auf beliebige nichtnegative Dichten $f$."
    },
    {
        "id": "Lemma 3.15",
        "type": "Lemma",
        "name": "Verschwindendes Integral",
        "chapter": 3,
        "section": "3.4",
        "page": 52,
        "stage": "stage-integral",
        "subgroup": "sub-nonneg",
        "importance": "supporting",
        "order": 8,
        "summary": "$integral_Omega f dif ell_d = 0$ ($f >= 0$) $==> f = 0$ fast überall",
        "prerequisites": ["$f : Omega -> [0, +oo]$ messbar", "$integral_Omega f dif ell_d = 0$"],
        "statement": "Gilt $integral_Omega f dif ell_d = 0$ für messbares $f : Omega -> [0, +oo]$, so ist $f = 0$ fast überall in $Omega$.",
        "proof": "Für jedes $k in NN$ ist ${f >= 1/k}$ eine Nullmenge (sonst hätte $1/k bb(1)_({f >= 1/k}) <= f$ positives Integral); damit ist auch ${f > 0} = union.big_(k >= 1) {f >= 1/k}$ eine Nullmenge.",
        "proved": True,
        "role_note": "Fundament für die Definitheit der $L^1$-Norm (Korollar 3.25) und die fast-überall-Äquivalenz."
    },

    # ---------- 3.5 Allgemeine messbare & integrierbare Funktionen (pp. 52–55) ----------
    {
        "id": "Definition 3.16",
        "type": "Definition",
        "name": "Quasi- und Lebesgue-Integrierbarkeit",
        "chapter": 3,
        "section": "3.5",
        "page": 52,
        "stage": "stage-integral",
        "subgroup": "sub-signed",
        "importance": "core",
        "order": 1,
        "summary": "$integral f := integral f^+ - integral f^-$ (quasiintegr.: in $overline(RR)$, integr.: in $RR$)",
        "prerequisites": ["$Omega in cal(M)_d$", "$f : Omega -> overline(RR)$ Lebesgue-messbar"],
        "statement": (
            "Für messbares $f : Omega -> overline(RR)$ definieren wir:\n"
            "$integral_Omega f dif ell_d := integral_Omega f^+ dif ell_d - integral_Omega f^- dif ell_d$,\n"
            "sofern die Differenz in $overline(RR)$ definiert ist (nicht $+oo - oo$).\n"
            "• Dann heißt $f$ quasiintegrierbar.\n"
            "• Existiert das Integral in $RR$ (beide Teile endlich), heißt $f$ Lebesgue-integrierbar."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Vierte und abschließende Treppenstufe: Erweiterung auf vorzeichenbehaftete Funktionen durch Zerlegung $f = f^+ - f^-$."
    },
    {
        "id": "Satz 3.17",
        "type": "Satz",
        "name": "Linearität und Monotonie für integrierbare Funktionen",
        "chapter": 3,
        "section": "3.5",
        "page": 52,
        "stage": "stage-integral",
        "subgroup": "sub-signed",
        "importance": "supporting",
        "order": 2,
        "summary": "Integrabilität via $f^plus.minus$, homogene Skalierung, Additivität, Monotonie",
        "prerequisites": ["$Omega in cal(M)_d$", "$f, g : Omega -> overline(RR)$ messbar (bzw. reell und integrierbar)", "$a in RR$"],
        "statement": (
            "Für messbare $f, g : Omega -> overline(RR)$ gelten:\n"
            "(i) $f$ ist genau dann Lebesgue-integrierbar, wenn $integral_Omega f^+ dif ell_d < oo$ und $integral_Omega f^- dif ell_d < oo$\n"
            "(ii) Ist $f$ quasiintegrierbar und $a in RR$, so ist $a f$ quasiintegrierbar mit $integral_Omega a f dif ell_d = a integral_Omega f dif ell_d$\n"
            "(iii) Sind $f, g$ reellwertig und integrierbar, gilt $integral_Omega (f + g) = integral_Omega f + integral_Omega g$\n"
            "(iv) Sind $f, g$ reellwertig, integrierbar mit $f <= g$, so gilt $integral_Omega f <= integral_Omega g$"
        ),
        "proof": "Folgt durch Zerlegung in Positiv- und Negativteil aus Satz 3.11 (positive Linearität & Monotonie für nichtnegative Funktionen).",
        "proved": True,
        "role_note": "Überträgt Linearität und Monotonie auf die vierte Treppenstufe."
    },
    {
        "id": "Definition 3.18",
        "type": "Definition",
        "name": "Raum $cal(L)^1(Omega)$",
        "chapter": 3,
        "section": "3.5",
        "page": 54,
        "stage": "stage-integral",
        "subgroup": "sub-signed",
        "importance": "core",
        "order": 3,
        "summary": "$cal(L)^1(Omega) := { f : Omega -> RR : f \" Lebesgue-integrierbar\" }$",
        "prerequisites": ["$Omega in cal(M)_d$", "Lebesgue-Integrierbarkeit (Definition 3.16)"],
        "statement": (
            "Mit $cal(L)^1((Omega, cal(M)_d, ell_d); RR) = cal(L)^1(Omega) := { f : Omega -> RR : f \" Lebesgue-integrierbar\" }$ "
            "bezeichnen wir den Vektorraum der reellwertigen Lebesgue-integrierbaren Funktionen auf $Omega$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Definiert den Funktionenraum vor dem Übergang zu f.ü.-Äquivalenzklassen in Stufe D (3.6)."
    },
    {
        "id": "Satz 3.19",
        "type": "Satz",
        "name": "Betragskriterium und Dreiecksungleichung",
        "chapter": 3,
        "section": "3.5",
        "page": 54,
        "stage": "stage-integral",
        "subgroup": "sub-signed",
        "importance": "core",
        "order": 4,
        "summary": "$f$ integrierbar $<==> |f|$ integrierbar; $|integral_Omega f| <= integral_Omega |f|$",
        "prerequisites": ["$Omega in cal(M)_d$", "$f : Omega -> overline(RR)$ Lebesgue-messbar(!)"],
        "statement": (
            "Eine Lebesgue-messbare Funktion $f : Omega -> overline(RR)$ ist genau dann Lebesgue-integrierbar, wenn $|f|$ Lebesgue-integrierbar ist.\n"
            "In diesem Fall (sowie für quasiintegrierbares $f$) gilt die Dreiecksungleichung:\n"
            "$|integral_Omega f dif ell_d| <= integral_Omega |f| dif ell_d$."
        ),
        "proof": "Übung: Mit $|f| = f^+ + f^-$ folgt $integral |f| = integral f^+ + integral f^-$; dies ist genau dann endlich, wenn beide Summanden endlich sind (Satz 3.17(i)). Außerdem $|integral f^+ - integral f^-| <= integral f^+ + integral f^-$.",
        "proved": True,
        "role_note": "Eines der wichtigsten Kriterien der Analysis: Integrierbarkeit testet man durch Abschätzen von $|f|$ (Basis für Majorisierte Konvergenz!)."
    },
    {
        "id": "Lemma 3.20",
        "type": "Lemma",
        "name": "Halbnorm $|dot|_1$ auf $cal(L)^1(Omega)$",
        "chapter": 3,
        "section": "3.5",
        "page": 54,
        "stage": "stage-integral",
        "subgroup": "sub-signed",
        "importance": "supporting",
        "order": 5,
        "summary": "$|f|_1 := integral_Omega |f| dif ell_d$ ist Halbnorm auf $cal(L)^1(Omega)$",
        "prerequisites": ["$Omega in cal(M)_d$", "$f, g in cal(L)^1(Omega)$", "$a in RR$"],
        "statement": (
            "$|dot|_1 : cal(L)^1(Omega) -> [0, +oo)$, $|f|_1 := integral_Omega |f| dif ell_d$, ist eine Halbnorm:\n"
            "(i) $|0|_(1) = 0$\n"
            "(ii) $|a f|_1 = |a| |f|_1$\n"
            "(iii) $|f + g|_1 <= |f|_1 + |g|_1$"
        ),
        "proof": "Folgt aus Linearität und Monotonie des Integrals sowie punktweiser Dreiecksungleichung $|f(x)+g(x)| <= |f(x)| + |g(x)|$.",
        "proved": True,
        "role_note": "Noch keine echte Norm auf $cal(L)^1(Omega)$, da $|f|_1 = 0$ nur $f = 0$ fast überall impliziert (Lemma 3.15) — motiviert Äquivalenzklassen in 3.6."
    },
    {
        "id": "Lemma 3.21",
        "type": "Lemma",
        "name": "Endlichkeits- und Nullmengen-Eigenschaften",
        "chapter": 3,
        "section": "3.5",
        "page": 55,
        "stage": "stage-integral",
        "subgroup": "sub-signed",
        "importance": "supporting",
        "order": 6,
        "summary": "$f$ integrierbar $==> ell_d({|f| >= alpha}) < oo$, $ell_d({|f|=oo})=0$, Nullmengen-Integral $=0$",
        "prerequisites": ["$f : Omega -> overline(RR)$ Lebesgue-integrierbar über $Omega in cal(M)_d$"],
        "statement": (
            "Ist $f : Omega -> overline(RR)$ Lebesgue-integrierbar, so gilt:\n"
            "(i) $ell_d({|f| >= alpha}) < oo$ für jedes $alpha > 0$ (Tschebyscheff/Markov)\n"
            "(ii) $ell_d({|f| = +oo}) = 0$\n"
            "(iii) $ell_d(Omega) = 0 ==> integral_Omega f dif ell_d = 0$"
        ),
        "proof": "ad (i): Mit Satz 3.19 gilt $alpha ell_d({|f| >= alpha}) = integral_Omega alpha bb(1)_({|f| >= alpha}) dif ell_d <= integral_Omega |f| dif ell_d < +oo$. (ii), (iii): Übung (via ${|f| = oo} = inter.big_(n >= 1) {|f| >= n}$ bzw. Definition 3.8).",
        "proved": True,
        "role_note": "Zeigt, dass integrierbare Funktionen automatisch fast überall endlich sind — Rechtfertigung für Repräsentantenwechsel in Stufe D."
    },
]
