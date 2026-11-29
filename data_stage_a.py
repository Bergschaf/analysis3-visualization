"""Stage A dataset: Vom Volumen zum Lebesguemaß (Kapitel 1, 1.1–1.5, 48 entries)."""

ENTRIES = [
    # ---------- 1.1 Maßprobleme (pp. 7–9) ----------
    {
        "id": "Definition 1.1",
        "type": "Definition",
        "name": "Schweres Maßproblem",
        "chapter": 1,
        "section": "1.1",
        "page": 8,
        "stage": "stage-measure",
        "subgroup": "sub-obstruction",
        "importance": "core",
        "order": 1,
        "inclusion_box": "set-power",
        "summary": "Maß auf $cal(P)(RR^d)$: $sigma$-additiv, normiert, bewegungsinvariant",
        "prerequisites": ["Grundraum $RR^d$", "Potenzmenge $cal(P)(RR^d)$"],
        "statement": (
            "Gesucht ist eine Abbildung $mu : cal(P)(RR^d) -> [0, +oo]$ mit:\n"
            "(i) $mu(emptyset) = 0$\n"
            "(ii) $sigma$-Additivität: $mu(union.dot.big_(k >= 1) A_k) = sum_(k=1)^oo mu(A_k)$ für paarweise disjunkte $A_k in cal(P)(RR^d)$\n"
            "(iii) Normierung: $mu([0, 1]^d) = 1$\n"
            "(iv) Bewegungsinvarianz: $mu(b(A)) = mu(A)$ für alle $A subset RR^d$ und jede starre Bewegung $b : RR^d -> RR^d$"
        ),
        "proof": None,
        "proved": False,
        "role_note": "Formuliert die Wunschaxiome eines idealen Volumens auf allen Teilmengen des $RR^d$."
    },
    {
        "id": "Satz 1.2",
        "type": "Satz",
        "name": "Vitali",
        "chapter": 1,
        "section": "1.1",
        "page": 8,
        "stage": "stage-measure",
        "subgroup": "sub-obstruction",
        "importance": "core",
        "order": 2,
        "inclusion_box": "set-power",
        "summary": "Schweres Maßproblem auf $cal(P)(RR^d)$ ($d >= 1$) unlösbar",
        "prerequisites": ["$d >= 1$", "Axiome aus Definition 1.1 (inkl. Auswahlaxiom)"],
        "statement": "Das schwere Maßproblem für den $RR^d$ ist für $d >= 1$ nicht lösbar.",
        "proof": (
            "Beweis in Beispiel 5 (S. 25, nach Satz 1.34): Für $d = 1$ wählt man auf $[0,1]$ aus jeder Äquivalenzklasse "
            "bzgl. $x tilde y <==> x - y in QQ$ genau einen Repräsentanten (Auswahlaxiom) zur Vitali-Menge $A subset [0,1]$. "
            "Mit $QQ inter [0,1] = {q_n}_(n >= 1)$ und $A_n = q_n + A$ sind die $A_n$ paarweise disjunkt mit $[0,1] subset union.big_(n=1)^oo A_n subset [0,2]$. "
            "Translationsinvarianz (Satz 1.23(iii)) und Monotonie liefern $1 <= sum_(n=1)^oo a <= 2$ mit $a = mu(A)$, was sowohl für $a = 0$ als auch für $a > 0$ ein Widerspruch ist."
        ),
        "proved": True,
        "role_note": "Zentrale Obstruktion: Zwingt uns, das Mengensystem von $cal(P)(RR^d)$ auf messbare Mengen $cal(M)_d$ einzuschränken."
    },
    {
        "id": "Definition 1.3",
        "type": "Definition",
        "name": "Leichtes Maßproblem (Inhaltsproblem)",
        "chapter": 1,
        "section": "1.1",
        "page": 8,
        "stage": "stage-measure",
        "subgroup": "sub-obstruction",
        "importance": "supporting",
        "order": 3,
        "inclusion_box": "set-power",
        "summary": "Inhalt auf $cal(P)(RR^d)$ mit nur endlicher Additivität",
        "prerequisites": ["Grundraum $RR^d$", "Potenzmenge $cal(P)(RR^d)$"],
        "statement": (
            "Gesucht ist $mu : cal(P)(RR^d) -> [0, +oo]$ mit:\n"
            "(i) $mu(emptyset) = 0$\n"
            "(ii') Endliche Additivität: $mu(union.dot.big_(k=1)^n A_k) = sum_(k=1)^n mu(A_k)$ für paarweise disjunkte $A_1, dots, A_n in cal(P)(RR^d)$\n"
            "(iii) $mu([0, 1]^d) = 1$\n"
            "(iv) Bewegungsinvarianz: $mu(b(A)) = mu(A)$"
        ),
        "proof": None,
        "proved": False,
        "role_note": "Schwächt $sigma$-Additivität zu endlicher Additivität ab, um zu prüfen, ob dann ein Maß auf ganz $cal(P)(RR^d)$ existiert."
    },
    {
        "id": "Satz 1.4",
        "type": "Satz",
        "name": "Banach-Tarski-Paradoxon",
        "chapter": 1,
        "section": "1.1",
        "page": 9,
        "stage": "stage-measure",
        "subgroup": "sub-obstruction",
        "importance": "core",
        "order": 4,
        "inclusion_box": "set-power",
        "summary": "Inhaltsproblem für $d >= 3$ nicht lösbar (Zerlegungsparadoxon)",
        "prerequisites": ["$d >= 3$", "beschränkte Mengen $A, tilde(A) subset RR^d$ mit nichtleerem Inneren"],
        "statement": (
            "Das Inhaltsproblem für den $RR^d$ ist für $d >= 3$ nicht lösbar. Genauer existieren zu gegebenen beschränkten Mengen $A, tilde(A) subset RR^d$ mit nichtleerem Inneren "
            "endlich viele Mengen $B_1, dots, B_n subset RR^d$ sowie starre Bewegungen $b_1, dots, b_n$ derart, dass\n"
            "$A = union.dot.big_(1 <= k <= n) B_k$ und $tilde(A) = union.dot.big_(1 <= k <= n) b_k(B_k)$."
        ),
        "proof": "Der Beweis geht deutlich über den Stoff der Höheren Analysis hinaus und wird im Skript nicht geführt.",
        "proved": False,
        "role_note": "Zeigt, dass selbst endliche Additivität ab Dimension 3 auf ganz $cal(P)(RR^d)$ scheitert."
    },
    {
        "id": "Bemerkung 1.5",
        "type": "Bemerkung",
        "name": "Inhaltsproblem in Dimension 1 und 2",
        "chapter": 1,
        "section": "1.1",
        "page": 9,
        "stage": "stage-measure",
        "subgroup": "sub-obstruction",
        "importance": "supporting",
        "order": 5,
        "inclusion_box": "set-power",
        "summary": "Für $d in {1, 2}$ lösbar, aber nicht eindeutig",
        "prerequisites": ["$d in {1, 2}$"],
        "statement": (
            "Für $d in {1, 2}$ ist das Inhaltsproblem für den $RR^d$ lösbar, aber nicht eindeutig lösbar. "
            "Um das Volumen allgemein zu verallgemeinern, schränkt man die Mengenfamilie kleiner als $cal(P)(RR^d)$ ein."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Zieht das Fazit aus 1.1: Einschränkung auf ein geeignetes System messbarer Mengen."
    },

    # ---------- 1.2 Der Jordansche Inhalt (pp. 9–15) ----------
    {
        "id": "Definition 1.6",
        "type": "Definition",
        "name": "Jordanscher Inhalt",
        "chapter": 1,
        "section": "1.2",
        "page": 10,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "core",
        "order": 1,
        "summary": "Innerer $lambda_*(A)$ und äußerer $lambda^*(A)$ Jordaninhalt; Jordan-messbar",
        "prerequisites": ["$A subset RR^d$ nichtleer und beschränkt", "endliche Vereinigungen $S_i(A), S_a(A)$ kompakter Quader"],
        "statement": (
            "Mit $S_i(A)$ (endl. Vereinigungen kompakter Quader $subset A$) und $S_a(A)$ (endl. Überdeckungen durch kompakte Quader $supset A$) definieren wir:\n"
            "1. Innerer Jordaninhalt: $lambda_*(A) := sup { op(\"vol\")_d (S) : S in S_i(A) }$\n"
            "2. Äußerer Jordaninhalt: $lambda^*(A) := inf { op(\"vol\")_d (S) : S in S_a(A) }$\n"
            "3. $A$ heißt Jordan-messbar, falls $lambda_*(A) = lambda^*(A)$ ($=: lambda(A)$).\n"
            "4. $lambda_*(emptyset) = lambda^*(emptyset) := 0$.\n"
            "5. Gilt $lambda^*(A) = 0$, heißt $A$ Jordan-Nullmenge."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Erste konstruktive Volumen-Definition über endliche Quaderapproximationen für beschränkte Mengen."
    },
    {
        "id": "Satz 1.7",
        "type": "Satz",
        "name": "Elementare Eigenschaften des Jordaninhalts",
        "chapter": 1,
        "section": "1.2",
        "page": 11,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "supporting",
        "order": 2,
        "summary": "Monotonie, Quadervolumen, $epsilon$-Approximation und Randlosigkeit",
        "prerequisites": ["$A, B subset RR^d$ beschränkt"],
        "statement": (
            "Für beschränkte Mengen $A, B subset RR^d$ gelten:\n"
            "(i) $0 <= lambda_*(A) <= lambda^*(A) < oo$\n"
            "(ii) Monotonie: $A subset B ==> lambda_*(A) <= lambda_*(B)$ und $lambda^*(A) <= lambda^*(B)$\n"
            "(iii) Beschränkte Quader sind Jordan-messbar mit Jordaninhalt gleich Kantenlängenprodukt\n"
            "(iv) $A$ Jordan-messbar $==> forall epsilon > 0 exists S_i in S_i(A), S_a in S_a(A) : op(\"vol\")_d (S_a) - op(\"vol\")_d (S_i) < epsilon$\n"
            "(v) Jede Jordan-Nullmenge ist Jordan-messbar\n"
            "(vi) $lambda_*(accent(A, circle)) = lambda_*(A)$ und $lambda^*(overline(A)) = lambda^*(A)$"
        ),
        "proof": "ad (i): $S_1 subset A subset S_2$ liefert $op(\"vol\")_d (S_1) <= op(\"vol\")_d (S_2)$; ein umfassender Quader $Q supset A$ gibt Endlichkeit. (ii), (iv)–(vi): Übung; (iii) durch Vergleich innerer/äußerer Quader.",
        "proved": True,
        "role_note": "Sammelt die Grundeigenschaften und verbindet $lambda_*$ mit dem Inneren sowie $lambda^*$ mit dem Abschluss."
    },
    {
        "id": "Lemma 1.8",
        "type": "Lemma",
        "name": "Würfelsummen-Approximation",
        "chapter": 1,
        "section": "1.2",
        "page": 13,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "supporting",
        "order": 3,
        "summary": "Gitterwürfel approximieren $lambda_*(A)$ von unten, $lambda^*(A)$ von oben",
        "prerequisites": ["$A subset RR^d$ beschränkt", "innere/äußere Würfelsummen $n$-ter Stufe $A_n, overline(A)_n$"],
        "statement": "Für jede beschränkte Menge $A subset RR^d$ gilt $op(\"vol\")_d (A_n) arrow.tr lambda_*(A)$ und $op(\"vol\")_d (overline(A)_n) arrow.br lambda^*(A)$.",
        "proof": "Monotonie ist nach Konstruktion klar. Für ein $S in S_i(A)$ mit $op(\"vol\")_d (S) > lambda_*(A) - epsilon/2$ werden die Quader minimal auf Gitterkoordinaten $10^(-n) ZZ$ geschrumpft; analog für $lambda^*(A)$.",
        "proved": True,
        "role_note": "Diskretisiert den Jordaninhalt durch Gitterwürfel als technisches Hilfsmittel für Satz 1.11."
    },
    {
        "id": "Lemma 1.9",
        "type": "Lemma",
        "name": "Strecke zum Rand",
        "chapter": 1,
        "section": "1.2",
        "page": 13,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "supporting",
        "order": 4,
        "summary": "Strecke von $x in U$ nach $y in.not U$ trifft Rand $partial U$",
        "prerequisites": ["$U subset RR^d$ offen", "$x in U$, $y in.not U$"],
        "statement": "Sind $U subset RR^d$ offen, $x in U$ und $y in.not U$, so enthält die Strecke $|x, y| = {(1-t)x + t y : 0 <= t <= 1}$ einen Randpunkt von $U$.",
        "proof": "Setze $T := sup{t in [0,1] : |x, gamma(t)| subset U}$. Wegen Offenheit von $U$ liegt $gamma(T)$ nicht in $U$, aber in jeder Umgebung liegen Punkte $gamma(T - delta) in U$, also $gamma(T) in partial U$.",
        "proved": True,
        "role_note": "Topologisches Hilfslemma für konvexe Gitterwürfel in Lemma 1.10."
    },
    {
        "id": "Lemma 1.10",
        "type": "Lemma",
        "name": "Konvexe Mengen und Rand",
        "chapter": 1,
        "section": "1.2",
        "page": 13,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "supporting",
        "order": 5,
        "summary": "Konvexes $C$ mit $A inter C != emptyset$: $C subset accent(A, circle)$ oder $C inter partial A != emptyset$",
        "prerequisites": ["$A subset RR^d$ beliebig", "$C subset RR^d$ konvex mit $A inter C != emptyset$"],
        "statement": (
            "Sind $A subset RR^d$ beliebig und $C subset RR^d$ konvex mit $A inter C != emptyset$, so gilt genau eine der Aussagen:\n"
            "(i) $C subset accent(A, circle)$\n"
            "(ii) $C inter partial A != emptyset$"
        ),
        "proof": "Schließen sich aus, da $partial A inter accent(A, circle) = emptyset$. Ist (i) falsch, liegt entweder $A inter C subset partial A$ oder $C$ enthält $x in accent(A, circle)$ und $y in.not accent(A, circle)$; Lemma 1.9 liefert dann einen Randpunkt von $accent(A, circle)$ (also von $A$) auf $|x,y| subset C$.",
        "proved": True,
        "role_note": "Trennt Würfel der äußeren Würfelsumme sauber in innere Würfel und Randwürfel."
    },
    {
        "id": "Satz 1.11",
        "type": "Satz",
        "name": "Randzerlegung des Jordaninhalts",
        "chapter": 1,
        "section": "1.2",
        "page": 14,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "supporting",
        "order": 6,
        "summary": "$lambda_*(A) + lambda^*(partial A) = lambda^*(A)$ und Sub-/Superadditivität",
        "prerequisites": ["$A, B subset RR^d$ beschränkt"],
        "statement": (
            "Für beschränkte Mengen $A, B subset RR^d$ gilt:\n"
            "(i) $lambda_*(A) + lambda^*(partial A) = lambda^*(A)$\n"
            "(ii) Subadditivität: $lambda^*(A union B) <= lambda^*(A) + lambda^*(B)$\n"
            "(iii) $accent(A, circle) inter accent(B, circle) = emptyset ==> lambda_*(A union B) >= lambda_*(A) + lambda_*(B)$"
        ),
        "proof": "ad (i): Nach Lemma 1.10 zerfällt die äußere Würfelsumme von $A$ in Würfel von $accent(A, circle)$ und von $partial A$; Grenzübergang $n -> oo$ mittels Lemma 1.8 (im Skript versehentlich als Satz 1.8 zitiert) und Satz 1.7(vi) liefert die Gleichung. (ii), (iii): Übung mit Würfelapproximationen.",
        "proved": True,
        "role_note": "Schlüsselidentität für das Randkriterium (Satz 1.12) und die Additivität (Satz 1.15)."
    },
    {
        "id": "Satz 1.12",
        "type": "Satz",
        "name": "Randkriterium der Jordan-Messbarkeit",
        "chapter": 1,
        "section": "1.2",
        "page": 14,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "core",
        "order": 7,
        "summary": "$A$ Jordan-messbar $<==>$ $partial A$ ist Jordan-Nullmenge",
        "prerequisites": ["$A subset RR^d$ beschränkt"],
        "statement": "Eine beschränkte Menge $A subset RR^d$ ist genau dann Jordan-messbar, wenn ihr Rand $partial A$ eine Jordan-Nullmenge ist ($lambda^*(partial A) = 0$).",
        "proof": "Folgt unmittelbar aus Satz 1.11(i): $lambda_*(A) = lambda^*(A) <==> lambda^*(partial A) = 0$.",
        "proved": True,
        "role_note": "Geometrische Charakterisierung: Zeigt sofort, weshalb $QQ inter [0,1]$ nicht Jordan-messbar ist ($partial = [0,1]$)."
    },
    {
        "id": "Satz 1.13",
        "type": "Satz",
        "name": "Stabilität Jordan-messbarer Mengen",
        "chapter": 1,
        "section": "1.2",
        "page": 14,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "core",
        "order": 8,
        "summary": "$A union B$, $A inter B$, $A without B$ bleiben Jordan-messbar (Ring)",
        "prerequisites": ["$A, B subset RR^d$ Jordan-messbar"],
        "statement": "Sind $A, B subset RR^d$ Jordan-messbar, so sind auch $A union B$, $A inter B$ und $A without B$ Jordan-messbar. Sie bilden somit einen Ring.",
        "proof": "Die Ränder $partial(A union B)$, $partial(A inter B)$ und $partial(A without B)$ liegen in $partial A union partial B$. Mit $lambda^*(partial A union partial B) <= lambda^*(partial A) + lambda^*(partial B) = 0$ folgt die Aussage aus Satz 1.12.",
        "proved": True,
        "role_note": "Begründet die Ringstruktur der Jordan-messbaren Mengen."
    },
    {
        "id": "Definition 1.14",
        "type": "Definition",
        "name": "Mengenring und Algebra",
        "chapter": 1,
        "section": "1.2",
        "page": 14,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "supporting",
        "order": 9,
        "summary": "Ring: enthält $emptyset$, abgeschlossen unter $union$ und $without$",
        "prerequisites": ["Grundmenge $Omega$", "Mengensystem $cal(R) subset cal(P)(Omega)$"],
        "statement": (
            "Eine Familie $cal(R) subset cal(P)(Omega)$ heißt Ring über $Omega$, falls:\n"
            "(i) $emptyset in cal(R)$\n"
            "(ii) $A, B in cal(R) ==> A union B in cal(R)$\n"
            "(iii) $A, B in cal(R) ==> A without B in cal(R)$\n"
            "Gilt zusätzlich $Omega in cal(R)$, heißt $cal(R)$ eine Algebra über $Omega$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Abstrahiert die algebraische Struktur der Jordan-messbaren Mengen (noch keine $sigma$-Algebra!)."
    },
    {
        "id": "Satz 1.15",
        "type": "Satz",
        "name": "Eigenschaften des Jordaninhalts",
        "chapter": 1,
        "section": "1.2",
        "page": 15,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "core",
        "order": 10,
        "summary": "Subadditivität, endliche Additivität und Ausschneideeigenschaft",
        "prerequisites": ["$A, B subset RR^d$ Jordan-messbar"],
        "statement": (
            "Für Jordan-messbare Mengen $A, B subset RR^d$ gelten:\n"
            "(i) Subadditivität: $lambda(A union B) <= lambda(A) + lambda(B)$\n"
            "(ii) Additivität: $accent(A, circle) inter accent(B, circle) = emptyset ==> lambda(A union B) = lambda(A) + lambda(B)$\n"
            "(iii) Ausschneideeigenschaft: $A subset B ==> lambda(B without A) = lambda(B) - lambda(A)$"
        ),
        "proof": "Subadditivität folgt aus $lambda^*$; Additivität aus Satz 1.11(iii) und $lambda_* = lambda^* = lambda$; (iii) aus (ii) mit $B = A union.dot (B without A)$.",
        "proved": True,
        "role_note": "Zeigt, dass $lambda$ ein Inhalt (Definition 1.16) ist — aber eben nur endlich additiv und nur auf beschränkten Mengen."
    },
    {
        "id": "Definition 1.16",
        "type": "Definition",
        "name": "Inhalt auf einem Ring",
        "chapter": 1,
        "section": "1.2",
        "page": 15,
        "stage": "stage-measure",
        "subgroup": "sub-jordan",
        "importance": "supporting",
        "order": 11,
        "summary": "Endlich additive Abbildung $mu : cal(R) -> [0, oo]$ mit $mu(emptyset)=0$",
        "prerequisites": ["Ring $cal(R) subset cal(P)(Omega)$ über $Omega$"],
        "statement": (
            "Auf einem Ring $cal(R) subset cal(P)(Omega)$ heißt $mu : cal(R) -> [0, oo]$ ein Inhalt auf $cal(R)$, falls:\n"
            "(i) $mu(emptyset) = 0$\n"
            "(ii') $mu(A union B) = mu(A) + mu(B)$ für $A, B in cal(R)$ mit $A inter B = emptyset$"
        ),
        "proof": None,
        "proved": False,
        "role_note": "Ordnet den Jordaninhalt als Vorstufe zu einem echten ($sigma$-additiven) Maß ein."
    },

    # ---------- 1.3 Das äußere Lebesguemaß (pp. 16–19) ----------
    {
        "id": "Definition 1.17",
        "type": "Definition",
        "name": "Limes superior und inferior von Mengenfolgen",
        "chapter": 1,
        "section": "1.3",
        "page": 16,
        "stage": "stage-measure",
        "subgroup": "sub-outer",
        "importance": "supporting",
        "order": 1,
        "summary": "$limsup A_n$, $liminf A_n$ und Konvergenz von Mengenfolgen",
        "prerequisites": ["Grundmenge $Omega != emptyset$", "Folge $(A_n)_n$ mit $A_n subset Omega$"],
        "statement": (
            "Für eine Mengenfolge $(A_n)_n$ in $Omega$ definieren wir:\n"
            "1. $limsup_(n -> oo) A_n = inter.big_(n=1)^oo union.big_(k=n)^oo A_k = {x in Omega : x in A_n \" für unendlich viele \" n}$\n"
            "2. $liminf_(n -> oo) A_n = union.big_(n=1)^oo inter.big_(k=n)^oo A_k = {x in Omega : exists n_0 forall n >= n_0 : x in A_n}$\n"
            "3. Konvergenz $lim_(n -> oo) A_n = A$, falls $limsup A_n = liminf A_n = A$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Führt Mengenlimes-Notation für den Umgang mit abzählbar unendlichen Mengenfamilien ein."
    },
    {
        "id": "Definition 1.18",
        "type": "Definition",
        "name": "Äußeres Lebesguemaß",
        "chapter": 1,
        "section": "1.3",
        "page": 16,
        "stage": "stage-measure",
        "subgroup": "sub-outer",
        "importance": "core",
        "order": 2,
        "inclusion_box": "set-power",
        "summary": "$ell_d^*(A) = inf sum_(k=1)^oo op(\"vol\")_d (Q_k)$ über abzählbare Überdeckungen",
        "prerequisites": ["$A subset RR^d$ beliebig", "abzählbar viele beschr. halboffene Quader $Q_1, Q_2, dots$"],
        "statement": (
            "Für beliebiges $A subset RR^d$ heißt\n"
            "$ell_d^*(A) := inf { sum_(k=1)^oo op(\"vol\")_d (Q_k) : A subset union.big_(k >= 1) Q_k, \" \" Q_k \" beschr. halboffene Quader\" }$\n"
            "das äußere ($d$-dimensionale) Lebesguemaß von $A$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Ersetzt endliche durch abzählbare Quaderüberdeckungen und definiert $ell_d^*$ auf ganz $cal(P)(RR^d)$."
    },
    {
        "id": "Bemerkung 1.19",
        "type": "Bemerkung",
        "name": "Definitionsbereich und Wohldefiniertheit",
        "chapter": 1,
        "section": "1.3",
        "page": 17,
        "stage": "stage-measure",
        "subgroup": "sub-outer",
        "importance": "supporting",
        "order": 3,
        "summary": "$ell_d^* : cal(P)(RR^d) -> [0, +oo]$ auch für unbeschränkte Mengen",
        "prerequisites": ["Definition 1.18"],
        "statement": "Durch abzählbare Überdeckungen ist $ell_d^* : cal(P)(RR^d) -> [0, +oo]$ auch für unbeschränkte Mengen wohldefiniert (Infimum nichtnegativer Summen, evtl. $+oo$).",
        "proof": None,
        "proved": False,
        "role_note": "Erklärt, warum der Übergang von endlichen zu abzählbaren Überdeckungen die Beschränktheitsschranke des Jordaninhalts sprengt."
    },
    {
        "id": "Bemerkung 1.20",
        "type": "Bemerkung",
        "name": "Rechnen in der erweiterten Zahlengerade",
        "chapter": 1,
        "section": "1.3",
        "page": 17,
        "stage": "stage-measure",
        "subgroup": "sub-outer",
        "importance": "supporting",
        "order": 4,
        "summary": "Rechenregeln mit $plus.minus oo$ in $overline(RR)$",
        "prerequisites": ["$x in RR$"],
        "statement": (
            "Festlegungen für $overline(RR) = RR union {-oo, +oo}$:\n"
            "1. $-oo < x < +oo$ für alle $x in RR$\n"
            "2. $x + oo = +oo$ und $x - oo = -oo$ für $x in RR$\n"
            "3. $(+oo) dot x = +oo$ für $x in (0, oo)$ (und $0 dot (plus.minus oo) = 0$)\n"
            "4. $-oo + oo$ ist nicht definiert"
        ),
        "proof": None,
        "proved": False,
        "role_note": "Setzt die arithmetischen Konventionen für Maß- und Integralwerte in $[0, +oo]$ bzw. $overline(RR)$."
    },
    {
        "id": "Satz 1.21",
        "type": "Satz",
        "name": "Grundeigenschaften des äußeren Lebesguemaßes",
        "chapter": 1,
        "section": "1.3",
        "page": 17,
        "stage": "stage-measure",
        "subgroup": "sub-outer",
        "importance": "core",
        "order": 5,
        "summary": "$ell_d^*(emptyset) = 0$, Monotonie und $sigma$-Subadditivität",
        "prerequisites": ["$d in NN$", "$A, B, A_1, A_2, dots subset RR^d$"],
        "statement": (
            "Für $d in NN$ gelten:\n"
            "(i) $ell_d^*(emptyset) = 0$\n"
            "(ii) Monotonie: $A subset B subset RR^d ==> ell_d^*(A) <= ell_d^*(B)$\n"
            "(iii) $sigma$-Subadditivität: $ell_d^*(union.big_(n >= 1) A_n) <= sum_(n=1)^oo ell_d^*(A_n)$"
        ),
        "proof": "ad (i): $(0, 1/k]^d$ überdeckt $emptyset$ mit Volumen $k^(-d) -> 0$. ad (ii): Jede Überdeckung von $B$ überdeckt $A$. ad (iii): Zu jedem $A_n$ Überdeckung mit Summe $< ell_d^*(A_n) + epsilon 2^(-n)$ wählen und Doppelreihe aufsummieren.",
        "proved": True,
        "role_note": "Zeigt, dass $ell_d^*$ ein äußeres Maß im Sinne von Definition 1.22 ist."
    },
    {
        "id": "Definition 1.22",
        "type": "Definition",
        "name": "Äußeres Maß",
        "chapter": 1,
        "section": "1.3",
        "page": 18,
        "stage": "stage-measure",
        "subgroup": "sub-outer",
        "importance": "supporting",
        "order": 6,
        "summary": "$mu^* : cal(P)(Omega) -> [0, +oo]$ mit $mu^*(emptyset)=0$, Monotonie, $sigma$-Subadditivität",
        "prerequisites": ["Grundmenge $Omega$"],
        "statement": "Eine monotone, $sigma$-subadditive Abbildung $mu^* : cal(P)(Omega) -> [0, +oo]$ mit $mu^*(emptyset) = 0$ heißt äußeres Maß über $Omega$.",
        "proof": None,
        "proved": False,
        "role_note": "Allgemeiner Rahmen für die Carathéodory-Konstruktion (vgl. Bemerkung 1.40)."
    },
    {
        "id": "Satz 1.23",
        "type": "Satz",
        "name": "Jordan-Vergleich, Normierung und Translationsinvarianz",
        "chapter": 1,
        "section": "1.3",
        "page": 18,
        "stage": "stage-measure",
        "subgroup": "sub-outer",
        "importance": "core",
        "order": 7,
        "summary": "$lambda_* <= ell_d^* <= lambda^*$, Quader-Normierung und Translationsinvarianz",
        "prerequisites": ["$A subset RR^d$", "beschränkter Quader $Q subset RR^d$", "$x in RR^d$"],
        "statement": (
            "(i) Ist $A subset RR^d$ beschränkt, gilt $lambda_*(A) <= ell_d^*(A) <= lambda^*(A)$\n"
            "(ii) Normierung: Für beschränkte Quader $Q subset RR^d$ gilt $ell_d^*(Q) = op(\"vol\")_d (Q)$\n"
            "(iii) Translationsinvarianz: $ell_d^*(x + A) = ell_d^*(A)$ für alle $A subset RR^d$ und $x in RR^d$"
        ),
        "proof": "ad (i): Überdeckungen in $S_a(A)$ leicht auf halboffene Quader vergrößern gibt $ell_d^* <= lambda^*$; für $lambda_* <= ell_d^*$ nutzt man Kompaktheit von Teilquadern $S in S_i(A)$ und vergrößert überdeckende halboffene Quader auf offene Quader (Heine-Borel). (ii) folgt aus (i) und Satz 1.7(iii); (iii) ist Übung.",
        "proved": True,
        "role_note": "Verankert $ell_d^*$ am klassischen Quadervolumen und verbindet es mit dem Jordaninhalt — noch fehlt die $sigma$-Additivität."
    },

    # ---------- 1.4 Lebesgue-messbare Mengen (pp. 20–26) ----------
    {
        "id": "Definition 1.24",
        "type": "Definition",
        "name": "Carathéodory-Messbarkeit",
        "chapter": 1,
        "section": "1.4",
        "page": 20,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "core",
        "order": 1,
        "inclusion_box": "set-measurable",
        "summary": "$ell_d^*(B) = ell_d^*(B inter A) + ell_d^*(B without A)$ für alle $B subset RR^d$",
        "prerequisites": ["äußeres Lebesguemaß $ell_d^*$", "$A subset RR^d$"],
        "statement": (
            "Eine Menge $A subset RR^d$ heißt Lebesgue-messbar ($A in cal(M)_d$), wenn für jede Testmenge $B subset RR^d$ gilt:\n"
            "$ell_d^*(B) = ell_d^*(B inter A) + ell_d^*(B without A)$."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Das Carathéodory-Spaltungskriterium filtert aus $cal(P)(RR^d)$ genau die Mengen $cal(M)_d$ heraus, auf denen $ell_d^*$ additiv arbeitet."
    },
    {
        "id": "Bemerkung 1.25",
        "type": "Bemerkung",
        "name": "Hinreichende Ungleichung bei Carathéodory",
        "chapter": 1,
        "section": "1.4",
        "page": 20,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "supporting",
        "order": 2,
        "inclusion_box": "set-measurable",
        "summary": "Nur $ell_d^*(B) >= ell_d^*(B inter A) + ell_d^*(B without A)$ zu prüfen",
        "prerequisites": ["Subadditivität von $ell_d^*$ (Satz 1.21)"],
        "statement": "Da $ell_d^*(B) <= ell_d^*(B inter A) + ell_d^*(B without A)$ immer aus der Subadditivität folgt, muss zum Nachweis der Messbarkeit nur $>=$ geprüft werden.",
        "proof": None,
        "proved": False,
        "role_note": "Vereinfacht alle folgenden Messbarkeitsbeweise."
    },
    {
        "id": "Lemma 1.26",
        "type": "Lemma",
        "name": "Nullmengen sind messbar",
        "chapter": 1,
        "section": "1.4",
        "page": 20,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "supporting",
        "order": 3,
        "inclusion_box": "set-measurable",
        "summary": "Jedes $A subset RR^d$ mit $ell_d^*(A) = 0$ ist Lebesgue-messbar",
        "prerequisites": ["$A subset RR^d$ mit $ell_d^*(A) = 0$"],
        "statement": "Jede Menge $A subset RR^d$ mit $ell_d^*(A) = 0$ (Lebesgue-Nullmenge) ist Lebesgue-messbar; insbesondere ist $emptyset in cal(M)_d$.",
        "proof": "Wegen $B inter A subset A$ und $B without A subset B$ liefert die Monotonie $ell_d^*(B) >= 0 + ell_d^*(B without A) = ell_d^*(B inter A) + ell_d^*(B without A)$.",
        "proved": True,
        "role_note": "Sichert $emptyset in cal(M)_d$ und garantiert bereits implizit die Vollständigkeit."
    },
    {
        "id": "Lemma 1.27",
        "type": "Lemma",
        "name": "Komplementstabilität",
        "chapter": 1,
        "section": "1.4",
        "page": 20,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "supporting",
        "order": 4,
        "inclusion_box": "set-measurable",
        "summary": "$A in cal(M)_d ==> A^c = RR^d without A in cal(M)_d$",
        "prerequisites": ["$A subset RR^d$ Lebesgue-messbar"],
        "statement": "Ist $A subset RR^d$ Lebesgue-messbar, so ist auch $A^c = RR^d without A$ Lebesgue-messbar (insbesondere $RR^d = emptyset^c in cal(M)_d$).",
        "proof": "Unmittelbar aus der Symmetrie von (1.1): $ell_d^*(B inter A) + ell_d^*(B inter A^c) = ell_d^*(B inter A^c) + ell_d^*(B inter (A^c)^c)$.",
        "proved": True,
        "role_note": "Zweites Axiom einer $sigma$-Algebra für $cal(M)_d$."
    },
    {
        "id": "Lemma 1.28",
        "type": "Lemma",
        "name": "Jordan-messbar impliziert Lebesgue-messbar",
        "chapter": 1,
        "section": "1.4",
        "page": 20,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "core",
        "order": 5,
        "inclusion_box": "set-jordan",
        "summary": "Jede Jordan-messbare Menge ist Lebesgue-messbar",
        "prerequisites": ["$A subset RR^d$ Jordan-messbar"],
        "statement": "Jede Jordan-messbare Menge $A subset RR^d$ ist Lebesgue-messbar.",
        "proof": "Zu $B subset RR^d$ wähle Überdeckung $B subset union.big Q_k$ mit $sum op(\"vol\")_d (Q_k) < ell_d^*(B) + epsilon$. Nach Satz 1.13 sind $Q_k inter A$ und $Q_k without A$ Jordan-messbar; Additivität des Jordaninhalts (Satz 1.15(ii)) und $sigma$-Subadditivität von $ell_d^*$ liefern $ell_d^*(B inter A) + ell_d^*(B without A) <= ell_d^*(B) + epsilon$.",
        "proved": True,
        "role_note": "Schlägt die Brücke von Stufe 1.2 zu 1.4: Das Lebesguemaß erweitert den Jordaninhalt echt."
    },
    {
        "id": "Lemma 1.29",
        "type": "Lemma",
        "name": "Endliche Mengenoperationen in $cal(M)_d$",
        "chapter": 1,
        "section": "1.4",
        "page": 21,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "supporting",
        "order": 6,
        "inclusion_box": "set-measurable",
        "summary": "$A_1 union A_2$, $A_1 inter A_2$, $A_1 without A_2$ sind messbar",
        "prerequisites": ["$A_1, A_2 subset RR^d$ Lebesgue-messbar"],
        "statement": "Sind $A_1, A_2 subset RR^d$ Lebesgue-messbar, so sind auch $A_1 union A_2$, $A_1 inter A_2$ und $A_1 without A_2$ Lebesgue-messbar.",
        "proof": "Testmenge $B$ wird erst mit $A_1$, dann $B inter A_1^c$ mit $A_2$ gespalten; Subadditivität liefert $ell_d^*(B) >= ell_d^*(B inter (A_1 union A_2)) + ell_d^*(B inter (A_1 union A_2)^c)$. Schnitt und Differenz folgen mit Lemma 1.27.",
        "proved": True,
        "role_note": "Zeigt, dass $cal(M)_d$ zumindest eine Algebra ist und bereitet Satz 1.31 vor."
    },
    {
        "id": "Lemma 1.30",
        "type": "Lemma",
        "name": "Endliche Additivität auf $cal(M)_d$",
        "chapter": 1,
        "section": "1.4",
        "page": 22,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "supporting",
        "order": 7,
        "inclusion_box": "set-measurable",
        "summary": "$ell_d^*$ ist auf disjunkten messbaren Mengen endlich additiv",
        "prerequisites": ["paarweise disjunkte $A_1, dots, A_n in cal(M)_d$"],
        "statement": "Das äußere Lebesguemaß $ell_d^*$ ist auf paarweise disjunkten Lebesgue-messbaren Mengen endlich additiv.",
        "proof": "Für disjunkte $A_1, A_2 in cal(M)_d$ setzt man in Definition 1.24 für $A_2$ die Testmenge $B = A_1 union A_2$ ein; Induktion liefert den Fall von $n$ Mengen.",
        "proved": True,
        "role_note": "Liefert die endliche Additivität als Zwischenschritt für die $sigma$-Additivität in Satz 1.34."
    },
    {
        "id": "Satz 1.31",
        "type": "Satz",
        "name": "Abzählbare Vereinigungen sind messbar",
        "chapter": 1,
        "section": "1.4",
        "page": 22,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "core",
        "order": 8,
        "inclusion_box": "set-measurable",
        "summary": "$union.big_(n >= 1) A_n in cal(M)_d$ für messbare $A_n$",
        "prerequisites": ["$A_1, A_2, dots subset RR^d$ Lebesgue-messbar"],
        "statement": "Die Vereinigung abzählbar unendlich vieler Lebesgue-messbarer Mengen ist wieder Lebesgue-messbar.",
        "proof": "Für paarweise disjunkte $A_n$ testet man induktiv mit $B inter union.big_(n=1)^N A_n$ und erhält $ell_d^*(B) >= sum_(n=1)^N ell_d^*(B inter A_n) + ell_d^*(B without union.big_(n=1)^oo A_n)$; Grenzübergang $N -> oo$ und $sigma$-Subadditivität liefern Messbarkeit. Nicht-disjunkte $A_n$ werden mittels Lemma 1.29 disjunktiert.",
        "proved": True,
        "role_note": "Herzstück für die $sigma$-Algebra-Eigenschaft von $cal(M)_d$."
    },
    {
        "id": "Korollar 1.32",
        "type": "Korollar",
        "name": "Abzählbare Durchschnitte",
        "chapter": 1,
        "section": "1.4",
        "page": 23,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "supporting",
        "order": 9,
        "inclusion_box": "set-measurable",
        "summary": "$inter.big_(n >= 1) A_n in cal(M)_d$ für messbare $A_n$",
        "prerequisites": ["$A_1, A_2, dots in cal(M)_d$"],
        "statement": "Der Durchschnitt abzählbar vieler Lebesgue-messbarer Mengen ist Lebesgue-messbar.",
        "proof": "Mit de Morgan $inter.big A_n = (union.big A_n^c)^c$ direkt aus Lemma 1.27 und Satz 1.31.",
        "proved": True,
        "role_note": "Vervollständigt die Stabilitätsregeln für abzählbare Mengenoperationen."
    },
    {
        "id": "Definition 1.33",
        "type": "Definition",
        "name": "$sigma$-Algebra",
        "chapter": 1,
        "section": "1.4",
        "page": 23,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "core",
        "order": 10,
        "inclusion_box": "set-measurable",
        "summary": "System $cal(F) subset cal(P)(Omega)$ mit $emptyset in cal(F)$, $A^c$, $union.big_(n >= 1) A_n$",
        "prerequisites": ["nichtleere Grundmenge $Omega$"],
        "statement": (
            "Ein System $cal(F) subset cal(P)(Omega)$ heißt $sigma$-Algebra über $Omega$, falls:\n"
            "(i) $emptyset in cal(F)$\n"
            "(ii) $A_1, A_2, dots in cal(F) ==> union.big_(n >= 1) A_n in cal(F)$\n"
            "(iii) $A in cal(F) ==> A^c in cal(F)$"
        ),
        "proof": None,
        "proved": False,
        "role_note": "Präzisiert die algebraische Struktur von $cal(M)_d$ als Definitionsbereich eines Maßes."
    },
    {
        "id": "Satz 1.34",
        "type": "Satz",
        "name": "$sigma$-Additivität auf $cal(M)_d$",
        "chapter": 1,
        "section": "1.4",
        "page": 24,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "core",
        "order": 11,
        "inclusion_box": "set-measurable",
        "summary": "$ell_d^*$ ist auf paarweise disjunkten $A_n in cal(M)_d$ $sigma$-additiv",
        "prerequisites": ["paarweise disjunkte $A_1, A_2, dots in cal(M)_d$"],
        "statement": (
            "Das äußere Lebesguemaß $ell_d^*$ ist auf Lebesgue-messbaren Mengen $sigma$-additiv:\n"
            "$ell_d^*(union.dot.big_(n=1)^oo A_n) = sum_(n=1)^oo ell_d^*(A_n)$."
        ),
        "proof": (
            "Für jedes $N in NN$ liefern endliche Additivität (Lemma 1.30), Monotonie und $sigma$-Subadditivität (Satz 1.21): "
            "$sum_(n=1)^N ell_d^*(A_n) = ell_d^*(union.big_(n=1)^N A_n) <= ell_d^*(union.big_(n=1)^oo A_n) <= sum_(n=1)^oo ell_d^*(A_n)$; "
            "der Grenzübergang $N -> oo$ schließt den Beweis."
        ),
        "proved": True,
        "role_note": "Durchbruch: Auf $cal(M)_d$ werden alle Axiome des Maßproblems außer der vollen Potenzmenge erfüllt."
    },
    {
        "id": "Korollar 1.35",
        "type": "Korollar",
        "name": "Offene und abgeschlossene Mengen",
        "chapter": 1,
        "section": "1.4",
        "page": 25,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "core",
        "order": 12,
        "inclusion_box": "set-borel",
        "summary": "Alle offenen und abgeschlossenen Mengen im $RR^d$ sind in $cal(M)_d$",
        "prerequisites": ["offene oder abgeschlossene Teilmenge des $RR^d$"],
        "statement": "Alle offenen und alle abgeschlossenen Teilmengen des $RR^d$ sind Lebesgue-messbar.",
        "proof": "Jede offene Menge $U subset RR^d$ ist abzählbare Vereinigung kompakter Quader mit rationalen Eckpunkten (Jordan- und nach Lemma 1.28 Lebesgue-messbar), also nach Satz 1.31 messbar; abgeschlossene Mengen folgen als Komplemente per Lemma 1.27.",
        "proved": True,
        "role_note": "Begründet die Inklusion $cal(B)_d subset.eq cal(M)_d$ für die Borelsche $sigma$-Algebra."
    },
    {
        "id": "Lemma 1.36",
        "type": "Lemma",
        "name": "Durchschnitt von $sigma$-Algebren",
        "chapter": 1,
        "section": "1.4",
        "page": 26,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "supporting",
        "order": 13,
        "inclusion_box": "set-borel",
        "summary": "Beliebiger Durchschnitt von $sigma$-Algebren ist wieder $sigma$-Algebra",
        "prerequisites": ["Familie ${cal(F)_alpha : alpha in I}$ von $sigma$-Algebren über $Omega$"],
        "statement": "Der Durchschnitt $inter.big_(alpha in I) cal(F)_alpha$ beliebig vieler $sigma$-Algebren über derselben Grundmenge $Omega$ ist wieder eine $sigma$-Algebra.",
        "proof": "Alle drei Axiome ($emptyset$, Komplement, abzählbare Vereinigung) vererben sich unmittelbar von jedem $cal(F)_alpha$ auf den Durchschnitt.",
        "proved": True,
        "role_note": "Rechtfertigt die Definition der erzeugten $sigma$-Algebra $sigma(cal(G))$."
    },
    {
        "id": "Definition 1.37",
        "type": "Definition",
        "name": "Erzeugte $sigma$-Algebra und Borelmengen",
        "chapter": 1,
        "section": "1.4",
        "page": 26,
        "stage": "stage-measure",
        "subgroup": "sub-caratheodory",
        "importance": "core",
        "order": 14,
        "inclusion_box": "set-borel",
        "summary": "$sigma(cal(G))$ und Borelsche $sigma$-Algebra $cal(B)_d subset cal(M)_d subset.neq cal(P)(RR^d)$",
        "prerequisites": ["Erzeugendensystem $cal(G) subset cal(P)(Omega)$", "offene Mengen des $RR^d$"],
        "statement": (
            "1. $sigma(cal(G))$ ist die kleinste $sigma$-Algebra über $Omega$, die $cal(G)$ enthält.\n"
            "2. $cal(B)_d$ ist die von den offenen Teilmengen des $RR^d$ erzeugte Borelsche $sigma$-Algebra; ihre Elemente heißen Borelmengen.\n"
            "Es gilt $cal(B)_d subset cal(M)_d subset.neq cal(P)(RR^d)$ (mit Vitali-Beispiel 5)."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Definiert $cal(B)_d$ als echtes Teilsystem innerhalb $cal(M)_d$, streng getrennt von den Jordan-messbaren Mengen."
    },

    # ---------- 1.5 Das Lebesguemaß und Eigenschaften (pp. 27–31) ----------
    {
        "id": "Definition 1.38",
        "type": "Definition",
        "name": "Lebesguemaß $ell_d$",
        "chapter": 1,
        "section": "1.5",
        "page": 27,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "core",
        "order": 1,
        "summary": "Einschränkung $ell_d := ell_d^* |_(cal(M)_d)$ ist das $d$-dim. Lebesguemaß",
        "prerequisites": ["$sigma$-Algebra $cal(M)_d$", "äußeres Lebesguemaß $ell_d^*$"],
        "statement": (
            "Die Einschränkung $ell_d : cal(M)_d -> [0, +oo]$, $ell_d(A) := ell_d^*(A)$ für $A in cal(M)_d$, "
            "heißt $d$-dimensionales Lebesguemaß (auf $cal(B)_d$: Borel-Lebesguesches Maß)."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Krönt die Konstruktion aus 1.3–1.4: das eigentliche Lebesguemaß auf $cal(M)_d$."
    },
    {
        "id": "Definition 1.39",
        "type": "Definition",
        "name": "Maß und Maßraum",
        "chapter": 1,
        "section": "1.5",
        "page": 27,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "core",
        "order": 2,
        "summary": "Maß $mu$ auf $sigma$-Algebra $cal(F)$ mit Maßraum $(Omega, cal(F), mu)$",
        "prerequisites": ["nichtleere Menge $Omega$", "$sigma$-Algebra $cal(F)$ über $Omega$"],
        "statement": (
            "Eine Abbildung $mu : cal(F) -> [0, +oo]$ heißt Maß auf $cal(F)$, falls:\n"
            "(i) $mu(emptyset) = 0$\n"
            "(ii) $sigma$-Additivität: $mu(union.dot.big_(n >= 1) A_n) = sum_(n=1)^oo mu(A_n)$ für paarweise disjunkte $A_n in cal(F)$.\n"
            "Das Tripel $(Omega, cal(F), mu)$ heißt Maßraum."
        ),
        "proof": None,
        "proved": False,
        "role_note": "Stellt das abstrakte Fundament bereit (Beispiele: Lebesguemaß, Zählmaß, Diracmaß)."
    },
    {
        "id": "Bemerkung 1.40",
        "type": "Bemerkung",
        "name": "Abstrakter Satz von Carathéodory",
        "chapter": 1,
        "section": "1.5",
        "page": 28,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "supporting",
        "order": 3,
        "summary": "Jedes äußere Maß $mu^*$ liefert via Carathéodory einen Maßraum",
        "prerequisites": ["äußeres Maß $mu^* : cal(P)(Omega) -> [0, +oo]$"],
        "statement": "Für jedes äußere Maß $mu^*$ über $Omega$ bilden die Carathéodory-messbaren Mengen eine $sigma$-Algebra, auf der $mu^*$ ein Maß definiert.",
        "proof": None,
        "proved": False,
        "role_note": "Zeigt die Allgemeingültigkeit der Konstruktionsmethode aus 1.4."
    },
    {
        "id": "Definition 1.41",
        "type": "Definition",
        "name": "$sigma$-Endlichkeit",
        "chapter": 1,
        "section": "1.5",
        "page": 28,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "supporting",
        "order": 4,
        "summary": "$mu$ $sigma$-endlich, falls $Omega = union.big_(n >= 1) A_n$ mit $mu(A_n) < oo$",
        "prerequisites": ["Maßraum $(Omega, cal(F), mu)$"],
        "statement": "Ein Maß $mu : cal(F) -> [0, +oo]$ heißt $sigma$-endlich, falls eine Folge $(A_n)_n$ in $cal(F)$ mit $mu(A_n) < oo$ für alle $n in NN$ und $Omega = union.big_(n >= 1) A_n$ existiert (z. B. $ell_d$ via $[-n,n]^d$).",
        "proof": None,
        "proved": False,
        "role_note": "Wichtige Eigenschaft von $ell_d$, um Unendlichkeit durch Ausschöpfung zu kontrollieren."
    },
    {
        "id": "Satz 1.42",
        "type": "Satz",
        "name": "Stetigkeit des Maßes",
        "chapter": 1,
        "section": "1.5",
        "page": 28,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "core",
        "order": 5,
        "summary": "Stetigkeit von innen ($A_n arrow.tr$) und außen ($A_n arrow.br$ bei $mu(A_1)<oo$)",
        "prerequisites": ["Maßraum $(Omega, cal(F), mu)$", "isotone bzw. antitone Folge $(A_n)_n$ in $cal(F)$"],
        "statement": (
            "In einem Maßraum $(Omega, cal(F), mu)$ gelten:\n"
            "(i) Stetigkeit von innen: Für isotone $A_n subset A_(n+1)$ gilt $mu(A_n) arrow.tr mu(union.big_(n >= 1) A_n)$\n"
            "(ii) Stetigkeit von außen: Für antitone $A_n supset A_(n+1)$ mit $mu(A_1) < oo$ gilt $mu(A_n) arrow.br mu(inter.big_(n >= 1) A_n)$"
        ),
        "proof": "ad (i): Disjunktierung $tilde(A)_1 = A_1$, $tilde(A)_(n+1) = A_(n+1) without A_n$ und $sigma$-Additivität von $mu$ (Definition 1.39). ad (ii): Übung durch Komplementbildung in $A_1$.",
        "proved": True,
        "role_note": "Erstes zentrales Grenzwert-Werkzeug für Maße, analog zu den Konvergenzsätzen für Integrale."
    },
    {
        "id": "Definition 1.43",
        "type": "Definition",
        "name": "Vollständiger Maßraum",
        "chapter": 1,
        "section": "1.5",
        "page": 29,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "supporting",
        "order": 6,
        "summary": "Teilmengen von Nullmengen sind messbar mit Maß 0",
        "prerequisites": ["Maßraum $(Omega, cal(F), mu)$"],
        "statement": "Ein Maßraum $(Omega, cal(F), mu)$ heißt vollständig, wenn für jede Nullmenge $N in cal(F)$ mit $mu(N) = 0$ und jede Teilmenge $A subset N$ gilt: $A in cal(F)$ und $mu(A) = 0$.",
        "proof": None,
        "proved": False,
        "role_note": "Unterscheidet $(RR^d, cal(M)_d, ell_d)$ (vollständig) vom Borel-Lebesgue-Maß auf $cal(B)_d$ (nicht vollständig)."
    },
    {
        "id": "Satz 1.44",
        "type": "Satz",
        "name": "Konstruktion der Vervollständigung",
        "chapter": 1,
        "section": "1.5",
        "page": 29,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "supporting",
        "order": 7,
        "summary": "Jeder Maßraum lässt sich zu $(Omega, hat(cal(F)), hat(mu))$ vervollständigen",
        "prerequisites": ["Maßraum $(Omega, cal(F), mu)$"],
        "statement": (
            "Mit $hat(cal(F)) = {A union B : A in cal(F), B subset N in cal(F) \" mit \" mu(N) = 0}$ ist $hat(cal(F))$ eine $sigma$-Algebra mit $cal(F) subset hat(cal(F))$, "
            "und $hat(mu)(A union B) := mu(A)$ definiert ein vollständiges Maß."
        ),
        "proof": "Abgeschlossenheit von $hat(cal(F))$ unter Komplement (mittels $(A union B)^c = (A^c inter N^c) union (A^c inter (N without B))$) und abzählbaren Vereinigungen; Maßeigenschaft als Übung.",
        "proved": True,
        "role_note": "Erklärt abstrakt den Zusammenhang zwischen Borel-Maß und seinem vollständigen Pendant."
    },
    {
        "id": "Definition 1.45",
        "type": "Definition",
        "name": "Vervollständigung",
        "chapter": 1,
        "section": "1.5",
        "page": 30,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "supporting",
        "order": 8,
        "summary": "$(Omega, hat(cal(F)), hat(mu))$ heißt Vervollständigung von $(Omega, cal(F), mu)$",
        "prerequisites": ["Satz 1.44"],
        "statement": "Der Maßraum $(Omega, hat(cal(F)), hat(mu))$ aus Satz 1.44 heißt Vervollständigung von $(Omega, cal(F), mu)$ (unabhängig von der konkreten Zerlegung $A union B$).",
        "proof": None,
        "proved": False,
        "role_note": "Benennt die konstruierte Erweiterung."
    },
    {
        "id": "Satz 1.46",
        "type": "Satz",
        "name": "Regularität Lebesgue-messbarer Mengen",
        "chapter": 1,
        "section": "1.5",
        "page": 30,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "core",
        "order": 9,
        "summary": "$A in cal(M)_d$ $<==>$ Approximation durch offene $U supset A$ bzw. abg. $C subset A$",
        "prerequisites": ["$A subset RR^d$"],
        "statement": (
            "Für $A subset RR^d$ sind äquivalent:\n"
            "(i) $A in cal(M)_d$\n"
            "(ii) $forall epsilon > 0 exists U supset A \" offen mit \" ell_d^*(U without A) <= epsilon$\n"
            "(iii) $forall epsilon > 0 exists C subset A \" abgeschlossen mit \" ell_d^*(A without C) <= epsilon$"
        ),
        "proof": "(i)$==> $(ii): Für $ell_d^*(A) < oo$ Quaderüberdeckung zu offenen Quadern aufblasen ($sum 2^(-k) epsilon/2$); für unendliches Maß mit $[-n,n]^d$ zerlegen und aufsummieren. (ii)$==> $(i): $U_n$ mit $ell_d^*(U_n without A) <= 1/n$ gibt $A = (inter.big U_n) without N$ mit Nullmenge $N$ (Korollar 1.35, 1.32, Lemma 1.26, 1.29). (i)$<==>$(iii) durch Komplemente (Lemma 1.27).",
        "proved": True,
        "role_note": "Abschluss von Kapitel 1: Zeigt, dass messbare Mengen fast offen/abgeschlossen sind — Schlüssel für Lusin (Satz 2.15)."
    },
    {
        "id": "Korollar 1.47",
        "type": "Korollar",
        "name": "Äußere und innere Regularität des Lebesguemaßes",
        "chapter": 1,
        "section": "1.5",
        "page": 31,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "supporting",
        "order": 10,
        "summary": "$ell_d(A) = inf_{U supset A} ell_d(U) = sup_{K subset A} ell_d(K)$",
        "prerequisites": ["$A in cal(M)_d$"],
        "statement": (
            "Für $A in cal(M)_d$ gilt:\n"
            "$ell_d(A) = inf{ell_d(U) : U supset A \" offen\"} = sup{ell_d(C) : C subset A \" abg.\"} = sup{ell_d(K) : K subset A \" kompakt\"}$."
        ),
        "proof": "Übung (folgt aus Satz 1.46 und Ausschöpfung durch $[-n,n]^d$ für Kompakta).",
        "proved": True,
        "role_note": "Liefert die quantitative Approximationsformel für $ell_d(A)$."
    },
    {
        "id": "Korollar 1.48",
        "type": "Korollar",
        "name": "Beidseitige Einschließung",
        "chapter": 1,
        "section": "1.5",
        "page": 31,
        "stage": "stage-measure",
        "subgroup": "sub-measurespace",
        "importance": "supporting",
        "order": 11,
        "summary": "$A in cal(M)_d <==> forall epsilon > 0 exists C subset A subset U : ell_d(U without C) <= epsilon$",
        "prerequisites": ["$A subset RR^d$"],
        "statement": "$A subset RR^d$ ist genau dann Lebesgue-messbar, wenn zu jedem $epsilon > 0$ eine offene Menge $U supset A$ und eine abgeschlossene Menge $C subset A$ mit $ell_d(U without C) <= epsilon$ existieren.",
        "proof": "Übung (Kombination aus Satz 1.46(ii) und (iii)).",
        "proved": True,
        "role_note": "Kompakte Sandwich-Charakterisierung der Lebesgue-Messbarkeit."
    },
]
