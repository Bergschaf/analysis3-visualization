"""Stage E dataset: Mehrdimensionale Integration (Kapitel 3.9–3.10, 13 entries)."""

ENTRIES = [
    # ---------- 3.9 Integration über Produkträume (pp. 65–71) ----------
    {
        "id": "Definition 3.34",
        "type": "Definition",
        "name": "Iterierte Integrale und Doppelintegrierbarkeit",
        "chapter": 3,
        "section": "3.9",
        "page": 65,
        "stage": "stage-prod",
        "subgroup": "sub-product",
        "importance": "core",
        "order": 1,
        "summary": "$integral_(RR^d) integral_(RR^(d')) f(x,y) dif ell_(d')(y) dif ell_d(x)$ und Doppelintegrierbarkeit",
        "prerequisites": ["$f : RR^d times RR^(d') -> overline(RR)$", "$f(x, dot)$ für f.a. $x$ quasiintegrierbar", "$F(x) = integral_(RR^(d')) f(x, dot) dif ell_(d')$ quasiintegrierbar"],
        "statement": (
            "Ist $f(x, dot)$ für f.a. $x in RR^d$ quasiintegrierbar und $F(x) := integral_(RR^(d')) f(x, dot) dif ell_(d')$ (bzw. $0$ sonst) quasiintegrierbar über $RR^d$, definieren wir:\n"
            "$integral_(RR^d) integral_(RR^(d')) f(x, y) dif ell_(d')(y) dif ell_d(x) := integral_(RR^d) F dif ell_d$ (analog in umgekehrter Reihenfolge).\n"
            "$f$ heißt doppelintegrierbar, falls beide iterierte Integrale existieren und endlich sind."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Definiert iterierte Integrale — zunächst ohne Garantie, dass beide Reihenfolgen übereinstimmen."
    },
    {
        "id": "Lemma 3.35",
        "type": "Lemma",
        "name": "Linearität iterierter Integrale",
        "chapter": 3,
        "section": "3.9",
        "page": 65,
        "stage": "stage-prod",
        "subgroup": "sub-product",
        "importance": "supporting",
        "order": 2,
        "summary": "Linearkombination $a f + g$ doppelintegrierbarer Fktn. bleibt doppelintegrierbar",
        "prerequisites": ["$f, g : RR^d times RR^(d') -> RR$ (reellwertig!) doppelintegrierbar", "$a in RR$"],
        "statement": (
            "Sind $f, g : RR^d times RR^(d') -> RR$ doppelintegrierbar und $a in RR$, so ist auch $a f + g$ doppelintegrierbar und es gilt:\n"
            "$integral_(RR^d) integral_(RR^(d')) (a f + g) dif ell_(d') dif ell_d = a integral_(RR^d) integral_(RR^(d')) f dif ell_(d') dif ell_d + integral_(RR^d) integral_(RR^(d')) g dif ell_(d') dif ell_d$ (analog umgekehrt)."
        ),
        "proof": "Auf der Vereinigung der Nullmengen, wo $f(x, dot), g(x, dot)$ nicht quasiintegrierbar oder $|F(x)|, |G(x)| = +oo$ sind, bleibt das äußere Integral unverändert; innen und außen greift Satz 3.17.",
        "proved": True,
        "role_note": "Bereitet Schritt (II) für Treppenfunktionen in Cavalieri und Fubini vor."
    },
    {
        "id": "Lemma 3.36",
        "type": "Lemma",
        "name": "Monotone Konvergenz iterierter Integrale",
        "chapter": 3,
        "section": "3.9",
        "page": 66,
        "stage": "stage-prod",
        "subgroup": "sub-product",
        "importance": "supporting",
        "order": 3,
        "summary": "Limes und iteriertes Integral vertauschen für monotone $f_n >= 0$ mit endlichem Sup.",
        "prerequisites": [
            "$f_n : RR^d times RR^(d') -> [0, +oo]$ doppelintegrierbar",
            "(a) $f_n arrow.tr f$ mit $sup_n integral integral f_n < oo$ (in beiden Reihenfolgen) ODER (b) $f_n arrow.br f$"
        ],
        "statement": (
            "Unter (a) ($f_n arrow.tr f$ mit beschränkten iterierten Integralen) oder (b) ($f_n arrow.br f$) ist auch $f = lim f_n$ doppelintegrierbar und es gilt:\n"
            "$integral_(RR^d) integral_(RR^(d')) lim_(n -> oo) f_n dif ell_(d')(y) dif ell_d(x) = lim_(n -> oo) integral_(RR^d) integral_(RR^(d')) f_n dif ell_(d')(y) dif ell_d(x)$ (analog umgekehrt)."
        ),
        "proof": "Übung (zweifache Anwendung der monotonen Konvergenz bzw. majorisierten Konvergenz bei (b)).",
        "proved": True,
        "role_note": "Wird im Grenzübergang von Treppenfunktionen zu allgemeinen Funktionen in Cavalieri (Satz 3.37) und Fubini (Satz 3.38) genutzt."
    },
    {
        "id": "Satz 3.37",
        "type": "Satz",
        "name": "Prinzip von Cavalieri",
        "chapter": 3,
        "section": "3.9",
        "page": 66,
        "stage": "stage-prod",
        "subgroup": "sub-product",
        "importance": "core",
        "order": 4,
        "summary": "Maß durch Integration der Schnitte: $ell_(d+d')(Omega) = integral_(RR^d) ell_(d')(Omega_x) dif ell_d(x)$",
        "prerequisites": ["$Omega in cal(M)_(d+d')$ mit endlichem Maß $ell_(d+d')(Omega) < +oo$"],
        "statement": (
            "Für $Omega in cal(M)_(d+d')$ mit $ell_(d+d')(Omega) < oo$ gelten:\n"
            "(i) Für $ell_d$-f.a. $x in RR^d$ ist der $x$-Schnitt $Omega_x = {y in RR^(d') : (x, y) in Omega}$ in $cal(M)_(d')$ mit $ell_(d')(Omega_x) < oo$.\n"
            "(ii) $m(x) = ell_(d')^*(Omega_x)$ ist integrierbar und erfüllt $integral_(RR^d) m dif ell_d = ell_(d+d')(Omega)$ (analog für $y$-Schnitte)."
        ),
        "proof": "Beweisidee: (I) Produktquader $Q = P times R$ über Lemma 3.35 auf endliche Vereinigungen. (II) Offene Mengen über abzählbare Quader und Lemma 3.36(a). (III) $G_delta$-Mengen $inter U_n$ über Lemma 3.36(b). (IV) Beliebiges $Omega$ mittels Regularität (Satz 1.46) als $G_delta without N$ (Nullmenge separat).",
        "proved": True,
        "role_note": "Geometrischer Schlüssel für Indikatorfunktionen: Liefert Schritt (I) im Beweis von Fubini!"
    },
    {
        "id": "Satz 3.38",
        "type": "Satz",
        "name": "Satz von Fubini",
        "chapter": 3,
        "section": "3.9",
        "page": 69,
        "stage": "stage-prod",
        "subgroup": "sub-product",
        "importance": "core",
        "order": 5,
        "summary": "$f$ integrierbar $==> integral integral f dif ell_(d') dif ell_d = integral f dif ell_(d+d') = integral integral f dif ell_d dif ell_(d')$",
        "prerequisites": ["$f : RR^d times RR^(d') -> overline(RR)$ Lebesgue-integrierbar"],
        "statement": (
            "Ist $f : RR^d times RR^(d') -> overline(RR)$ Lebesgue-integrierbar, so ist $f$ auch doppelintegrierbar, und die iterierten Integrale stimmen mit dem Produktintegral überein:\n"
            "$integral_(RR^d) integral_(RR^(d')) f(x, y) dif ell_(d')(y) dif ell_d(x) = integral_(RR^(d+d')) f dif ell_(d+d') = integral_(RR^(d')) integral_(RR^d) f(x, y) dif ell_d(x) dif ell_(d')(y)$."
        ),
        "proof": "Beweisidee: (I) Indikatoren $bb(1)_Omega$ ($ell_(d+d')(Omega) < oo$) nach Cavalieri (Satz 3.37). (II) Treppenfunktionen per Lemma 3.35. (III) Nichtnegative integrierbare $g$ via $0 <= g_n arrow.tr g$ (Satz 2.13) und Lemma 3.36(a). (IV) Allgemeines $f = f^+ - f^-$ mittels Lemma 3.35.",
        "proved": True,
        "role_note": "Fubini (Hypothese: $f$ integrierbar!): Garantiert Existenz, Endlichkeit und Vertauschbarkeit iterierter Integrale."
    },
    {
        "id": "Korollar 3.39",
        "type": "Korollar",
        "name": "Monotone Konvergenz iteriert (unbeschränkt)",
        "chapter": 3,
        "section": "3.9",
        "page": 70,
        "stage": "stage-prod",
        "subgroup": "sub-product",
        "importance": "supporting",
        "order": 6,
        "summary": "Lemma 3.36(a) gilt ohne Beschränktheit (evtl. $+oo = +oo$)",
        "prerequisites": ["$f_n : RR^d times RR^(d') -> [0, +oo]$ doppelintegrierbar (bzw. in $[0, +oo]$) mit $f_n arrow.tr f$"],
        "statement": "Die Gleichungen aus Lemma 3.36 bleiben bei $f_n arrow.tr f$ richtig, wenn man auf die Beschränktheit der iterierten Integrale verzichtet (dann ggf. $+oo$ auf beiden Seiten).",
        "proof": "Identisch zu Lemma 3.36(a), unter Zulassung von $+oo$ als Grenzwert.",
        "proved": True,
        "role_note": "Ermöglicht den Übergang zu Tonelli (Satz 3.41) ohne Endlichkeitsannahme."
    },
    {
        "id": "Korollar 3.40",
        "type": "Korollar",
        "name": "Cavalieri für Mengen unendlichen Maßes",
        "chapter": 3,
        "section": "3.9",
        "page": 70,
        "stage": "stage-prod",
        "subgroup": "sub-product",
        "importance": "supporting",
        "order": 7,
        "summary": "Cavalieri-Schnittformel gilt für beliebige $Omega in cal(M)_(d+d')$ (auch $ell_(d+d')(Omega) = oo$)",
        "prerequisites": ["$Omega in cal(M)_(d+d')$ beliebig"],
        "statement": (
            "Für jedes $Omega in cal(M)_(d+d')$ sind für $ell_d$-f.a. $x in RR^d$ die Schnitte $Omega_x in cal(M)_(d')$, "
            "und $m(x) = ell_(d')^*(Omega_x)$ ist messbar mit $integral_(RR^d) m dif ell_d = ell_(d+d')(Omega)$."
        ),
        "proof": "Ausschöpfung $Omega_n = Omega inter [-n, n]^(d+d')$ (endliches Maß), Anwendung von Satz 3.37 auf $Omega_n$ und Monotone Konvergenz (Satz 3.12).",
        "proved": True,
        "role_note": "Schritt (I) für Tonelli (Satz 3.41)."
    },
    {
        "id": "Satz 3.41",
        "type": "Satz",
        "name": "Satz von Tonelli",
        "chapter": 3,
        "section": "3.9",
        "page": 71,
        "stage": "stage-prod",
        "subgroup": "sub-product",
        "importance": "core",
        "order": 8,
        "summary": "$f >= 0$ messbar $==>$ iterierte Integrale in $[0,+oo]$ gleich Produktintegral",
        "prerequisites": ["$f : RR^(d+d') -> [0, +oo]$ Lebesgue-messbar (ohne Integrierbarkeit!)"],
        "statement": (
            "Ist $f : RR^(d+d') -> [0, +oo]$ Lebesgue-messbar, so sind beide iterierten Integrale in $[0, +oo]$ definiert und stimmen mit dem Produktintegral überein:\n"
            "$integral_(RR^d) integral_(RR^(d')) f(x, y) dif ell_(d')(y) dif ell_d(x) = integral_(RR^(d+d')) f dif ell_(d+d') = integral_(RR^(d')) integral_(RR^d) f(x, y) dif ell_d(x) dif ell_(d')(y)$."
        ),
        "proof": "Analog zu Satz 3.38 (Fubini): (I) Indikatoren ggf. unendlichen Maßes (Korollar 3.40), (II) nichtnegative einfache Funktionen, (III) Approximation von unten und Korollar 3.39.",
        "proved": True,
        "role_note": "Tonelli (Hypothese: $f >= 0$ messbar!): erlaubt $+oo$ und dient vor allem dazu, Integrierbarkeit über $|f|$ zu testen (Korollar 3.42)."
    },
    {
        "id": "Korollar 3.42",
        "type": "Korollar",
        "name": "Satz von Fubini-Tonelli (kombiniert)",
        "chapter": 3,
        "section": "3.9",
        "page": 71,
        "stage": "stage-prod",
        "subgroup": "sub-product",
        "importance": "core",
        "order": 9,
        "summary": "Iteriertes Integral von $|f| < oo <==> f$ integrierbar $==>$ Fubini gilt",
        "prerequisites": ["$f : RR^(d+d') -> overline(RR)$ messbar"],
        "statement": (
            "Für jede messbare Funktion $f : RR^(d+d') -> overline(RR)$ gilt nach Tonelli:\n"
            "$integral_(RR^d) integral_(RR^(d')) |f(x, y)| dif ell_(d')(y) dif ell_d(x) = integral_(RR^(d+d')) |f| dif ell_(d+d') = integral_(RR^(d')) integral_(RR^d) |f(x, y)| dif ell_d(x) dif ell_(d')(y)$.\n"
            "Ist eines dieser Integrale endlich, so ist $f$ integrierbar und beide iterierten Integrale von $f$ stimmen mit $integral f dif ell_(d+d')$ überein."
        ),
        "proof": "Kombination von Satz 3.41 (Tonelli auf $|f| >= 0$), Satz 3.19 ($f$ integrierbar $<==> |f|$ integrierbar) und Satz 3.38 (Fubini).",
        "proved": True,
        "role_note": "Standard-Arbeitssatz in der Praxis: Erst $|f|$ iteriert integrieren (Tonelli), bei Endlichkeit auf $f$ anwenden (Fubini)."
    },

    # ---------- 3.10 Die Transformationsformel (pp. 72–76) ----------
    {
        "id": "Lemma 3.43",
        "type": "Lemma",
        "name": "1D-Substitutionsregel mit Betrag",
        "chapter": 3,
        "section": "3.10",
        "page": 72,
        "stage": "stage-prod",
        "subgroup": "sub-transform",
        "importance": "supporting",
        "order": 1,
        "summary": "$integral_RR f dif ell_1 = integral_RR (f compose phi) |phi'| dif ell_1$ für stetiges $f$ mit komp. Träger",
        "prerequisites": ["$f : RR -> RR$ stetig mit kompaktem Träger", "$phi : RR -> RR$ in $C^1$ mit $phi'(x) != 0 forall x$"],
        "statement": "Für stetiges $f : RR -> RR$ mit kompaktem Träger und $phi in C^1(RR)$ mit $phi'(x) != 0$ für alle $x in RR$ gilt $integral_RR f dif ell_1 = integral_RR (f compose phi) |phi'| dif ell_1$.",
        "proof": "$phi'$ wechselt kein Vorzeichen, also ist $phi$ streng monoton; die Betragsstriche an $|phi'|$ ersetzen das Vertauschen der Integrationsgrenzen bei fallendem $phi$ (über Satz 3.33 und klassische Substitution).",
        "proved": True,
        "role_note": "1D-Motivation für $|det D Phi|$ statt $det D Phi$ im mehrdimensionalen Fall."
    },
    {
        "id": "Definition 3.44",
        "type": "Definition",
        "name": "$C^k$-Diffeomorphismus",
        "chapter": 3,
        "section": "3.10",
        "page": 73,
        "stage": "stage-prod",
        "subgroup": "sub-transform",
        "importance": "core",
        "order": 2,
        "summary": "Bijektion $Phi : U -> V$ offen, $Phi$ und $Phi^(-1)$ $k$-mal stetig diff'bar",
        "prerequisites": ["offene Mengen $U, V subset RR^d$", "$k >= 1$"],
        "statement": (
            "Für offene Mengen $U, V subset RR^d$ heißt $Phi : U -> V$ ein $C^k$-Diffeomorphismus, "
            "falls $Phi$ bijektiv ist und sowohl $Phi$ als auch $Phi^(-1)$ $k$-mal stetig differenzierbar sind "
            "(damit ist $D Phi|_x$ überall invertierbar mit $D(Phi^(-1))|_(Phi(x)) = (D Phi|_x)^(-1)$)."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Präzisiert die zulässigen Koordinatentransformationen im $RR^d$."
    },
    {
        "id": "Satz 3.45",
        "type": "Satz",
        "name": "Bildmaß-Abschätzung unter $C^1$-Diffeomorphismen",
        "chapter": 3,
        "section": "3.10",
        "page": 73,
        "stage": "stage-prod",
        "subgroup": "sub-transform",
        "importance": "core",
        "order": 3,
        "summary": "$Phi(Omega) in cal(M)_d$ und $ell_d(Phi(Omega)) <= integral_Omega |det D Phi| dif ell_d$",
        "prerequisites": ["$U, V subset RR^d$ offen", "$Phi : U -> V$ $C^1$-Diffeomorphismus", "$Omega subset U$ Lebesgue-messbar"],
        "statement": (
            "Sind $U, V subset RR^d$ offen und $Phi : U -> V$ ein $C^1$-Diffeomorphismus, so gilt für alle Lebesgue-messbaren $Omega subset U$:\n"
            "$Phi(Omega) in cal(M)_d$ und $ell_d(Phi(Omega)) <= integral_Omega |det D Phi| dif ell_d$."
        ),
        "proof": (
            "(I) Auf kompaktem $K subset U$ approximiert man $Phi$ auf kleinen Quadern durch die Linearisierung $D Phi|_x$, schätzt das Bildvolumen mittels Kubatur/Fubini (Satz 3.38) sowie majorisierter Konvergenz (Satz 3.31) ab. "
            "(II) Übergang zu beliebigen offenen Teilmengen $U_n arrow.tr U$ mit monotoner Konvergenz (Satz 3.12). (III) Nullmengen werden auf Nullmengen abgebildet; mit Regularität (Satz 1.46) folgt Messbarkeit von $Phi(Omega)$ und die Ungleichung."
        ),
        "proved": True,
        "role_note": "Entscheidende Vorarbeit: Mit nur der Ungleichung $<=$ folgt die Gleichheit in Satz 3.46 durch Anwenden auf $Phi^(-1)$!"
    },
    {
        "id": "Satz 3.46",
        "type": "Satz",
        "name": "Transformationsformel",
        "chapter": 3,
        "section": "3.10",
        "page": 76,
        "stage": "stage-prod",
        "subgroup": "sub-transform",
        "importance": "core",
        "order": 4,
        "summary": "$integral_V f dif ell_d = integral_U (f compose Phi) |det D Phi| dif ell_d$",
        "prerequisites": [
            "$U, V subset RR^d$ offen",
            "$Phi : U -> V$ $C^1$-Diffeomorphismus",
            "$f : V -> overline(RR)$ messbar bzw. quasiintegrierbar"
        ],
        "statement": (
            "Sind $U, V subset RR^d$ offen und $Phi : U -> V$ ein $C^1$-Diffeomorphismus, so ist für messbares $f : V -> RR$ auch $f compose Phi : U -> RR$ messbar, "
            "und für quasiintegrierbares $f$ gilt:\n"
            "$integral_V f dif ell_d = integral_U (f compose Phi) |det D Phi| dif ell_d$."
        ),
        "proof": (
            "Beweisidee: (I) Für $f >= 0$ genügt die Ungleichung $<=$, da Anwendung derselben auf $g = (f compose Phi)|det D Phi|$ mit $Phi^(-1)$ dank $|det D Phi| |det D(Phi^(-1))| = 1$ sofort $>=$ liefert. "
            "(II) Satz 3.45 liefert die Aussage für Indikatorfunktionen $bb(1)_(tilde(Omega))$; Linearität für einfache Funktionen, Satz 3.9 und Monotone Konvergenz (Satz 3.12) liefern alle $f >= 0$; Zerlegung $f = f^+ - f^-$ den allgemeinen Fall. "
            "(Polarkoordinaten-Beispiel S. 75–76: mit $Phi(r, phi) = (r cos phi, r sin phi)$ und $|det D Phi| = r$ plus Fubini folgt Kreisflächeninhalt $pi R^2$.)"
        ),
        "proved": True,
        "role_note": "Krönender Abschluss des Kurses: $|det D Phi|$ misst die lokale Volumenverzerrung bei Koordinatentransformationen."
    },
]
