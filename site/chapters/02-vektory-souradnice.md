# Vektory a souřadnicové soustavy

## Vektory a jejich operace <span class="page-ref">str. 4</span>

::: {.definice}
**Definice (Vektor).** Vektor $\vec{v}$ je veličina určená svou **velikostí** $v = |\vec{v}|$ a **jednotkovým směrem** $\vec{v}/|\vec{v}|$ (pro $\vec{v} \neq \vec{0}$).
:::

S vektory umíme provádět základní algebraické operace:

- **Násobení číslem (skalárem):** vektor $c\vec{a}$ má velikost $|c|\,|\vec{a}|$; pro $c > 0$ má stejný směr jako $\vec{a}$ (např. $2\vec{a}$), pro $c < 0$ opačný směr (např. $-\vec{a}$).
- **Sčítání a odčítání:** geometricky podle pravidla rovnoběžníku nebo trojúhelníku; rozdíl je definován jako

$$\vec{a} - \vec{b} = \vec{a} + (-1)\vec{b}.$$

### Kartézská reprezentace

V pravotočivé kartézské souřadnicové soustavě $(x, y, z)$ zavádíme navzájem kolmé jednotkové bázové vektory $\vec{i}, \vec{j}, \vec{k}$ ve směrech kladných poloos $x, y, z$. Libovolný vektor pak rozepíšeme pomocí jeho složek:

$$\vec{v} = v_x \vec{i} + v_y \vec{j} + v_z \vec{k} = (v_x, v_y, v_z), \qquad |\vec{v}| = \sqrt{v_x^2 + v_y^2 + v_z^2}.$$

Sčítání a násobení skalárem se v kartézských složkách provádějí jednoduše po jednotlivých složkách:

$$\vec{a} + \vec{b} = (a_x + b_x,\; a_y + b_y,\; a_z + b_z), \qquad c\vec{a} = (ca_x,\; ca_y,\; ca_z).$$

### Skalární součin a Einsteinova sumační notace

**Skalární součin** dvou vektorů $\vec{a}$ a $\vec{b}$ definuje číslo

$$\vec{a} \cdot \vec{b} = a_x b_x + a_y b_y + a_z b_z = \sum_{i=1}^{3} a_i b_i = a_i b_i,$$

kde jsme využili přeznačení indexů $1, 2, 3 \leftrightarrow x, y, z$ a tzv. **Einsteinovu sumační notaci**: přes každý index, který se v jednom členu vyskytuje právě dvakrát, se automaticky sčítá od $1$ do $3$.

Geometricky je skalární součin roven

$$\vec{a} \cdot \vec{b} = ab\cos\theta,$$

kde $a = |\vec{a}|$, $b = |\vec{b}|$ a $\theta$ je úhel sevřený vektory $\vec{a}$ a $\vec{b}$. Velikost průmětu vektoru $\vec{a}$ do směru vektoru $\vec{b}$ je tedy $\frac{\vec{a}\cdot\vec{b}}{|\vec{b}|} = a\cos\theta$.

Pro úhly $\alpha, \beta, \gamma$, které svírá vektor $\vec{a}$ s kladnými poloosami $x, y, z$, dostáváme tzv. **směrové kosiny**:

$$\vec{a}\cdot\vec{i} = a\cos\alpha, \qquad \vec{a}\cdot\vec{j} = a\cos\beta, \qquad \vec{a}\cdot\vec{k} = a\cos\gamma,$$

které z definice velikosti vektoru splňují normovací podmínku

$$\cos^2\alpha + \cos^2\beta + \cos^2\gamma = 1.$$

### Vektorový součin

**Vektorový součin** $\vec{a} \times \vec{b}$ v pravotočivém kartézském systému ($\vec{k} = \vec{i} \times \vec{j}$) je vektor zapsatelný symbolickým determinantem:

$$\vec{a} \times \vec{b} = \begin{vmatrix} \vec{i} & \vec{j} & \vec{k} \\ a_x & a_y & a_z \\ b_x & b_y & b_z \end{vmatrix} = \begin{pmatrix} a_y b_z - a_z b_y \\ a_z b_x - a_x b_z \\ a_x b_y - a_y b_x \end{pmatrix}.$$

Vektor $\vec{a} \times \vec{b}$ je kolmý na rovinu určenou vektory $\vec{a}$ a $\vec{b}$, jeho orientaci určuje **pravidlo pravé ruky** (pravotočivý systém: prsty směřují od $\vec{a}$ k $\vec{b}$ přes menší úhel $\theta$, palec ukazuje směr $\vec{a} \times \vec{b}$) a jeho velikost odpovídá obsahu rovnoběžníku sevřeného oběma vektory:

$$|\vec{a} \times \vec{b}| = ab\sin\theta.$$

<figure class="diagram">
<svg viewBox="0 0 560 220" width="560" height="220" role="img" aria-label="Geometrický význam skalárního a vektorového součinu">
<title>Skalární součin a vektorový součin</title>
<defs>
<marker id="arr-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/></marker>
<marker id="arr-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
<marker id="arr-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/></marker>
</defs>
<text x="130" y="24" text-anchor="middle" font-size="13" font-weight="600" fill="var(--diagram-stroke)">(a) Skalární součin</text>
<line x1="40" y1="160" x2="225" y2="160" stroke="var(--diagram-stroke)" stroke-width="2" marker-end="url(#arr-s)"/>
<text x="233" y="164" font-size="13" font-style="italic" fill="var(--diagram-stroke)">b&#8407;</text>
<line x1="40" y1="160" x2="155" y2="68" stroke="var(--diagram-accent)" stroke-width="2" marker-end="url(#arr-a)"/>
<text x="100" y="96" font-size="13" font-style="italic" fill="var(--diagram-accent)">a&#8407;</text>
<line x1="155" y1="68" x2="155" y2="160" stroke="var(--diagram-muted)" stroke-width="1.3" stroke-dasharray="4 3"/>
<rect x1="147" y1="152" width="8" height="8" fill="none" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="40" y1="166" x2="155" y2="166" stroke="var(--diagram-accent2)" stroke-width="2"/>
<text x="97" y="186" text-anchor="middle" font-size="12" fill="var(--diagram-accent2)">(a&#8407; &#183; b&#8407;) / |b&#8407;| = a cos &#952;</text>
<path d="M 78 160 A 38 38 0 0 0 70 136" fill="none" stroke="var(--diagram-muted)" stroke-width="1.4"/>
<text x="82" y="148" font-size="12" font-style="italic" fill="var(--diagram-muted)">&#952;</text>
<line x1="275" y1="20" x2="275" y2="200" stroke="var(--diagram-muted)" stroke-width="1" opacity="0.35"/>
<text x="415" y="24" text-anchor="middle" font-size="13" font-weight="600" fill="var(--diagram-stroke)">(b) Vektorový součin</text>
<polygon points="340,165 455,165 505,120 390,120" fill="var(--diagram-accent)" opacity="0.14" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="340" y1="165" x2="455" y2="165" stroke="var(--diagram-stroke)" stroke-width="2" marker-end="url(#arr-s)"/>
<text x="405" y="183" font-size="13" font-style="italic" fill="var(--diagram-stroke)">a&#8407;</text>
<line x1="340" y1="165" x2="390" y2="120" stroke="var(--diagram-accent)" stroke-width="2" marker-end="url(#arr-a)"/>
<text x="352" y="136" font-size="13" font-style="italic" fill="var(--diagram-accent)">b&#8407;</text>
<line x1="340" y1="165" x2="340" y2="54" stroke="var(--diagram-accent2)" stroke-width="2.2" marker-end="url(#arr-a2)"/>
<text x="348" y="64" font-size="13" font-style="italic" fill="var(--diagram-accent2)">a&#8407; &#215; b&#8407;</text>
<path d="M 380 165 A 40 40 0 0 0 368 140" fill="none" stroke="var(--diagram-muted)" stroke-width="1.4" marker-end="url(#arr-s)"/>
<text x="387" y="152" font-size="12" font-style="italic" fill="var(--diagram-muted)">&#952;</text>
<text x="422" y="148" text-anchor="middle" font-size="11" fill="var(--diagram-muted)">S = ab sin &#952;</text>
<text x="422" y="200" text-anchor="middle" font-size="11" fill="var(--diagram-muted)">pravidlo pravé ruky</text>
</svg>
<figcaption>Geometrický význam součinů vektorů: (a) projekce při skalárním součinu; (b) směr a velikost vektorového součinu v pravotočivé soustavě.</figcaption>
</figure>

### Kroneckerovo delta a Levi-Civitův symbol

Pro kompaktní indexové výpočty zavádíme dva důležité symboly:

$$\delta_{ij} = \begin{cases} 1, & i = j, \\ 0, & i \neq j, \end{cases}$$

a úplně antisymetrický **Levi-Civitův symbol** $\epsilon_{ijk}$ ($\epsilon_{123} = +1$ pro sudé permutace $(1,2,3)$, $-1$ pro liché permutace a $0$, pokud se některé dva indexy opakují). S jejich pomocí lze v Einsteinově notaci zapsat skalární i vektorový součin a užitečnou kontrakční identitu:

$$\vec{a}\cdot\vec{b} = \delta_{ij} a_i b_j, \qquad [\vec{a}\times\vec{b}]_i = \epsilon_{ijk} a_j b_k, \qquad \epsilon_{ijk}\epsilon_{ilm} = \delta_{jl}\delta_{km} - \delta_{jm}\delta_{kl}.$$

## Křivočaré souřadnicové soustavy <span class="page-ref">str. 5</span>

Mnoho fyzikálních úloh má válcovou nebo kulovou symetrii, kde jsou kartézské souřadnice zbytečně komplikované.

### Polární souřadnice (2D)

Polohu bodu v rovině popíšeme vzdáleností od počátku $R \in [0, \infty)$ a úhlem $\varphi \in [0, 2\pi)$ měřeným od kladné poloosy $x$ proti směru hodinových ručiček (v počátku $R = 0$ není $\varphi$ jednoznačně určen):

$$\begin{aligned}
x &= R\cos\varphi, \\
y &= R\sin\varphi
\end{aligned}
\qquad \Longleftrightarrow \qquad
\begin{aligned}
R &= \sqrt{x^2 + y^2}, \\
\varphi &= \operatorname{atan2}(y, x).
\end{aligned}$$

Funkce $\operatorname{atan2}(y, x)$ vrací hodnotu $\arctan(y/x)$ se správným kvadrantovým znaménkem *(pozor na pořadí argumentů: standardně v matematice i v knihovnách typu Python/NumPy či C se píše `atan2(y, x)`; v rukopise je pořadí prohozeno jako `atan2(x, y)`)*.

### Válcové (cylindrické) souřadnice

Válcové souřadnice $(R, \varphi, z)$ vzniknou prostým rozšířením 2D polárních souřadnic o kartézskou souřadnici $z \in (-\infty, \infty)$:

$$\begin{aligned}
x &= R\cos\varphi, \\
y &= R\sin\varphi, \\
z &= z
\end{aligned}
\qquad \Longleftrightarrow \qquad
\begin{aligned}
R &= \sqrt{x^2 + y^2}, \\
\varphi &= \operatorname{atan2}(y, x), \\
z &= z.
\end{aligned}$$

### Sférické souřadnice

Polohu bodu v prostoru popíšeme poloměrem $r \in [0, \infty)$, polárním úhlem $\theta \in [0, \pi]$ měřeným od kladné poloosy $z$ a azimutálním úhlem $\varphi \in [0, 2\pi)$ v rovině $xy$:

$$\begin{aligned}
x &= r\sin\theta\cos\varphi, \\
y &= r\sin\theta\sin\varphi, \\
z &= r\cos\theta
\end{aligned}
\qquad \Longleftrightarrow \qquad
\begin{aligned}
r &= \sqrt{x^2 + y^2 + z^2}, \\
\varphi &= \operatorname{atan2}(y, x), \\
\theta &= \arccos\!\left(\frac{z}{r}\right).
\end{aligned}$$

<figure class="diagram">
<svg viewBox="0 0 560 245" width="560" height="245" role="img" aria-label="Válcové a sférické souřadnice">
<title>Válcové a sférické souřadnicové soustavy</title>
<defs>
<marker id="ax" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-muted)"/></marker>
<marker id="vp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
</defs>
<text x="135" y="22" text-anchor="middle" font-size="13" font-weight="600" fill="var(--diagram-stroke)">(a) Válcové (R, &#966;, z)</text>
<line x1="120" y1="165" x2="120" y2="38" stroke="var(--diagram-muted)" stroke-width="1.4" marker-end="url(#ax)"/>
<line x1="120" y1="165" x2="238" y2="165" stroke="var(--diagram-muted)" stroke-width="1.4" marker-end="url(#ax)"/>
<line x1="120" y1="165" x2="55" y2="215" stroke="var(--diagram-muted)" stroke-width="1.4" marker-end="url(#ax)"/>
<text x="127" y="45" font-size="12" font-style="italic" fill="var(--diagram-muted)">z</text>
<text x="242" y="169" font-size="12" font-style="italic" fill="var(--diagram-muted)">y</text>
<text x="45" y="224" font-size="12" font-style="italic" fill="var(--diagram-muted)">x</text>
<line x1="120" y1="165" x2="185" y2="195" stroke="var(--diagram-accent)" stroke-width="1.8"/>
<text x="148" y="191" font-size="12" font-style="italic" fill="var(--diagram-accent)">R</text>
<line x1="185" y1="195" x2="185" y2="92" stroke="var(--diagram-accent2)" stroke-width="1.8" stroke-dasharray="4 3"/>
<text x="193" y="142" font-size="12" font-style="italic" fill="var(--diagram-accent2)">z</text>
<line x1="120" y1="165" x2="183" y2="94" stroke="var(--diagram-stroke)" stroke-width="1.6" marker-end="url(#vp)"/>
<circle cx="185" cy="92" r="4" fill="var(--diagram-accent)"/>
<text x="193" y="88" font-size="12" fill="var(--diagram-stroke)">P(R, &#966;, z)</text>
<path d="M 102 179 A 28 20 0 0 0 144 176" fill="none" stroke="var(--diagram-accent)" stroke-width="1.4"/>
<text x="115" y="196" font-size="12" font-style="italic" fill="var(--diagram-accent)">&#966;</text>
<line x1="278" y1="20" x2="278" y2="230" stroke="var(--diagram-muted)" stroke-width="1" opacity="0.35"/>
<text x="420" y="22" text-anchor="middle" font-size="13" font-weight="600" fill="var(--diagram-stroke)">(b) Sférické (r, &#952;, &#966;)</text>
<circle cx="410" cy="145" r="72" fill="none" stroke="var(--diagram-muted)" stroke-width="1.1" opacity="0.55"/>
<ellipse cx="410" cy="145" rx="72" ry="20" fill="none" stroke="var(--diagram-muted)" stroke-width="1.1" stroke-dasharray="4 3" opacity="0.7"/>
<line x1="410" y1="145" x2="410" y2="38" stroke="var(--diagram-muted)" stroke-width="1.4" marker-end="url(#ax)"/>
<line x1="410" y1="145" x2="520" y2="145" stroke="var(--diagram-muted)" stroke-width="1.4" marker-end="url(#ax)"/>
<line x1="410" y1="145" x2="342" y2="198" stroke="var(--diagram-muted)" stroke-width="1.4" marker-end="url(#ax)"/>
<text x="417" y="45" font-size="12" font-style="italic" fill="var(--diagram-muted)">z</text>
<text x="524" y="149" font-size="12" font-style="italic" fill="var(--diagram-muted)">y</text>
<text x="331" y="206" font-size="12" font-style="italic" fill="var(--diagram-muted)">x</text>
<line x1="410" y1="145" x2="462" y2="96" stroke="var(--diagram-accent)" stroke-width="2" marker-end="url(#vp)"/>
<text x="430" y="114" font-size="12" font-style="italic" fill="var(--diagram-accent)">r</text>
<line x1="462" y1="96" x2="462" y2="160" stroke="var(--diagram-muted)" stroke-width="1.2" stroke-dasharray="3 3"/>
<line x1="410" y1="145" x2="462" y2="160" stroke="var(--diagram-muted)" stroke-width="1.2" stroke-dasharray="3 3"/>
<circle cx="462" cy="96" r="4" fill="var(--diagram-accent)"/>
<text x="470" y="92" font-size="12" fill="var(--diagram-stroke)">P(r, &#952;, &#966;)</text>
<path d="M 410 107 A 38 38 0 0 1 437 119" fill="none" stroke="var(--diagram-accent2)" stroke-width="1.5"/>
<text x="424" y="101" font-size="12" font-style="italic" fill="var(--diagram-accent2)">&#952;</text>
<path d="M 389 161 A 32 18 0 0 0 434 152" fill="none" stroke="var(--diagram-accent)" stroke-width="1.4"/>
<text x="406" y="176" font-size="12" font-style="italic" fill="var(--diagram-accent)">&#966;</text>
</svg>
<figcaption>Porovnání válcových souřadnic $(R, \varphi, z)$ a sférických souřadnic $(r, \theta, \varphi)$ ve vztahu ke kartézským osám $(x, y, z)$.</figcaption>
</figure>

## Transformace souřadnic a invariance skalárů <span class="page-ref">str. 5</span>

Při transformaci souřadnicové soustavy (pasivní pohled) **fyzikální objekt zůstává nezměněn** — měníme pouze způsob, jakým jej popisujeme (jeho souřadnice).

Uvažujme otočení kartézských os $(x, y)$ proti směru hodinových ručiček o úhel $\alpha$ kolem osy $z$ na nové osy $(x', y')$, přičemž $z' = z$. Z geometrie pravoúhlých trojúhelníků (viz obrázek) plynou pro souřadnice pevného bodu $P$ vztahy:

$$\begin{aligned}
x' &= x\cos\alpha + y\sin\alpha, \\
y' &= -x\sin\alpha + y\cos\alpha, \\
z' &= z,
\end{aligned}$$

což můžeme zapsat kompaktně v maticovém tvaru:

$$\begin{pmatrix} x' \\ y' \\ z' \end{pmatrix} = \begin{pmatrix} \cos\alpha & \sin\alpha & 0 \\ -\sin\alpha & \cos\alpha & 0 \\ 0 & 0 & 1 \end{pmatrix} \begin{pmatrix} x \\ y \\ z \end{pmatrix}.$$

<figure class="diagram">
<svg viewBox="0 0 440 245" width="440" height="245" role="img" aria-label="Rotace 2D souřadnicových os o úhel alfa">
<title>Rotace souřadnicové soustavy v rovině xy o úhel alfa</title>
<defs>
<marker id="r-orig" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/></marker>
<marker id="r-new" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
</defs>
<line x1="120" y1="205" x2="345" y2="205" stroke="var(--diagram-stroke)" stroke-width="1.8" marker-end="url(#r-orig)"/>
<line x1="120" y1="205" x2="120" y2="25" stroke="var(--diagram-stroke)" stroke-width="1.8" marker-end="url(#r-orig)"/>
<text x="352" y="210" font-size="13" font-style="italic" fill="var(--diagram-stroke)">x</text>
<text x="115" y="20" text-anchor="middle" font-size="13" font-style="italic" fill="var(--diagram-stroke)">y</text>
<line x1="120" y1="205" x2="336" y2="115" stroke="var(--diagram-accent)" stroke-width="1.8" marker-end="url(#r-new)"/>
<line x1="120" y1="205" x2="45" y2="25" stroke="var(--diagram-accent)" stroke-width="1.8" marker-end="url(#r-new)"/>
<text x="343" y="114" font-size="13" font-style="italic" fill="var(--diagram-accent)">x&#8242;</text>
<text x="35" y="22" font-size="13" font-style="italic" fill="var(--diagram-accent)">y&#8242;</text>
<path d="M 185 205 A 65 65 0 0 0 180 180" fill="none" stroke="var(--diagram-accent)" stroke-width="1.4"/>
<text x="192" y="196" font-size="12" font-style="italic" fill="var(--diagram-accent)">&#945;</text>
<path d="M 120 140 A 65 65 0 0 0 95 145" fill="none" stroke="var(--diagram-accent)" stroke-width="1.4"/>
<text x="102" y="133" font-size="12" font-style="italic" fill="var(--diagram-accent)">&#945;</text>
<line x1="238" y1="205" x2="238" y2="75" stroke="var(--diagram-muted)" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="120" y1="75" x2="238" y2="75" stroke="var(--diagram-muted)" stroke-width="1.2" stroke-dasharray="4 3"/>
<line x1="238" y1="75" x2="266.7" y2="143.9" stroke="var(--diagram-accent2)" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="238" y1="205" x2="220.5" y2="163.1" stroke="var(--diagram-accent2)" stroke-width="1.3" stroke-dasharray="4 3"/>
<circle cx="238" cy="75" r="4.5" fill="var(--diagram-accent2)"/>
<text x="247" y="72" font-size="13" font-weight="600" fill="var(--diagram-accent2)">P</text>
<text x="238" y="222" text-anchor="middle" font-size="12" font-style="italic" fill="var(--diagram-stroke)">x</text>
<text x="108" y="79" text-anchor="end" font-size="12" font-style="italic" fill="var(--diagram-stroke)">y</text>
<text x="273" y="157" font-size="11" font-style="italic" fill="var(--diagram-accent)">x&#8242;</text>
<text x="166" y="172" font-size="10.5" font-style="italic" fill="var(--diagram-accent2)">x cos&#945;</text>
<text x="246" y="169" font-size="10.5" font-style="italic" fill="var(--diagram-accent2)">y sin&#945;</text>
</svg>
<figcaption>Rotace os $(x, y)$ proti směru hodinových ručiček o úhel $\alpha$: nová souřadnice $x'$ pevného bodu $P$ je součtem projekcí $x\cos\alpha$ a $y\sin\alpha$.</figcaption>
</figure>

### Obecné lineární transformace <span class="page-ref">str. 6</span>

Obecné lineární transformace — rotace, škálování, zrcadlení, zkosení a jejich kombinace — lze vyjádřit násobením maticí $M$:

$$x'_i = \sum_{j=1}^{3} M_{ij} x_j = M_{ij} x_j$$

(vpravo opět s Einsteinovou sumační konvencí; složka $x'_i$ je tedy skalární součin $i$-tého řádku matice $M$ s vektorem $\vec{x}$). Příklady základních matic:

- **škálování:**
$$\begin{pmatrix} a & 0 & 0 \\ 0 & b & 0 \\ 0 & 0 & d \end{pmatrix}$$
- **zkosení** *(kombinované se škálováním osy $x$; pro čisté zkosení volíme $a = 1$)*:
$$\begin{pmatrix} a & b & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$$
- **zrcadlení** (vzhledem k rovině $xy$):
$$\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & -1 \end{pmatrix}$$

::: {.poznamka}
**Interaktivní ukázka (Jupyter).** Transformace souřadnic, rotace a vizualizace válcových i sférických souřadnic si můžete vyzkoušet v doprovodném notebooku [python/notebooks/02_souradnice.ipynb](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/02_souradnice.ipynb).
:::

### Invariance skalárního součinu při rotacích

Skalární veličiny se při rotaci souřadnicové soustavy netransformují. Ukažme, že také skalární součin $\vec{a}\cdot\vec{b}$ zůstává při rotaci neměnný.

Matice rotace $M$ je **ortogonální**, takže platí $M^{-1} = M^\mathrm{T}$, neboli po složkách $M^{-1}_{jk} = M_{kj}$. Z inverzní transformace $a_i = M^{-1}_{ik} a'_k$ a $b_j = M^{-1}_{jl} b'_l$ plyne:

$$\begin{aligned}
\vec{a}\cdot\vec{b} &= \delta_{ij} a_i b_j = \delta_{ij} M^{-1}_{ik} a'_k M^{-1}_{jl} b'_l \\
&= M^{-1}_{jk} M^{-1}_{jl} a'_k b'_l \\
&= \underbrace{M_{kj} M^{-1}_{jl}}_{\delta_{kl}} a'_k b'_l = \delta_{kl} a'_k b'_l = a'_k b'_k = \vec{a}'\cdot\vec{b}'.
\end{aligned}$$

Skalární součin tedy skutečně nezávisí na natočení souřadnicových os.

## Pohyb hmotného bodu — úvodní poznámka <span class="page-ref">str. 6</span>

**Hmotný bod** je idealizace reálného tělesa bez rozměrů a vnitřní struktury, které je charakterizováno pouze svou hmotností.

Za předpokladu, že na těleso nepůsobí žádné síly (nebo známe síly, které na něj působí), se ptáme: *co potřebujeme vědět pro plné určení jeho dalšího pohybu?*

Představme si **fotografii** letícího míče zachycenou v jediném okamžiku. Ze samotného snímku sice přečteme jeho okamžitou polohu, avšak nevíme, zda míč letí vzhůru, dopadá, nebo se pohybuje šikmo vpřed. Pro plné určení pohybu **samotná poloha nestačí** — musíme znát také jeho **rychlost $\vec{v}$ v daném okamžiku**.
