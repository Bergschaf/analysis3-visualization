"""Stage D dataset: Funktionenräume und Konvergenzsätze (Kapitel 3.6–3.8, 12 entries)."""

ENTRIES = [
    # ---------- 3.6 Der Raum L¹(Ω) und Lᵖ(Ω) (pp. 56–59) ----------
    {
        "id": "Lemma 3.22",
        "type": "Lemma",
        "name": "Invarianz unter fast-überall-Gleichheit",
        "chapter": 3,
        "section": "3.6",
        "page": 56,
        "stage": "stage-convergence",
        "subgroup": "sub-l1",
        "importance": "supporting",
        "order": 1,
        "summary": "$g tilde f$ ($g = f$ f.ü.) $==> g$ integrierbar und $integral g = integral f$",
        "prerequisites": ["$f : Omega -> overline(RR)$ integrierbar", "$g tilde f$ ($g = f$ fast überall)"],
        "statement": "Ist $f : Omega -> overline(RR)$ integrierbar und $g tilde f$ ($f = g$ fast überall), so ist auch $g$ integrierbar und es gelten $|f - g|_1 = 0$ sowie $integral_Omega f dif ell_d = integral_Omega g dif ell_d$.",
        "proof": "Auf $A^plus.minus = {f^plus.minus != g^plus.minus}$ (Nullmengen) verschwindet jedes Teilintegral; Modifikation einfacher Untersummen $h$ zu $h bb(1)_(Omega without A^+)$ ändert deren Integral nicht, sodass $integral g^plus.minus = integral f^plus.minus$ und mit Lemma 3.15 $|f - g|_1 = 0$ folgt.",
        "proved": True,
        "role_note": "Macht das Integral auf Äquivalenzklassen $[f]$ modulo fast-überall-Gleichheit wohldefiniert."
    },
    {
        "id": "Lemma 3.23",
        "type": "Lemma",
        "name": "Verträglichkeit von Äquivalenzklassen",
        "chapter": 3,
        "section": "3.6",
        "page": 57,
        "stage": "stage-convergence",
        "subgroup": "sub-l1",
        "importance": "supporting",
        "order": 2,
        "summary": "$a tilde(f) tilde a f$ und Summe endlicher Repräsentanten wohldefiniert",
        "prerequisites": ["$f, g$ integrierbar", "$tilde(f) tilde f$, $tilde(g) tilde g$", "$a in RR$"],
        "statement": (
            "Sind $f, g : Omega -> overline(RR)$ integrierbar mit $tilde(f) tilde f$, $tilde(g) tilde g$ und $a in RR$, so gelten:\n"
            "$a tilde(f) tilde a f$ und $f bb(1)_({|f| < +oo}) + g bb(1)_({|g| < +oo}) tilde tilde(f) bb(1)_({|tilde(f)| < +oo}) + tilde(g) bb(1)_({|tilde(g)| < +oo})$."
        ),
        "proof": "Übung (über Nullmengen ${|f| = oo}$, ${tilde(f) != f}$ etc. nach Lemma 3.21(ii)).",
        "proved": True,
        "role_note": "Rechtfertigt die Vektorraumoperationen auf Äquivalenzklassen in Definition 3.24."
    },
    {
        "id": "Definition 3.24",
        "type": "Definition",
        "name": "Normierter Raum $L^1(Omega)$",
        "chapter": 3,
        "section": "3.6",
        "page": 57,
        "stage": "stage-convergence",
        "subgroup": "sub-l1",
        "importance": "core",
        "order": 3,
        "summary": "$L^1(Omega) := {[f] : f \" integrierbar\"}$ als Vektorraum modulo f.ü.",
        "prerequisites": ["$Omega in cal(M)_d$", "Äquivalenzrelation $tilde$ (fast überall gleich)"],
        "statement": (
            "Mit $L^1((Omega, cal(M)_d, ell_d); RR) = L^1(Omega) := { [f] : f : Omega -> overline(RR) \" Lebesgue-integrierbar\" }$\n"
            "bezeichnen wir den Vektorraum der Äquivalenzklassen integrierbarer Funktionen modulo fast-überall-Gleichheit (auf dem jede Klasse einen reellwertigen Repräsentanten besitzt)."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Übergang von Halbnorm auf $cal(L)^1(Omega)$ zu Äquivalenzklassen $L^1(Omega)$, um Definitheit zu erzwingen."
    },
    {
        "id": "Korollar 3.25",
        "type": "Korollar",
        "name": "$L^1$-Norm",
        "chapter": 3,
        "section": "3.6",
        "page": 57,
        "stage": "stage-convergence",
        "subgroup": "sub-l1",
        "importance": "core",
        "order": 4,
        "summary": "$norm([f])_1 := integral_Omega |f| dif ell_d$ ist Norm auf $L^1(Omega)$",
        "prerequisites": ["Vektorraum $L^1(Omega)$ (Definition 3.24)"],
        "statement": "Auf dem Vektorraum $L^1(Omega)$ definiert $norm(dot)_1 : L^1(Omega) -> [0, +oo)$, $norm([f])_1 := integral_Omega |f| dif ell_d$, eine Norm.",
        "proof": "Definitheit ($norm([f])_1 = 0 <==> |f| = 0$ f.ü. $<==> [f] = 0_(L^1)$) folgt direkt aus Lemma 3.15; Repräsentantenunabhängigkeit aus Lemma 3.22; übrige Normaxiome vererben sich von Lemma 3.20.",
        "proved": True,
        "role_note": "Macht $L^1(Omega)$ zu einem normierten Raum (Basis der Funktionalanalysis)."
    },
    {
        "id": "Definition 3.26",
        "type": "Definition",
        "name": "Die Räume $L^p(Omega)$ und $L^oo(Omega)$",
        "chapter": 3,
        "section": "3.6",
        "page": 58,
        "stage": "stage-convergence",
        "subgroup": "sub-l1",
        "importance": "core",
        "order": 5,
        "summary": "$L^p(Omega)$ ($|f|^p in L^1$), wes. Supremum $op(\"ess sup\")$ und $L^oo(Omega)$",
        "prerequisites": ["$Omega in cal(M)_d$", "$p in [1, +oo)$ bzw. $p = +oo$"],
        "statement": (
            "1. Für $p in [1, +oo)$: $cal(L)^p(Omega) := { f : Omega -> RR : f \" messbar, \" |f|^p in cal(L)^1(Omega) }$, $L^p(Omega) = { [f] : f in cal(L)^p(Omega) }$.\n"
            "2. Das wesentliche Supremum von $g : Omega -> overline(RR)$ ist $op(\"ess sup\", limits: #true)_(x in Omega) g(x) := inf { c in RR : g(x) <= c \" f.ü. in \" Omega }$. $f$ heißt wesentlich beschränkt, falls $op(\"ess sup\") |f| < +oo$.\n"
            "3. Für $p = +oo$: $cal(L)^oo(Omega) := { f : Omega -> RR \" messbar und wes. beschränkt\" }$, $L^oo(Omega) = { [f] : f in cal(L)^oo(Omega) }$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Definiert die gesamte Skala der Lebesgue-Räume als eigenständige Geschwisterräume (Inklusionen $L^q subset L^p$ gelten nicht ohne $ell_d(Omega) < oo$!)."
    },
    {
        "id": "Bemerkung 3.27",
        "type": "Bemerkung",
        "name": "$L^p$-Normen",
        "chapter": 3,
        "section": "3.6",
        "page": 58,
        "stage": "stage-convergence",
        "subgroup": "sub-l1",
        "importance": "supporting",
        "order": 6,
        "summary": "$L^p(Omega)$ sind normierte Räume mit $norm([f])_p$ ($1 <= p <= oo$)",
        "prerequisites": ["Definition 3.26"],
        "statement": (
            "Analog zu $p = 1$ sind $cal(L)^p(Omega)$ und $L^p(Omega)$ Vektorräume, auf denen\n"
            "$norm([f])_p := (integral_Omega |f|^p dif ell_d)^(1/p)$ ($1 <= p < oo$) bzw. $norm([f])_oo := op(\"ess sup\", limits: #true)_(x in Omega) |f(x)|$\n"
            "eine Halbnorm auf $cal(L)^p(Omega)$ bzw. eine Norm auf $L^p(Omega)$ definiert."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Vervollständigt die Normstruktur für alle $p in [1, +oo]$."
    },

    # ---------- 3.7 Weitere Konvergenzsätze (pp. 59–62) ----------
    {
        "id": "Satz 3.28",
        "type": "Satz",
        "name": "Lemma von Fatou",
        "chapter": 3,
        "section": "3.7",
        "page": 59,
        "stage": "stage-convergence",
        "subgroup": "sub-convergence-thms",
        "importance": "core",
        "order": 1,
        "summary": "$f_n >= 0$ messbar, $f_n -> f$ pw. $==> integral_Omega f <= liminf_(n -> oo) integral_Omega f_n$",
        "prerequisites": ["$Omega in cal(M)_d$", "$f_n : Omega -> [0, +oo]$ messbar", "$f(x) := lim_(n -> oo) f_n(x)$ existiert punktweise"],
        "statement": (
            "Seien $f_1, f_2, dots : Omega -> [0, +oo]$ Lebesgue-messbar und punktweise existiere $f(x) := lim_(n -> oo) f_n(x)$ in $[0, +oo]$. Dann gilt:\n"
            "$integral_Omega f dif ell_d <= liminf_(n -> oo) integral_Omega f_n dif ell_d$."
        ),
        "proof": "Definiere $g_k := inf_(n >= k) f_n$ (messbar nach Satz 2.4). Dann ist $0 <= g_k <= g_(k+1)$ mit $g_k -> liminf f_n = f$ und $g_k <= f_n$ ($n >= k$). Satz 3.12 (Monotone Konvergenz) liefert $integral f = lim_(k -> oo) integral g_k <= liminf_(n -> oo) integral f_n$.",
        "proved": True,
        "role_note": "Verzichtet auf Monotonie von $(f_n)$ — der Preis ist eine Ungleichung statt Gleichheit. Direktes Bindeglied zwischen Satz 3.12 und Satz 3.31!"
    },
    {
        "id": "Korollar 3.29",
        "type": "Korollar",
        "name": "Fatou-Ungleichung mit $liminf$",
        "chapter": 3,
        "section": "3.7",
        "page": 60,
        "stage": "stage-convergence",
        "subgroup": "sub-convergence-thms",
        "importance": "supporting",
        "order": 2,
        "summary": "$integral_Omega liminf_(n -> oo) f_n dif ell_d <= liminf_(n -> oo) integral_Omega f_n dif ell_d$ ($f_n >= 0$)",
        "prerequisites": ["$Omega in cal(M)_d$", "$f_n : Omega -> [0, +oo]$ Lebesgue-messbar (ohne Konvergenzannahme!)"],
        "statement": "Für beliebige messbare Funktionen $f_1, f_2, dots : Omega -> [0, +oo]$ gilt $integral_Omega liminf_(n -> oo) f_n dif ell_d <= liminf_(n -> oo) integral_Omega f_n dif ell_d$.",
        "proof": "Übung (derselbe Beweis wie Satz 3.28 ohne Annahme, dass $lim f_n$ existiert).",
        "proved": True,
        "role_note": "Verallgemeinerte Fatou-Ungleichung, direkt angewandt in Lemma 3.30."
    },
    {
        "id": "Lemma 3.30",
        "type": "Lemma",
        "name": "Fatou mit integrierbarer Schranke",
        "chapter": 3,
        "section": "3.7",
        "page": 60,
        "stage": "stage-convergence",
        "subgroup": "sub-convergence-thms",
        "importance": "supporting",
        "order": 3,
        "summary": "Unter-/Oberschranke $g in L^1$ erlaubt Fatou für vorzeichenbehaftete $f_n$",
        "prerequisites": ["$Omega in cal(M)_d$", "$f_n : Omega -> overline(RR)$ messbar", "$g : Omega -> overline(RR)$ Lebesgue-integrierbar"],
        "statement": (
            "Für messbare $f_n : Omega -> overline(RR)$ und integrierbares $g : Omega -> overline(RR)$ gelten:\n"
            "(i) $g <= f_n ==> integral_Omega liminf_(n -> oo) f_n dif ell_d <= liminf_(n -> oo) integral_Omega f_n dif ell_d$\n"
            "(ii) $f_n <= g ==> integral_Omega limsup_(n -> oo) f_n dif ell_d >= limsup_(n -> oo) integral_Omega f_n dif ell_d$"
        ),
        "proof": "ad (i): Wende die Korollar-Variante des Lemmas von Fatou (Korollar 3.29 / Satz 3.28) auf die nichtnegativen Funktionen $g_n = f_n - g$ an (auf Nullmenge ${|g| = oo}$ auf $0$ gesetzt) und addiere $integral g in RR$. ad (ii): Analog mit $g - f_n >= 0$.",
        "proved": True,
        "role_note": "Technisches Scharnier zwischen Fatou (für $f_n >= 0$) und Majorisierter Konvergenz (für $|f_n| <= g$)."
    },
    {
        "id": "Satz 3.31",
        "type": "Satz",
        "name": "Majorisierte (dominierte) Konvergenz (Lebesgue)",
        "chapter": 3,
        "section": "3.7",
        "page": 61,
        "stage": "stage-convergence",
        "subgroup": "sub-convergence-thms",
        "importance": "core",
        "order": 4,
        "summary": "$f_n -> f$ f.ü. und $|f_n| <= g in L^1 ==> integral f_n -> integral f$ und $norm(f - f_n)_1 -> 0$",
        "prerequisites": [
            "$Omega in cal(M)_d$",
            "$f_n : Omega -> overline(RR)$ messbar mit $f(x) := lim_(n -> oo) f_n(x)$ f.ü.",
            "integrierbare Majorante $g : Omega -> [0, +oo]$ mit $|f_n(x)| <= g(x)$ f.ü."
        ],
        "statement": (
            "Gilt $f_n -> f$ fast überall und $|f_n| <= g$ fast überall für eine Lebesgue-integrierbare Majorante $g : Omega -> [0, +oo]$, so ist $f$ Lebesgue-integrierbar und es gelten:\n"
            "(i) $integral_Omega f dif ell_d = lim_(n -> oo) integral_Omega f_n dif ell_d$\n"
            "(ii) $lim_(n -> oo) integral_Omega |f - f_n| dif ell_d = 0$ ($L^1$-Konvergenz)"
        ),
        "proof": "(I) Messbarkeit von $f$ folgt aus Satz 2.4, Integrierbarkeit der $f_n$ aus $0 <= |f_n| <= g$ (Satz 3.19). Anwendung beider Teile von Lemma 3.30 auf $-g <= f_n <= g$ f.ü. liefert $limsup integral f_n <= integral f <= liminf integral f_n$ in $RR$. (II) folgt durch Anwendung von (I) auf $tilde(f)_n = |f - f_n| <= 2 g$.",
        "proved": True,
        "role_note": "Wichtigster Konvergenzsatz für Anwendungen: Eine integrierbare Majorante $g$ legitimiert den Grenzwerttausch."
    },

    # ---------- 3.8 Weitere Sätze / Brücke zu Riemann (pp. 63–64) ----------
    {
        "id": "Satz 3.32",
        "type": "Satz",
        "name": "Lebesgue-Kriterium für Riemann-Integrierbarkeit",
        "chapter": 3,
        "section": "3.8",
        "page": 63,
        "stage": "stage-convergence",
        "subgroup": "sub-riemann-bridge",
        "importance": "core",
        "order": 1,
        "summary": "Beschränktes $f : [a,b] -> RR$ Riemann-integr. $<==> f$ f.ü. stetig",
        "prerequisites": ["kompaktes Intervall $[a, b]$", "beschränkte Funktion $f : [a, b] -> RR$"],
        "statement": (
            "Eine beschränkte Funktion $f : [a, b] -> RR$ ist genau dann Riemann-integrierbar über $[a, b]$, "
            "wenn $f$ fast überall auf $[a, b]$ stetig ist, d. h. die Unstetigkeitsmenge $D = {x in [a, b] : f \" unstetig in \" x}$ Lebesguemaß Null hat ($ell_1(D) = 0$)."
        ),
        "proof": "Beweisidee: Zu $2^n$-Teilung wähle Treppenfunktionen $g_n <= f <= h_n$ entsprechend Unter-/Obersummen mit $g_n arrow.tr g$ und $h_n arrow.br h$. Monotone Konvergenz (Satz 3.12) liefert Riemann-Integrierbarkeit $<==> integral_([a,b]) (h - g) dif ell_1 = 0 <==> h = g$ f.ü. $<==> f$ stetig f.ü. (bis auf abzählbare Teilungspunkte).",
        "proved": True,
        "role_note": "Löst mit Mitteln der Maßtheorie exakt die Frage, welche Funktionen Riemann-integrierbar sind."
    },
    {
        "id": "Satz 3.33",
        "type": "Satz",
        "name": "Verträglichkeit von Riemann- und Lebesgue-Integral",
        "chapter": 3,
        "section": "3.8",
        "page": 64,
        "stage": "stage-convergence",
        "subgroup": "sub-riemann-bridge",
        "importance": "core",
        "order": 2,
        "summary": "Riemann-integrierbar $==>$ Lebesgue-integrierbar mit gleichem Integralwert",
        "prerequisites": ["$f : [a, b] -> RR$ Riemann-integrierbar"],
        "statement": (
            "Ist $f : [a, b] -> RR$ Riemann-integrierbar, so ist $f$ auch Lebesgue-integrierbar über $[a, b]$ und es gilt:\n"
            "$integral_([a,b]) f dif ell_1 = integral_a^b f(x) dif x$."
        ),
        "proof": "Beweisskizze (Übung): (I) Reduktion auf $f >= 0$. (II) Konstruktion einfacher Funktionen zu Riemannschen Ober-/Untersummen. (III) Grenzübergang zu Lebesgue-integrierbaren Funktionen, die f.ü. mit $f$ übereinstimmen.",
        "proved": True,
        "role_note": "Schlägt die Brücke zurück zur Analysis 1/2: Das Lebesgue-Integral ist eine echte Erweiterung des Riemann-Integrals."
    },
]
