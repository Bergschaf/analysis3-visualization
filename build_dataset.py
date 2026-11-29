#!/usr/bin/env python3
"""Assemble the clean, verified 109-entry theorems_v2.json dataset from stage modules."""

import json
import re
from data_stage_a import ENTRIES as STAGE_A
from data_stage_b import ENTRIES as STAGE_B
from data_stage_c import ENTRIES as STAGE_C
from data_stage_d import ENTRIES as STAGE_D
from data_stage_e import ENTRIES as STAGE_E


STAGES = [
    {
        "id": "stage-measure",
        "name": "Stufe A",
        "title": "Vom Volumen zum Lebesguemaß",
        "color": "#58a6ff",
        "sections": "Kap. 1 · 1.1–1.5 (S. 7–31)",
        "question": "Warum reicht der Jordaninhalt nicht aus, und wie konstruieren wir ein $sigma$-additives Maß?",
        "purpose": (
            "Vitali und Banach-Tarski zeigen: Auf ganz $cal(P)(RR^d)$ gibt es kein ideales Volumen. "
            "Über endliche Quader ($lambda$) und abzählbare Überdeckungen ($ell_d^*$) filtert das Carathéodory-Kriterium "
            "genau die $sigma$-Algebra $cal(M)_d$, auf der $ell_d$ ein vollständiges, reguläres Maß wird."
        ),
        "takeaway": "Endliche Quader $->$ $ell_d^*$ $->$ Carathéodory $cal(M)_d$ $->$ reguläres Maß $ell_d$",
    },
    {
        "id": "stage-functions",
        "name": "Stufe B",
        "title": "Von messbaren Mengen zu messbaren Funktionen",
        "color": "#3fb950",
        "sections": "Kap. 2 · 2.1–2.2 (S. 33–41)",
        "question": "Welche Funktionen passen zu $cal(M)_d$ und wie lassen sie sich approximieren?",
        "purpose": (
            "Messbarkeit über Niveaumengen ${f <= c} in cal(M)_d$ ist stabil unter Operationen und Grenzwerten. "
            "Treppenfunktionen $T(Omega)$ (endliches Maß bei $a_n != 0$) bilden eine echte Teilklasse einfacher Funktionen "
            "und approximieren jede messbare Funktion punktweise (Satz 2.13); Egoroff und Lusin liefern Fast-Gleichmäßigkeit bzw. Fast-Stetigkeit."
        ),
        "takeaway": "Niveaumengen $->$ $T(Omega) subset \"einfach\" subset \"messbar\"$ $->$ Approximation (Satz 2.13)",
    },
    {
        "id": "stage-integral",
        "name": "Stufe C",
        "title": "Das Lebesgueintegral aufbauen",
        "color": "#d29922",
        "sections": "Kap. 3 · 3.1–3.5 (S. 43–55)",
        "question": "Wie erweitert man das Integral schrittweise von Treppenfunktionen auf allgemeine Funktionen?",
        "purpose": (
            "Konstruktion als 4-stufige Treppe (Wertebereich statt Definitionsbereich zerlegen): "
            "Treppenfunktionen $->$ nichtnegative einfache $->$ nichtnegative messbare ($sup$) $->$ allgemeine integrierbare ($f^+ - f^-$). "
            "Satz 3.12 (Monotone Konvergenz) legitimiert den Grenzwerttausch."
        ),
        "takeaway": "$T(Omega)$ $->$ einfach ($>= 0$) $->$ messbar ($>= 0$) + Satz 3.12 $->$ integrierbar ($cal(L)^1$)",
    },
    {
        "id": "stage-convergence",
        "name": "Stufe D",
        "title": "Funktionenräume & Konvergenzsätze",
        "color": "#f778ba",
        "sections": "Kap. 3 · 3.6–3.8 (S. 56–64)",
        "question": "Welche Raumstruktur entsteht modulo f.ü.-Gleichheit und wann darf man $lim$ und $integral$ tauschen?",
        "purpose": (
            "Äquivalenzklassen $[f]$ modulo fast-überall-Gleichheit machen $L^1(Omega)$ und $L^p(Omega)$ zu normierten Räumen. "
            "Aus Satz 3.12 folgt Fatou (Satz 3.28) und über Lemma 3.30 die Majorisierte Konvergenz (Satz 3.31). "
            "Die Riemann-Brücke (Sätze 3.32–3.33) verankert die Theorie an der klassischen Analysis."
        ),
        "takeaway": "Satz 3.12 $->$ Fatou $->$ Lemma 3.30 $->$ Majorisierte Konvergenz; Brücke zu Riemann",
    },
    {
        "id": "stage-prod",
        "name": "Stufe E",
        "title": "Mehrdimensionale Integration",
        "color": "#a371f7",
        "sections": "Kap. 3 · 3.9–3.10 (S. 65–76)",
        "question": "Wie zerlegt man Produktintegrale und wie transformiert sich das Integral unter Koordinatenwechsel?",
        "purpose": (
            "Cavalieri misst Mengen über Schnitte; darauf bauen Fubini (integrierbare $f$) und Tonelli (nichtnegative messbare $f$) "
            "zur Berechnung via iterierter Integrale. Die Transformationsformel (Satz 3.46) krönt den Kurs mit dem Volumenverzerrungsfaktor $|det D Phi|$."
        ),
        "takeaway": "Cavalieri $->$ Fubini / Tonelli $->$ Transformationsformel ($|det D Phi|$)",
    },
]

SUBGROUPS = [
    # Stage A
    {
        "id": "sub-obstruction",
        "title": "1.1 Maßproblem & Obstruktionen",
        "stage": "stage-measure",
        "order": 1,
        "purpose": "Riemann versagt bei der Dirichlet-Funktion. Vitali & Banach-Tarski zeigen: Auf ganz $cal(P)(RR^d)$ gibt es kein Maß $==>$ Mengensystem einschränken.",
    },
    {
        "id": "sub-jordan",
        "title": "1.2 Jordanscher Inhalt",
        "stage": "stage-measure",
        "order": 2,
        "purpose": "Endliche Quaderapproximationen von innen/außen ($lambda_*, lambda^*$): beschränkte Mengen bilden nur einen Ring, nur endlich additiv.",
    },
    {
        "id": "sub-outer",
        "title": "1.3 Äußeres Lebesguemaß",
        "stage": "stage-measure",
        "order": 3,
        "purpose": "Abzählbare halboffene Quaderüberdeckungen definieren $ell_d^*$ auf ganz $cal(P)(RR^d)$: monoton, $sigma$-subadditiv, translationsinvariant — aber nicht $sigma$-additiv.",
    },
    {
        "id": "sub-caratheodory",
        "title": "1.4 Carathéodory & $sigma$-Algebra $cal(M)_d$",
        "stage": "stage-measure",
        "order": 4,
        "purpose": "Das Spaltungskriterium filtert $cal(M)_d subset.neq cal(P)(RR^d)$ heraus — eine $sigma$-Algebra mit $sigma$-additivem $ell_d^*$, die $cal(B)_d$ und alle Jordan-messbaren Mengen umfasst.",
    },
    {
        "id": "sub-measurespace",
        "title": "1.5 Maßraum $(RR^d, cal(M)_d, ell_d)$ & Regularität",
        "stage": "stage-measure",
        "order": 5,
        "purpose": "Einschränkung liefert das vollständige, $sigma$-endliche Maß $ell_d$, stetig von innen/außen und regulär durch offene/abgeschlossene Mengen.",
    },
    # Stage B
    {
        "id": "sub-levelsets",
        "title": "2.1 Messbarkeit über Niveaumengen",
        "stage": "stage-functions",
        "order": 1,
        "purpose": "Subniveaumengen ${f <= c} in cal(M)_d$ machen Stetigkeit, Summen, Produkte und Limites messbar.",
    },
    {
        "id": "sub-simple",
        "title": "2.2a Einfache & Treppenfunktionen",
        "stage": "stage-functions",
        "order": 2,
        "purpose": "Endliche Linearkombinationen von Indikatoren: Treppenfunktionen $T(Omega)$ fordern zusätzlich Reellwertigkeit und $ell_d(A_n) < oo$ für $a_n != 0$.",
    },
    {
        "id": "sub-approx",
        "title": "2.2b Approximation & Regularität",
        "stage": "stage-functions",
        "order": 3,
        "purpose": "Satz 2.13 liefert $f_n -> f$ durch $T(Omega)$ (Grundlage von Stufe C); Egoroff und Lusin sind Regularitätsfolgen auf messbaren Räumen.",
    },
    # Stage C
    {
        "id": "sub-history",
        "title": "3.1 Historische Zugänge (Riemann vs. Lebesgue vs. Young)",
        "stage": "stage-integral",
        "order": 0,
        "purpose": "Riemann zerlegt den Definitionsbereich $[a,b]$; Lebesgue zerlegt den Wertebereich in Niveaumengen und misst deren Größe mit $ell_d$ (Young: Zerlegung in messbare Mengen).",
    },
    {
        "id": "sub-step",
        "title": "3.2 Stufe 1: Treppenfunktionen $T(Omega)$",
        "stage": "stage-integral",
        "order": 1,
        "purpose": "Einstieg mit immer endlichen gewichteten Summen $sum a_n ell_d(A_n)$ — Linearität, Monotonie, Normierung.",
    },
    {
        "id": "sub-simple-nonneg",
        "title": "3.3 Stufe 2: Nichtnegative einfache Funktionen",
        "stage": "stage-integral",
        "order": 2,
        "purpose": "Werte in $[0, +oo]$ und Mengen mit $ell_d = +oo$ zulassen; Satz 3.6 beweist erstmals monotone Konvergenz.",
    },
    {
        "id": "sub-nonneg",
        "title": "3.4 Stufe 3: Nichtnegative messbare Funktionen",
        "stage": "stage-integral",
        "order": 3,
        "purpose": "Supremum über einfache Untersummen; Satz 3.12 (Monotone Konvergenz) ist der zentrale Motor der Theorie.",
    },
    {
        "id": "sub-signed",
        "title": "3.5 Stufe 4: Allgemeine & integrierbare Funktionen",
        "stage": "stage-integral",
        "order": 4,
        "purpose": "Zerlegung $f = f^+ - f^-$: Unterscheidung zwischen quasiintegrierbar ($overline(RR)$) und integrierbar ($cal(L)^1(Omega)$, $|f|$ integrierbar).",
    },
    # Stage D
    {
        "id": "sub-l1",
        "title": "3.6 Die normierten Räume $L^1(Omega)$ & $L^p(Omega)$",
        "stage": "stage-convergence",
        "order": 1,
        "purpose": "Äquivalenzklassen modulo f.ü.-Gleichheit machen $|dot|_1$ zur Norm. $L^1, L^p, L^oo$ sind eigenständige Räume (ohne Hypothese $ell_d(Omega)<oo$ keine Inklusionskette!).",
    },
    {
        "id": "sub-convergence-thms",
        "title": "3.7 Konvergenzsätze (Fatou & Majorisierte Konvergenz)",
        "stage": "stage-convergence",
        "order": 2,
        "purpose": "Ohne Monotonie liefert Fatou (Satz 3.28) die $liminf$-Schranke; mit integrierbarer Majorante $g$ liefert Satz 3.31 volle Konvergenz.",
    },
    {
        "id": "sub-riemann-bridge",
        "title": "3.8 Brücke zum Riemann-Integral",
        "stage": "stage-convergence",
        "order": 3,
        "purpose": "Lebesgue charakterisiert Riemann-Integrierbarkeit (f.ü. stetig) und beweist Gleichheit der Integrale.",
    },
    # Stage E
    {
        "id": "sub-product",
        "title": "3.9 Produkträume: Cavalieri, Fubini & Tonelli",
        "stage": "stage-prod",
        "order": 1,
        "purpose": "Cavalieri (Schnitte) $==>$ Fubini (für integrierbare $f$) vs. Tonelli (für $f >= 0$, Werte in $[0,+oo]$).",
    },
    {
        "id": "sub-transform",
        "title": "3.10 Die Transformationsformel",
        "stage": "stage-prod",
        "order": 2,
        "purpose": "1D-Substitution $==>$ $C^1$-Diffeomorphismen $==>$ Bildmaß-Schranke mit $|det D Phi|$ $==>$ allgemeine Transformationsformel.",
    },
]

# Verified proof dependencies directly supported by Skript_aktuell.pdf
# Convention: dependent -> prerequisite (arrowhead points TO the prerequisite used in the proof)
PROOF_DEPENDENCIES = [
    # Stage A — Measure construction
    {"dependent": "Satz 1.2", "prerequisite": "Definition 1.1", "page": 25,
     "evidence": "„Wir haben nämlich nur die in Definition 1.1 verlangten Eigenschaften benutzt um einen Widerspruch herbei zu führen.“ (Bsp. 5, S. 25)"},
    {"dependent": "Satz 1.2", "prerequisite": "Satz 1.23", "page": 25,
     "evidence": "„Und schließlich sichert die Translationsinvarianz (Satz 1.23 (iii)) des äußeren Lebesguemaßes ℓ*₁(Aₙ) = ℓ*₁(A) für alle n.“ (S. 25)"},
    {"dependent": "Satz 1.2", "prerequisite": "Satz 1.21", "page": 25,
     "evidence": "„Zusammen erhalten wir aus der Monotonie des äußeren Lebesguemaßes: 1 ≤ ℓ*₁(⋃ Aₙ) ≤ 2.“ (S. 25)"},

    {"dependent": "Lemma 1.10", "prerequisite": "Lemma 1.9", "page": 14,
     "evidence": "„Nach Lemma 1.9 enthält dann |x, y| ⊂ C (da C konvex) den für (ii) nötigen Randpunkt...“ (S. 14)"},
    {"dependent": "Satz 1.11", "prerequisite": "Lemma 1.10", "page": 14,
     "evidence": "„Die zu W̄ₙ(A) gehörenden konvexen Würfel n-ter Stufe gehören nach Lemma 1.10 entweder zu Wₙ(Å) oder zu W̄ₙ(∂A).“ (S. 14)"},
    {"dependent": "Satz 1.11", "prerequisite": "Lemma 1.8", "page": 14,
     "evidence": "„Die Behauptung folgt dann sofort aus den Konvergenzen in [Lemma] 1.8 und Satz 1.7 (vi).“ (im Skript versehentlich als Satz 1.8, S. 14)"},
    {"dependent": "Satz 1.11", "prerequisite": "Satz 1.7", "page": 14,
     "evidence": "„...aus den Konvergenzen in Satz 1.8 und Satz 1.7 (vi).“ (S. 14)"},
    {"dependent": "Satz 1.12", "prerequisite": "Satz 1.11", "page": 14,
     "evidence": "„Beweis. Nach Satz 1.11 (i) gilt genau dann λ_*(A) = λ*(A) (Jordan-Messbarkeit) wenn λ*(∂A) = 0.“ (S. 14)"},
    {"dependent": "Satz 1.13", "prerequisite": "Satz 1.12", "page": 14,
     "evidence": "„λ*(∂A ∪ ∂B) ≤ λ*(∂A) + λ*(∂B) = 0. Satz 1.12 liefert dann die Aussagen.“ (S. 14)"},
    {"dependent": "Satz 1.15", "prerequisite": "Satz 1.11", "page": 15,
     "evidence": "„Für die Additivität (ii) nutzen wir Satz 1.11 (iii) und λ* = λ auf Jordan-messbaren Mengen.“ (S. 15)"},
    {"dependent": "Satz 1.23", "prerequisite": "Satz 1.7", "page": 18,
     "evidence": "Nutzt Jordan-Messbarkeit und Volumen von Quadern (Satz 1.7 (iii)) für (ii) Normierung."},

    {"dependent": "Lemma 1.26", "prerequisite": "Definition 1.24", "page": 20,
     "evidence": "„...ergibt die Monotonie des äußeren Lebesguemaßes: ℓ*d(B) ≥ 0 + ℓ*d(B\\A) = ℓ*d(B∩A) + ℓ*d(B\\A).“ (S. 20)"},
    {"dependent": "Lemma 1.27", "prerequisite": "Definition 1.24", "page": 20,
     "evidence": "„Das ergibt sich sofort aus der Definition, denn ℓ*d(B) = ℓ*d(B∩A) + ℓ*d(B∩Aᶜ).“ (S. 20)"},
    {"dependent": "Lemma 1.28", "prerequisite": "Satz 1.13", "page": 21,
     "evidence": "„Für jedes k sind dann nach Satz 1.13 auch Q_k ∩ A und Q_k \\ A Jordan-messbar...“ (S. 21)"},
    {"dependent": "Lemma 1.28", "prerequisite": "Satz 1.15", "page": 21,
     "evidence": "„...und anschließend die Additivität des Jordaninhalts (Satz 1.15(ii)) für jedes k.“ (S. 21)"},
    {"dependent": "Lemma 1.29", "prerequisite": "Definition 1.24", "page": 21,
     "evidence": "Spaltet Testmenge B zweimal mittels Definition 1.24 für A₁ und A₂."},
    {"dependent": "Lemma 1.29", "prerequisite": "Lemma 1.27", "page": 21,
     "evidence": "Schnitt und Differenz ergeben sich aus Vereinigung und Komplement (Lemma 1.27)."},
    {"dependent": "Lemma 1.30", "prerequisite": "Definition 1.24", "page": 22,
     "evidence": "„...liefert die Testmenge B = A₁ ∪ A₂ für die Messbarkeit von A₂: ℓ*d(A₁ ∪ A₂) = ...“ (S. 22)"},
    {"dependent": "Satz 1.31", "prerequisite": "Lemma 1.29", "page": 23,
     "evidence": "„Mit den de-Morganschen Regeln und Lemma 1.29 erhalten wir sofort [die Disjunktierung]...“ (S. 23)"},
    {"dependent": "Korollar 1.32", "prerequisite": "Satz 1.31", "page": 23,
     "evidence": "Abzählbarer Durchschnitt via de Morgan aus abzählbarer Vereinigung (Satz 1.31) und Komplement (Lemma 1.27)."},
    {"dependent": "Korollar 1.32", "prerequisite": "Lemma 1.27", "page": 23,
     "evidence": "Komplementbildung mittels Lemma 1.27."},
    {"dependent": "Satz 1.34", "prerequisite": "Lemma 1.30", "page": 24,
     "evidence": "„...erhalten wir für alle N ∈ ℕ aus der endlichen Additivität, der Monotonie und der σ-Subadditivität...“ (S. 24)"},
    {"dependent": "Satz 1.34", "prerequisite": "Satz 1.21", "page": 24,
     "evidence": "„...der Monotonie und der σ-Subadditivität des äußeren Lebesguemaßes...“ (S. 24)"},
    {"dependent": "Satz 1.34", "prerequisite": "Satz 1.31", "page": 24,
     "evidence": "Benutzt, dass ⋃_{n=1}^∞ A_n wieder messbar ist (Satz 1.31)."},
    {"dependent": "Korollar 1.35", "prerequisite": "Lemma 1.28", "page": 25,
     "evidence": "„...Vereinigung der (Jordan- und damit Lebesgue-)messbaren Quader Q̃_x mit rationalen Koordinaten.“ (S. 25)"},
    {"dependent": "Korollar 1.35", "prerequisite": "Satz 1.31", "page": 25,
     "evidence": "„...also ist U als abzählbare Vereinigung Lebesgue-messbarer [Mengen messbar].“ (S. 25)"},
    {"dependent": "Korollar 1.35", "prerequisite": "Lemma 1.27", "page": 25,
     "evidence": "Abgeschlossene Mengen als Komplemente offener Mengen (Lemma 1.27)."},
    {"dependent": "Definition 1.37", "prerequisite": "Lemma 1.36", "page": 26,
     "evidence": "„Damit ergibt die folgende Definition Sinn“ (Durchschnitt aller σ-Algebren nach Lemma 1.36)."},
    {"dependent": "Definition 1.38", "prerequisite": "Satz 1.34", "page": 27,
     "evidence": "„Das ergibt sich aus den Eigenschaften des äußeren Lebesguemaßes (Satz 1.21(i) und Satz 1.34).“ (S. 27)"},
    {"dependent": "Satz 1.42", "prerequisite": "Definition 1.39", "page": 28,
     "evidence": "„...woraus mittels σ-Additivität [eines Maßes] μ(Aₙ) ↗ μ(⋃ Aₖ) folgt.“ (S. 28)"},
    {"dependent": "Satz 1.46", "prerequisite": "Korollar 1.35", "page": 30,
     "evidence": "Nutzt Messbarkeit offener Uₙ (Korollar 1.35) und abzählbarer Schnitte (Korollar 1.32) in (ii) ⇒ (i)."},
    {"dependent": "Satz 1.46", "prerequisite": "Korollar 1.32", "page": 30,
     "evidence": "G_δ-Schnitt ⋂ Uₙ ist nach Korollar 1.32 messbar."},
    {"dependent": "Satz 1.46", "prerequisite": "Lemma 1.26", "page": 30,
     "evidence": "Restmenge N mit ℓ*d(N) = 0 ist nach Lemma 1.26 messbar."},

    # Stage B — Functions
    {"dependent": "Korollar 2.2", "prerequisite": "Definition 2.1", "page": 34,
     "evidence": "Schreibt {f < c} = ⋃ {f ≤ c − 1/n} mittels Definition 2.1 und σ-Algebra-Axiomen."},
    {"dependent": "Lemma 2.3", "prerequisite": "Korollar 1.35", "page": 34,
     "evidence": "„...A = Ω ∩ C für eine abgeschlossene Menge C ⊂ ℝᵈ. Damit ist A Lebesgue-messbar.“ (S. 34)"},
    {"dependent": "Satz 2.4", "prerequisite": "Korollar 2.2", "page": 35,
     "evidence": "„Nach Korollar 2.2 ist f + g also messbar.“ (S. 35)"},
    {"dependent": "Korollar 2.5", "prerequisite": "Satz 2.4", "page": 36,
     "evidence": "„Die Messbarkeit ... folgt dann sofort wegen lim_{n→∞} fₙ = supₙ fₙ.“ (Satz 2.4(v), S. 36)"},
    {"dependent": "Korollar 2.9", "prerequisite": "Definition 2.7", "page": 36,
     "evidence": "Prüft {f ≤ c} direkt für einfache Funktion (2.2) bzw. über Satz 2.4."},
    {"dependent": "Satz 2.13", "prerequisite": "Definition 2.11", "page": 38,
     "evidence": "Konstruiert explizit Treppenfunktionen g_k ∈ T(Ω) mit g_k → f punktweise."},
    {"dependent": "Satz 2.14", "prerequisite": "Satz 1.42", "page": 39,
     "evidence": "Stetigkeit von außen für endliches Maß (Satz 1.42(ii)) auf E_{k,m} = ⋃_{n≥m} {|fₙ − f| ≥ 1/k}."},
    {"dependent": "Satz 2.15", "prerequisite": "Satz 1.46", "page": 40,
     "evidence": "Wählt zu messbarem A offenes U ⊃ A und kompaktes B ⊂ A (Regularität Satz 1.46 / Korollar 1.47)."},
    {"dependent": "Satz 2.15", "prerequisite": "Satz 2.13", "page": 40,
     "evidence": "„...approximierenden fₙ aus dem Beweis von Satz 2.13 für hinreichend große n...“ (S. 40)"},

    # Stage C — Integral staircase
    {"dependent": "Satz 3.3", "prerequisite": "Definition 3.1", "page": 45,
     "evidence": "Linearität, Monotonie und Normierung direkt aus der Definition 3.1 des Treppenintegrals."},
    {"dependent": "Satz 3.6", "prerequisite": "Definition 3.4", "page": 46,
     "evidence": "Nutzt Summe über Niveaumengen (Definition 3.4) und Stetigkeit von innen (Satz 1.42)."},
    {"dependent": "Satz 3.6", "prerequisite": "Satz 1.42", "page": 47,
     "evidence": "Wendet Maßstetigkeit von innen auf die wachsenden Mengen Bₙ ∩ {f = yₖ} an."},
    {"dependent": "Satz 3.7", "prerequisite": "Satz 1.34", "page": 48,
     "evidence": "Nutzt σ-Additivität von ℓ_d (Satz 1.34) auf {f = yₖ} ∩ Aₙ."},
    {"dependent": "Satz 3.9", "prerequisite": "Definition 3.8", "page": 49,
     "evidence": "„Da jedes der fₙ eine der Funktionen ist, die zum Supremum beitragen, ist ‚≥‘ klar.“ (S. 49)"},
    {"dependent": "Satz 3.9", "prerequisite": "Satz 3.6", "page": 49,
     "evidence": "„Der Satz 3.6 über die monotone Konvergenz für einfache Funktionen ... liefert dann ∫g = lim ∫gₙ ≤ lim ∫fₙ.“ (S. 49)"},
    {"dependent": "Satz 3.11", "prerequisite": "Satz 3.9", "page": 50,
     "evidence": "„Die hₙ bilden also eine im Sinne von Satz 3.9 h von unten approximierende Folge...“ (S. 50)"},
    {"dependent": "Satz 3.12", "prerequisite": "Satz 3.6", "page": 50,
     "evidence": "„...auf die Satz 3.6 anwendbar ist“ (Fall 1 für einfache Funktionen, S. 50)."},
    {"dependent": "Satz 3.12", "prerequisite": "Satz 2.13", "page": 51,
     "evidence": "Diagonalapproximation der fₙ durch einfache, nichtnegative Funktionen (Satz 2.13 / Bem. 3.10)."},
    {"dependent": "Korollar 3.13", "prerequisite": "Satz 3.12", "page": 51,
     "evidence": "Anwendung der Monotonen Konvergenz (Satz 3.12) auf Partialsummen."},
    {"dependent": "Satz 3.14", "prerequisite": "Satz 3.7", "page": 52,
     "evidence": "„Beweis. Übung (vgl. Satz 3.7).“ (S. 52, mittels Korollar 3.13)"},
    {"dependent": "Satz 3.14", "prerequisite": "Korollar 3.13", "page": 52,
     "evidence": "Vertauschung von Integral und Reihe f·1_{⋃ Aₙ} = ∑ f·1_{Aₙ} über Korollar 3.13."},
    {"dependent": "Lemma 3.15", "prerequisite": "Definition 3.8", "page": 52,
     "evidence": "Schließt aus ∫ f dℓ_d = 0 über Untersumme g = (1/k)1_{{f≥1/k}}, dass ℓ_d({f ≥ 1/k}) = 0."},
    {"dependent": "Satz 3.17", "prerequisite": "Definition 3.16", "page": 53,
     "evidence": "Direkt über Zerlegung f = f⁺ − f⁻ (Definition 3.16)."},
    {"dependent": "Satz 3.17", "prerequisite": "Satz 3.11", "page": 53,
     "evidence": "„...dank der positiven Linearität des Integrals für nicht negative [Funktionen].“ (S. 53)"},
    {"dependent": "Satz 3.19", "prerequisite": "Satz 3.17", "page": 54,
     "evidence": "Schließt aus |f| = f⁺ + f⁻ mittels Satz 3.17(i) auf Endlichkeit beider Teile."},
    {"dependent": "Lemma 3.20", "prerequisite": "Satz 3.17", "page": 55,
     "evidence": "Homogenität und Dreiecksungleichung aus Linearität (Satz 3.17) und Monotonie."},
    {"dependent": "Lemma 3.21", "prerequisite": "Satz 3.19", "page": 55,
     "evidence": "„Wir nutzen Satz 3.19 und die Definition des Integrals ∫_Ω |f| dℓ_d.“ (S. 55)"},

    # Stage D — Function spaces & convergence
    {"dependent": "Lemma 3.22", "prerequisite": "Lemma 3.15", "page": 56,
     "evidence": "„...aus der Anwendung von Lemma 3.15“ (auf |f − g| und Nullmengen A±, S. 57)."},
    {"dependent": "Lemma 3.23", "prerequisite": "Lemma 3.21", "page": 57,
     "evidence": "Nutzt ℓ_d({|f| = ∞}) = 0 (Lemma 3.21(ii)) für reellwertige Repräsentanten."},
    {"dependent": "Definition 3.24", "prerequisite": "Lemma 3.23", "page": 57,
     "evidence": "„Dass es sich um einen Vektorraum handelt, folgt aus dem letzten Lemma...“ (S. 57)"},
    {"dependent": "Korollar 3.25", "prerequisite": "Lemma 3.15", "page": 57,
     "evidence": "„Die Definitheit ... ist gerade die aus Lemma 3.15 gefolgerte Aussage ||[f]||₁ = 0 ⇔ f ∼ 0.“ (S. 57)"},
    {"dependent": "Korollar 3.25", "prerequisite": "Lemma 3.20", "page": 57,
     "evidence": "„Nichtnegativität, Endlichkeit, Homogenität und Dreiecksungleichung erbt ||·||₁ direkt von |·|₁.“ (S. 57)"},
    {"dependent": "Korollar 3.25", "prerequisite": "Lemma 3.22", "page": 57,
     "evidence": "Repräsentantenunabhängigkeit aus Lemma 3.22."},

    {"dependent": "Satz 3.28", "prerequisite": "Satz 2.4", "page": 59,
     "evidence": "„Zu k ∈ ℕ definieren wir die nach Satz 2.4 Lebesgue-messbare Funktion g_k = inf_{n≥k} fₙ.“ (S. 59)"},
    {"dependent": "Satz 3.28", "prerequisite": "Satz 3.12", "page": 59,
     "evidence": "„Satz 3.12 über monotone Konvergenz liefert also: ∫ f dℓ_d = lim ∫ g_k dℓ_d ≤ lim inf ∫ fₙ dℓ_d.“ (S. 59)"},
    {"dependent": "Korollar 3.29", "prerequisite": "Satz 3.28", "page": 60,
     "evidence": "Fatou ohne Existenzannahme von lim fₙ, direkt wie Satz 3.28."},
    {"dependent": "Lemma 3.30", "prerequisite": "Korollar 3.29", "page": 60,
     "evidence": "„...wenden wir die Korollar-Variante des Lemmas von Fatou auf die nicht negativen Funktionen gₙ = fₙ − g an.“ (S. 60)"},
    {"dependent": "Satz 3.31", "prerequisite": "Satz 2.4", "page": 61,
     "evidence": "„Die Messbarkeit der punktweisen Grenzfunktion f ergibt sich aus Satz 2.4.“ (S. 61)"},
    {"dependent": "Satz 3.31", "prerequisite": "Satz 3.19", "page": 61,
     "evidence": "„Ferner sind die fₙ ... Lebesgue-integrierbar, da ihre Beträge integrierbar sind.“ (Satz 3.19, S. 61)"},
    {"dependent": "Satz 3.31", "prerequisite": "Lemma 3.30", "page": 61,
     "evidence": "„...erhalten aus den beiden Teilen des Lemmas [3.30] ... lim sup ∫fₙ ≤ ∫f ≤ lim inf ∫fₙ.“ (S. 61)"},
    {"dependent": "Satz 3.32", "prerequisite": "Satz 3.12", "page": 63,
     "evidence": "„Geschickte Anwendung des Satzes über monotone Konvergenz liefert auf gₙ ↗ g und hₙ ↘ h ...“ (S. 63)"},
    {"dependent": "Satz 3.32", "prerequisite": "Lemma 3.15", "page": 63,
     "evidence": "„0 = ∫_{[a,b]} (h − g) dℓ₁, also h = g fast überall.“ (Lemma 3.15, S. 63)"},
    {"dependent": "Satz 3.33", "prerequisite": "Satz 3.32", "page": 64,
     "evidence": "Nutzt Approximation der Riemannschen Ober-/Untersummen durch einfache Funktionen (wie Satz 3.32)."},

    # Stage E — Product spaces & transformation formula
    {"dependent": "Lemma 3.35", "prerequisite": "Satz 3.17", "page": 65,
     "evidence": "Linearität des inneren und äußeren Integrals nach Satz 3.17."},
    {"dependent": "Satz 3.37", "prerequisite": "Lemma 3.35", "page": 68,
     "evidence": "„Die Behauptung folgt nun aus wiederholter Anwendung von Lemma 3.35 auf 1_{Q₁}, ..., 1_{Q_N}.“ (S. 68)"},
    {"dependent": "Satz 3.37", "prerequisite": "Lemma 3.36", "page": 68,
     "evidence": "„...nutzen dann Lemma 3.36 mit Bedingung (a) für 1_{Ω_k} ↗ 1_Ω [und] Bedingung (b) für G_δ-Mengen.“ (S. 68)"},
    {"dependent": "Satz 3.37", "prerequisite": "Satz 1.46", "page": 68,
     "evidence": "Beliebiges messbares Ω als G_δ minus Nullmenge über Regularität (Satz 1.46)."},
    {"dependent": "Satz 3.38", "prerequisite": "Satz 3.37", "page": 69,
     "evidence": "„Beweisidee. Die Behauptung gilt nach Satz 3.37 (I) für messbare Indikatorfunktionen...“ (S. 69)"},
    {"dependent": "Satz 3.38", "prerequisite": "Lemma 3.35", "page": 69,
     "evidence": "„...und dann dank Lemma 3.35 auch für (II) Treppenfunktionen“ und (IV) f = f⁺ − f⁻ (S. 69)"},
    {"dependent": "Satz 3.38", "prerequisite": "Lemma 3.36", "page": 69,
     "evidence": "„...durch Approximation 0 ≤ gₙ ↗ g und Lemma 3.36 unter Bedingung (a).“ (S. 69)"},
    {"dependent": "Korollar 3.39", "prerequisite": "Lemma 3.36", "page": 70,
     "evidence": "„Der Beweis ist praktisch identisch zu dem von Lemma 3.36 [ohne Beschränktheit].“ (S. 70)"},
    {"dependent": "Korollar 3.40", "prerequisite": "Satz 3.37", "page": 70,
     "evidence": "„Im Fall ℓ_{d+d'}(Ω) < ∞ handelt es sich gerade um Satz 3.37; andernfalls auf Ωₙ = Ω ∩ [−n, n]^{d+d'}.“ (S. 70)"},
    {"dependent": "Korollar 3.40", "prerequisite": "Satz 3.12", "page": 71,
     "evidence": "„...folgt dann einerseits aus dem Satz über monotone Konvergenz (angewandt auf mₙ ↗ m)...“ (S. 71)"},
    {"dependent": "Satz 3.41", "prerequisite": "Korollar 3.40", "page": 71,
     "evidence": "Schritt (I) erlaubt Mengen unendlichen Maßes via Korollar 3.40 (analog zu Satz 3.38)."},
    {"dependent": "Satz 3.41", "prerequisite": "Korollar 3.39", "page": 71,
     "evidence": "„Nun liefert Schritt (III) die Behauptung mittels Korollar 3.39.“ (S. 71)"},
    {"dependent": "Korollar 3.42", "prerequisite": "Satz 3.41", "page": 71,
     "evidence": "Wendet Satz 3.41 (Tonelli) auf |f| ≥ 0 an."},
    {"dependent": "Korollar 3.42", "prerequisite": "Satz 3.19", "page": 71,
     "evidence": "Endlichkeit von ∫ |f| liefert Integrierbarkeit von f (Satz 3.19)."},
    {"dependent": "Korollar 3.42", "prerequisite": "Satz 3.38", "page": 71,
     "evidence": "Für integrierbares f liefert Satz 3.38 (Fubini) die Vertauschbarkeit."},

    {"dependent": "Lemma 3.43", "prerequisite": "Satz 3.33", "page": 72,
     "evidence": "Überträgt klassische 1D-Substitutionsregel auf das Lebesgue-Integral (Satz 3.33)."},
    {"dependent": "Satz 3.45", "prerequisite": "Definition 3.44", "page": 73,
     "evidence": "Nutzt Stetigkeit und Invertierbarkeit von DΦ eines C¹-Diffeomorphismus (Definition 3.44)."},
    {"dependent": "Satz 3.45", "prerequisite": "Satz 3.38", "page": 73,
     "evidence": "„...über eine offene und damit messbare Menge können wir nun den Satz von Fubini nutzen.“ (S. 73)"},
    {"dependent": "Satz 3.45", "prerequisite": "Satz 3.31", "page": 75,
     "evidence": "„Satz 3.31 von der majorisierten Konvergenz liefert also ℓ*d(Φ(R)) ≤ ... ∫_R |det DΦ| dℓ_d.“ (S. 75)"},
    {"dependent": "Satz 3.45", "prerequisite": "Satz 3.12", "page": 75,
     "evidence": "„Die Behauptung für U folgt mit dem Satz über monotone Konvergenz und 1_{Ω∩Uₙ} ↗ 1_Ω.“ (S. 73–75)"},
    {"dependent": "Satz 3.45", "prerequisite": "Satz 1.46", "page": 75,
     "evidence": "Überträgt Messbarkeit und Maßschranke mittels Regularität (Satz 1.46) auf alle messbaren Ω ⊂ U."},
    {"dependent": "Satz 3.46", "prerequisite": "Satz 3.45", "page": 76,
     "evidence": "„(II) Satz 3.45 liefert nun die Aussage für Indikatorfunktionen messbarer Mengen.“ (S. 77)"},
    {"dependent": "Satz 3.46", "prerequisite": "Satz 3.9", "page": 77,
     "evidence": "„...einfacher messbarer Funktionen und Satz 3.9 auf der linken Seite sowie dem Satz über monotone Konvergenz...“ (S. 77)"},
    {"dependent": "Satz 3.46", "prerequisite": "Satz 3.12", "page": 77,
     "evidence": "„...sowie dem Satz über monotone Konvergenz für (fₙ ◦ Φ)|det DΦ| ↗ (f ◦ Φ)|det DΦ|.“ (S. 77)"},
]

# Conceptual / inclusion / course-spine relations (visually distinct from proof dependencies!)
CONCEPT_RELATIONS = [
    # Stage-to-stage course spine
    {"from": "stage-measure", "to": "stage-functions", "kind": "spine", "label": "Messbare Mengen $cal(M)_d$"},
    {"from": "stage-functions", "to": "stage-integral", "kind": "spine", "label": "Approximation durch $T(Omega)$"},
    {"from": "stage-integral", "to": "stage-convergence", "kind": "spine", "label": "$cal(L)^1 -> L^1, L^p$ & Konvergenz"},
    {"from": "stage-convergence", "to": "stage-prod", "kind": "spine", "label": "Produktmaße & Koordinatenwechsel"},

    # Integral staircase inside Stage C
    {"from": "sub-step", "to": "sub-simple-nonneg", "kind": "staircase", "label": "$ell_d = +oo$ & Wert $+oo$ erlaubt"},
    {"from": "sub-simple-nonneg", "to": "sub-nonneg", "kind": "staircase", "label": "$sup$ über einfache $g <= f$"},
    {"from": "sub-nonneg", "to": "sub-signed", "kind": "staircase", "label": "$f = f^+ - f^-$"},

    # Valid mathematical inclusions & structural links (NO false Lp or Borel/Jordan nesting!)
    {"from": "Satz 1.12", "to": "Definition 1.18", "kind": "inclusion",
     "label": "beschränkt & endlich $->$ abzählbare Überdeckungen"},
    {"from": "Definition 1.18", "to": "Definition 1.24", "kind": "inclusion",
     "label": "$ell_d^*$ nicht additiv $->$ Carathéodory-Filter $cal(M)_d$"},
    {"from": "Satz 1.13", "to": "Lemma 1.28", "kind": "inclusion",
     "label": "Jordan-messbar $subset cal(M)_d$"},
    {"from": "Definition 1.37", "to": "Definition 1.24", "kind": "inclusion",
     "label": "$cal(B)_d subset cal(M)_d subset.neq cal(P)(RR^d)$"},
    {"from": "Definition 2.11", "to": "Definition 2.7", "kind": "inclusion",
     "label": "$T(Omega) subset$ einfache Fktn. ($ell_d(A_n) < oo$)"},
    {"from": "Definition 2.7", "to": "Definition 2.1", "kind": "inclusion",
     "label": "einfache messbare $subset$ messbare Fktn."},
    {"from": "Satz 3.38", "to": "Satz 3.41", "kind": "comparison",
     "label": "Fubini ($f$ integr.) vs. Tonelli ($f >= 0$)"},
    {"from": "Satz 3.33", "to": "Definition 3.16", "kind": "inclusion",
     "label": "Riemann-integr. $subset$ Lebesgue-integr."},
]


def main():
    all_entries = STAGE_A + STAGE_B + STAGE_C + STAGE_D + STAGE_E
    assert len(all_entries) == 109, f"Expected 109 entries, got {len(all_entries)}"

    ids = [e["id"] for e in all_entries]
    assert len(set(ids)) == 109, "Duplicate IDs found!"

    # Verify numbering completeness 1.1..1.48, 2.1..2.15, 3.1..3.46
    nums = {tuple(map(int, e["id"].split()[1].split("."))) for e in all_entries}
    expected = (
        {(1, i) for i in range(1, 49)}
        | {(2, i) for i in range(1, 16)}
        | {(3, i) for i in range(1, 47)}
    )
    assert nums == expected, f"Mismatch: missing={expected - nums}, extra={nums - expected}"

    # Verify all proof_dependencies point to valid IDs and dependent != prerequisite
    id_set = set(ids)
    for dep in PROOF_DEPENDENCIES:
        assert dep["dependent"] in id_set, f"Unknown dependent: {dep['dependent']}"
        assert dep["prerequisite"] in id_set, f"Unknown prerequisite: {dep['prerequisite']}"
        assert dep["dependent"] != dep["prerequisite"], f"Self-loop: {dep['dependent']}"

    # Attach per-entry kind & proof_dependencies
    results = []
    defs = []
    for e in all_entries:
        entry = dict(e)
        entry["kind"] = "def" if entry["type"] == "Definition" else "thm"
        entry["proof_dependencies"] = [
            d for d in PROOF_DEPENDENCIES if d["dependent"] == entry["id"]
        ]
        if entry["kind"] == "def":
            defs.append(entry)
        else:
            results.append(entry)

    out = {
        "course": {
            "title": "Höhere Analysis (Analysis 3)",
            "lecturer": "Jan Fuhrmann",
            "semester": "Wintersemester 2026/27",
            "source": "Skript_aktuell.pdf",
        },
        "stages": STAGES,
        "subgroups": SUBGROUPS,
        "proof_dependencies": PROOF_DEPENDENCIES,
        "concept_relations": CONCEPT_RELATIONS,
        "results": results,
        "defs": defs,
    }

    with open("theorems_v2.json", "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2, ensure_ascii=False)

    print(f"Built theorems_v2.json: {len(results)} results + {len(defs)} defs = {len(all_entries)} total")
    print(f"Core items: {sum(1 for e in all_entries if e['importance']=='core')}, Supporting: {sum(1 for e in all_entries if e['importance']=='supporting')}")
    print(f"Verified proof dependencies: {len(PROOF_DEPENDENCIES)}")
    print(f"Concept relations: {len(CONCEPT_RELATIONS)}")


if __name__ == "__main__":
    main()
