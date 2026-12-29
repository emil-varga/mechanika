# Mechanika tekutin

<span class="page-ref">str. 53 (1)</span>

## Hydrostatika — rovnováha

Pro jednoduché tekutiny v klidu je smykový modul nulový ($G = 0$), takže nevznikají žádná smyková napětí. *(Neplatí to pro některé složitější, například viskoelastické tekutiny.)* Tenzor napětí má proto izotropní tvar určený skalárním **tlakem** $p$:

$$\sigma_{ij} = -p\,\delta_{ij}$$

Dosazením do podmínky rovnováhy kontinua $\sum_k \frac{\partial \sigma_{ik}}{\partial x_k} + G_i = 0$ dostáváme základní rovnici hydrostatiky:

$$\vec{G} = \nabla p$$

Je-li objemová síla dána silovým polem o intenzitě $\vec{I}$ (tedy $\vec{G} = \rho\vec{I}$), můžeme psát:

$$\frac{1}{\rho}\nabla p = \vec{I}$$

### Nestlačitelná kapalina a ideální plyn

- **Nestlačitelná kapalina:** má konstantní hustotu $\rho(\vec{r}) = \mathrm{konst.}$ (a typicky $p \ge 0$). Změna objemu elementárního kvádru je:
  $$V = abc = a_0(1+\varepsilon_{xx})\,b_0(1+\varepsilon_{yy})\,c_0(1+\varepsilon_{zz}) \approx a_0 b_0 c_0 + a_0 b_0 c_0\,\varepsilon_I$$
  Podmínka stálého objemu tedy vyžaduje:
  $$\varepsilon_I = \mathrm{Tr}\,\varepsilon_{ij} = 0$$
- **Ideální plyn:** řídí se stavovou rovnicí:
  $$pV = \frac{m}{M}RT \qquad \Longleftrightarrow \qquad p = \rho\,\frac{RT}{M}$$

### Pascalův zákon

Pokud nepůsobí objemové síly ($\vec{G} = 0$), dává rovnice rovnováhy $\nabla p = 0$, tedy $p = \mathrm{konst.}$ v celém objemu tekutiny. Přidá-li se z okrajových podmínek dodatečný tlak $p_0$ (např. stlačením pístu v hrdle nádoby), musí platit $\nabla p_0 = 0$:

::: {.veta}
**Pascalův zákon.** Změna tlaku vyvolaná vnější silou v jednom bodě nestlačitelné kapaliny v klidu se přenese se stejnou velikostí do všech bodů kapaliny.
:::

---

<span class="page-ref">str. 53 (2)</span>

::: {.priklad}
**Hydraulický lis.**

Dvě propojené nádoby s písty o obsazích $S_1$ a $S_2$ ($S_2 \gg S_1$). Z Pascalova zákona plyne rovnost tlaků pod písty:
$$\frac{F_1}{S_1} = \frac{F_2}{S_2} \implies F_2 = F_1\,\frac{S_2}{S_1} \gg F_1$$
Z nestlačitelnosti kapaliny vyplývá rovnost vytlačených objemů:
$$\Delta x_1 S_1 = \Delta x_2 S_2 \implies \Delta x_2 = \Delta x_1\,\frac{S_1}{S_2}$$
Vykonaná práce se přitom přesně zachovává:
$$W_2 = F_2\,\Delta x_2 = F_2\,\frac{S_1}{S_2}\,\Delta x_1 = F_1\,\Delta x_1 = W_1$$
:::

### Rovnovážná stratifikace

1. **Nestlačitelná kapalina** ($T, \rho = \mathrm{konst.}$) v tíhovém poli $\vec{G} = \rho\vec{g}$:
   $$\nabla p = \rho\vec{g} \implies \frac{\mathrm{d}p}{\mathrm{d}z} = -\rho g$$
   Integrací dostáváme hydrostatický tlak:
   $$p = p_0' - \rho g z = p_0 + \rho g h$$
   kde $z$ je výška měřená ode dna a $h$ hloubka pod hladinou. Tím se vysvětluje například rozšířený **tvar přehrady** směrem ke dnu, kde musí odolat většímu tlaku.

2. **Ideální plyn** v izotermické atmosféře ($T = \mathrm{konst.}$):
   Dosazením hustoty ze stavové rovnice $\rho = \frac{M}{RT}p$ do $\frac{\mathrm{d}p}{\mathrm{d}z} = -\rho g$ dostaneme:
   $$\frac{\mathrm{d}p}{\mathrm{d}z} = -p\,\frac{Mg}{RT} \implies p(z) = p_0\,\mathrm{e}^{-\frac{Mg}{RT}z}$$
   (barometrická formule, kde $p(z=0) = p_0$).

### Vztlaková síla a Archimédův zákon

Na těleso o objemu $V$ ponořené v kapalině působí objemová tíhová síla tělesa a plošná tlaková síla okolní kapaliny:

$$\vec{F} = \int_V \vec{G}\,\mathrm{d}V + \int_{\partial V} \hat{\sigma}\,\mathrm{d}\vec{S}$$

Ve složkách:

$$F_i = \int_V \rho_T\,g_i\,\mathrm{d}V + \int_{\partial V} (-p)\,n_i\,\mathrm{d}S$$

Dosazením hydrostatického tlaku $p = p_0 - \rho g z$ do plošného integrálu dostaneme:

$$-p_0 \int_{\partial V} n_i\,\mathrm{d}S + \rho g \int_{\partial V} z\,n_i\,\mathrm{d}S$$

První integrál je nulový, protože příspěvky normál $\vec{n}$ na opačných stěnách se vzájemně odečtou. Pro malý svislý hranol o podstavě $\mathrm{d}S$ a výšce $h$ (se spodní podstavou v $z = -h$ a horní v $z = 0$) dává druhý integrál:

$$0\cdot(-\mathrm{d}S) + \rho g h\,\mathrm{d}S = \rho g\,\mathrm{d}V$$

Libovolné těleso lze rozdělit na takové svislé hranolky, takže po sečtení dostáváme výslednou svislou sílu:

::: {.veta}
**Archimédův zákon.** Na těleso o hmotnosti $m$ a objemu $V$ ponořené v kapalině o hustotě $\rho$ působí celková svislá síla:
$$F_z = -mg + \rho g V$$
Těleso je nadlehčováno vztlakovou silou rovnou tíze kapaliny jím vytlačené.
:::

::: {.priklad}
**Měření hustoty (hydrostatické vážení).**

1. Zvážení tělesa na vzduchu (bez ponoření): $m_1 g = \rho_T V g$.
2. Zvážení tělesa ponořeného ve vodě: $m_2 g = (\rho_T - \rho_{\text{voda}}) V g$.

Podělením obou rovnic získáme $\frac{m_2}{m_1} = 1 - \frac{\rho_{\text{voda}}}{\rho_T}$, a tedy hledanou hustotu tělesa:
$$\rho_T = \rho_{\text{voda}}\,\frac{m_1}{m_1 - m_2}$$
:::

---

<span class="page-ref">str. 54</span>

### Nerovnovážná stratifikace — Rayleighova-Bénardova konvekce

Pokud hustota závisí na teplotě $\rho = \rho(T)$ a vrstva tekutiny v tíhovém poli $\vec{g}$ je zespodu ohřívána ($+\Delta T$) a shora chlazena (*studený konec*), je teplejší spodní tekutina řidší a stoupá vzhůru. Vznikají uspořádané **konvektivní buňky**. Tento mechanismus je zásadní například pro **vznik počasí** v atmosféře.

### Rotující nádoba

Uvažujme válcovou nádobu s kapalinou, která rovnoměrně rotuje úhlovou rychlostí $\vec{\omega}$ kolem svislé osy $z$. V rotující vztažné soustavě působí na kapalinu kromě tíhové síly i odstředivá síla:

$$\vec{G} = \rho\vec{g} - \rho\vec{\omega} \times (\vec{\omega} \times \vec{r}) = \rho\vec{g} + \rho\omega^2\vec{r}_\perp$$

Rovnice hydrostatické rovnováhy $\nabla p = \rho\vec{g} + \rho\omega^2\vec{r}_\perp$ má složky:

$$\frac{\partial p}{\partial x} = \rho\omega^2 x, \qquad \frac{\partial p}{\partial y} = \rho\omega^2 y \implies \frac{\partial p}{\partial r} = \rho\omega^2 r, \qquad \frac{\partial p}{\partial z} = -\rho g$$

Integrací dostaneme tlakové pole:

$$p(\vec{r}) = p_0 - \rho g z + \frac{1}{2}\rho\omega^2 r^2$$

Volná hladina je plochou konstantního okolního tlaku $p(\vec{r}) = \hat{p}$, má tedy tvar rotačního paraboloidu. Prohloubení menisku $H$ mezi osou ($r = 0$) a stěnou válce ($r = R$) určuje podmínka:

$$\rho g H = \frac{1}{2}\rho\omega^2 R^2 \implies H = \frac{\omega^2 R^2}{2g}$$

*(Pozn.: v rukopise na str. 54 vypadl při posledním přepisu faktor $\frac{1}{2}$ ze jmenovatele.)*

<figure class="diagram">
<svg viewBox="0 0 600 220" width="600" height="220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rotující nádoba s parabolickou hladinou">
<defs>
<marker id="arr-rot" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
<marker id="arr-dim" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/></marker>
</defs>
<g transform="translate(150,15)">
<!-- Liquid fill -->
<path d="M 60,72 Q 150,172 240,72 L 240,175 L 60,175 Z" fill="var(--diagram-accent)" fill-opacity="0.16" stroke="none"/>
<!-- Vessel walls -->
<polyline points="60,40 60,175 240,175 240,40" fill="none" stroke="var(--diagram-stroke)" stroke-width="2.2"/>
<!-- Parabolic surface -->
<path d="M 60,72 Q 150,172 240,72" fill="none" stroke="var(--diagram-accent)" stroke-width="2.2"/>
<!-- Axis of rotation -->
<line x1="150" y1="185" x2="150" y2="12" stroke="var(--diagram-muted)" stroke-width="1.3" stroke-dasharray="5 3" marker-end="url(#arr-rot)"/>
<text x="157" y="18" font-size="12" font-style="italic" fill="var(--diagram-muted)">z</text>
<!-- Omega curved arrow -->
<path d="M 132,32 A 22,8 0 1,1 168,32" fill="none" stroke="var(--diagram-accent)" stroke-width="1.6" marker-end="url(#arr-rot)"/>
<text x="176" y="34" font-size="12" font-weight="600" fill="var(--diagram-accent)">ω⃗</text>
<!-- Top edge level dashed line -->
<line x1="60" y1="72" x2="240" y2="72" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4 3"/>
<!-- Meniscus depth H -->
<line x1="258" y1="72" x2="258" y2="122" stroke="var(--diagram-accent2)" stroke-width="1.4" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
<line x1="150" y1="122" x2="262" y2="122" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<text x="266" y="102" font-size="12" font-weight="600" fill="var(--diagram-accent2)">H = ω²R²/(2g)</text>
<!-- Radius R -->
<line x1="150" y1="54" x2="240" y2="54" stroke="var(--diagram-accent3)" stroke-width="1.4" marker-start="url(#arr-dim)" marker-end="url(#arr-dim)"/>
<text x="195" y="48" text-anchor="middle" font-size="12" font-weight="600" fill="var(--diagram-accent3)">R</text>
<!-- Pressure label -->
<text x="115" y="100" font-size="11" fill="currentColor">p = p̂</text>
<text x="150" y="138" text-anchor="middle" font-size="10.5" fill="var(--diagram-muted)">r = 0</text>
</g>
</svg>
<figcaption>Parabolický tvar hladiny kapaliny v nádobě rotující úhlovou rychlostí $\vec{\omega}$. Prohloubení menisku mezi středem ($r = 0$) a stěnou ($r = R$) je $H = \frac{\omega^2 R^2}{2g}$.</figcaption>
</figure>

## Hydrodynamika

Pohyb tekutiny lze popisovat dvěma způsoby:

1. **Lagrangeův popis** — sledujeme jednotlivou částici kapaliny, jejíž poloha v čase $t$ je $\vec{X}(\vec{x}_0, t)$, kde $\vec{x}_0$ je počáteční poloha v čase $t_0$. Vektor posunutí je $\vec{u} = \vec{X} - \vec{x}_0$. Pohybová rovnice ideální kapaliny (bez tření) má tvar:
   $$\rho\,\frac{\partial^2 \vec{X}}{\partial t^2} = -\nabla_X p + \vec{G}(\vec{X})$$
   Zavedeme-li rychlostní pole $\vec{v}(\vec{X}(\vec{x}_0, t), t) = \frac{\partial \vec{X}}{\partial t}$, dostaneme pomocí řetízkového pravidla zrychlení částice — tzv. **materiálovou derivaci**:
   $$\frac{\mathrm{D}\vec{v}}{\mathrm{D}t} = \frac{\partial^2 \vec{X}}{\partial t^2} = \frac{\partial \vec{v}}{\partial t} + (\vec{v}\cdot\nabla)\vec{v}$$
   kde konvektivní člen má ve složkách tvar $[(\vec{v}\cdot\nabla)\vec{v}]_i = \frac{\partial v_i}{\partial x_1}v_1 + \frac{\partial v_i}{\partial x_2}v_2 + \frac{\partial v_i}{\partial x_3}v_3$.

---

<span class="page-ref">str. 55</span>

2. **Eulerův popis** — popisujeme pohyb pomocí rychlostního pole $\vec{v}(\vec{x}, t)$ v pevných bodech prostoru.

::: {.veta}
**Eulerova rovnice proudění ideální kapaliny (bez tření).** S označením $\vec{G} = \rho\vec{I}$ platí:
$$\frac{\partial \vec{v}}{\partial t} + (\vec{v}\cdot\nabla)\vec{v} = -\frac{1}{\rho}\nabla p + \vec{I}$$
:::

Eulerova rovnice představuje 3 skalární rovnice ($i = 1, 2, 3$) pro 4 neznámé funkce ($v_1, v_2, v_3, p$). K uzavření soustavy je proto třeba doplnit **rovnici kontinuity** (vyjadřující zachování hmotnosti) a okrajovou podmínku neprostupnosti pevné stěny $\vec{v}\cdot\vec{n} = 0$.

### Rovnice kontinuity

Uvažujme pevnou elementární krychli o hranách $\mathrm{d}x, \mathrm{d}y, \mathrm{d}z$. Pro nestlačitelnou kapalinu musí být celkový objem kapaliny vtékající do krychle za jednotku času roven nule:

$$\begin{aligned}
v_x(0)\,\mathrm{d}y\,\mathrm{d}z &- v_x(\mathrm{d}x,0,0)\,\mathrm{d}y\,\mathrm{d}z \\
+ v_y(0)\,\mathrm{d}x\,\mathrm{d}z &- v_y(0,\mathrm{d}y,0)\,\mathrm{d}x\,\mathrm{d}z \\
+ v_z(0)\,\mathrm{d}x\,\mathrm{d}y &- v_z(0,0,\mathrm{d}z)\,\mathrm{d}x\,\mathrm{d}y = 0
\end{aligned}$$

Odtud v limitě:

$$-\mathrm{d}V \sum_k \frac{\partial v_k}{\partial x_k} = 0 \qquad \Longrightarrow \qquad \nabla\cdot\vec{v} = 0$$

Pro proudovou trubici nestlačitelné kapaliny to znamená zachování objemového průtoku: $v_1 S_1 = v_2 S_2$.

Pro **stlačitelnou tekutinu** má rovnice kontinuity obecný tvar:

$$\frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\vec{v}) = 0$$

*(v rukopise zapsáno pro prostorově konstantní hustotu jako $\frac{\partial\rho}{\partial t} + \rho\nabla\cdot\vec{v} = 0$)*, doplněný stavovou rovnicí $\rho = \rho(p)$.

### Proudnice, vírové a potenciálové proudění

- **Proudnice (streamlines)** — křivky $\vec{s}(l)$ všude tečné k okamžitému rychlostnímu poli:
  $$\frac{\mathrm{d}\vec{s}}{\mathrm{d}l} \parallel \vec{v}(\vec{s})$$
  Pro **stacionární proudění** ($\frac{\partial\vec{v}}{\partial t} = 0$) splývají proudnice s trajektoriemi Lagrangeovských částic.
- **Vírové proudění:** $\nabla \times \vec{v} \ne 0$ (tj. $\varepsilon_{ijk}\partial_j v_k \ne 0$).
- **Potenciálové (nevírové) proudění:** $\nabla \times \vec{v} = 0 \iff \vec{v} = \nabla\phi$.

### Odvození Bernoulliho rovnice (ZZEE pro ideální kapalinu)

Vyjdeme z Eulerovy rovnice ve složkách pro stacionární proudění ($\partial_t v_i = 0$):

$$(v_k\partial_k) v_i + \frac{1}{\rho}\partial_i p - I_i = 0$$

Zaveďme jednotkový tečný vektor podél proudnice $n_i = \frac{v_i}{v}$ ($n_i \parallel v_i$) a rovnici integrujme podél proudnice od bodu $a$ do bodu $b$:

$$\int_a^b \left[(v_k\partial_k) v_i\,\frac{v_i}{v} + \frac{1}{\rho}(\partial_i p)\,n_i - I_i n_i\right]\mathrm{d}l = 0$$

Předpokládáme-li potenciálové silové pole $\vec{I} = -\nabla\Phi$, je integrál z posledního členu roven $\Phi(b) - \Phi(a)$.

---

<span class="page-ref">str. 56</span>

První člen upravíme pomocí derivace součinu:

$$\frac{1}{v}\,v_k v_i\,\partial_k v_i = \frac{1}{v}\,v_k\,\partial_k\!\left(\frac{1}{2}v_i v_i\right) = \partial_k\!\left(\frac{1}{2}v^2\right)\frac{v_k}{v} = \partial_k\!\left(\frac{1}{2}v^2\right) n_k$$

Celý integrál tak přechází na tvar:

$$\int_a^b \left[\nabla\!\left(\frac{1}{2}v^2\right) + \frac{1}{\rho}\nabla p + \nabla\Phi\right]\cdot\vec{n}\,\mathrm{d}l = 0$$

Jelikož to platí pro libovolné body $a, b$ na dané proudnici, dostáváme pro nestlačitelnou tekutinu ($\rho = \mathrm{konst.}$):

::: {.veta}
**Bernoulliho rovnice.** Pro stacionární proudění ideální nestlačitelné tekutiny v potenciálovém poli platí **na dané proudnici**:
$$\frac{1}{2}\rho v^2 + p + \rho\Phi = \mathrm{konst.}$$
V tíhovém poli ($\Phi = gz$):
$$\frac{1}{2}\rho v^2 + p + \rho g z = \mathrm{konst.}$$
*(Pozn.: aproximace $\rho = \mathrm{konst.}$ dobře funguje i pro plyny při malém Machově čísle.)*
:::

Při průtoku vodorovnou trubicí, která se zužuje z průřezu $S_1$ na $S_2$ ($S_2 < S_1$), platí z rovnice kontinuity $v_2 = v_1\frac{S_1}{S_2} > v_1$ a z Bernoulliho rovnice:

$$p_2 = p_1 - \frac{1}{2}\rho(v_2^2 - v_1^2) = p_1 - \frac{1}{2}\rho v_1^2\left(\frac{S_1^2}{S_2^2} - 1\right) < p_1$$

V užším místě tedy rychlost roste a tlak klesá.

<figure class="diagram">
<svg viewBox="0 0 640 220" width="640" height="220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Venturiho trubice s piezometrickými trubičkami">
<defs>
<marker id="arr-flow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
<marker id="arr-dp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/></marker>
</defs>
<!-- Tube fluid interior -->
<path d="M 40,120 L 200,120 Q 250,120 275,138 L 365,138 Q 390,120 440,120 L 600,120 L 600,192 L 440,192 Q 390,192 365,174 L 275,174 Q 250,192 200,192 L 40,192 Z" fill="var(--diagram-accent)" fill-opacity="0.12" stroke="none"/>
<!-- Top wall with piezometer openings -->
<path d="M 40,120 L 122,120 M 142,120 L 200,120 Q 250,120 275,138 L 312,138 M 332,138 L 365,138 Q 390,120 440,120 L 600,120" fill="none" stroke="var(--diagram-stroke)" stroke-width="2.2"/>
<!-- Bottom wall -->
<path d="M 40,192 L 200,192 Q 250,192 275,174 L 365,174 Q 390,192 440,192 L 600,192" fill="none" stroke="var(--diagram-stroke)" stroke-width="2.2"/>
<!-- Piezometer 1 (wide) -->
<rect x="122" y="42" width="20" height="78" fill="var(--diagram-accent)" fill-opacity="0.22" stroke="none"/>
<line x1="122" y1="22" x2="122" y2="120" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<line x1="142" y1="22" x2="142" y2="120" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<line x1="122" y1="42" x2="142" y2="42" stroke="var(--diagram-accent)" stroke-width="2"/>
<text x="115" y="46" text-anchor="end" font-size="11.5" font-weight="600" fill="var(--diagram-accent)">p₁</text>
<!-- Piezometer 2 (narrow) -->
<rect x="312" y="84" width="20" height="54" fill="var(--diagram-accent)" fill-opacity="0.22" stroke="none"/>
<line x1="312" y1="22" x2="312" y2="138" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<line x1="332" y1="22" x2="332" y2="138" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<line x1="312" y1="84" x2="332" y2="84" stroke="var(--diagram-accent)" stroke-width="2"/>
<text x="340" y="88" font-size="11.5" font-weight="600" fill="var(--diagram-accent)">p₂</text>
<!-- Delta p bracket -->
<line x1="142" y1="42" x2="292" y2="42" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="286" y1="84" x2="312" y2="84" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="288" y1="44" x2="288" y2="82" stroke="var(--diagram-accent2)" stroke-width="1.6" marker-start="url(#arr-dp)" marker-end="url(#arr-dp)"/>
<text x="278" y="67" text-anchor="end" font-size="12" font-weight="600" fill="var(--diagram-accent2)">Δp</text>
<!-- Streamlines -->
<path d="M 55,140 L 200,140 Q 250,140 275,149 L 365,149 Q 390,140 440,140 L 585,140" fill="none" stroke="var(--diagram-accent)" stroke-width="1.2" stroke-opacity="0.65"/>
<path d="M 55,172 L 200,172 Q 250,172 275,163 L 365,163 Q 390,172 440,172 L 585,172" fill="none" stroke="var(--diagram-accent)" stroke-width="1.2" stroke-opacity="0.65"/>
<!-- Velocity arrows -->
<line x1="80" y1="156" x2="128" y2="156" stroke="var(--diagram-accent)" stroke-width="2" marker-end="url(#arr-flow)"/>
<text x="104" y="150" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--diagram-accent)">v₁</text>
<line x1="282" y1="156" x2="360" y2="156" stroke="var(--diagram-accent)" stroke-width="2.2" marker-end="url(#arr-flow)"/>
<text x="321" y="152" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--diagram-accent)">v₂ &gt; v₁</text>
<line x1="490" y1="156" x2="538" y2="156" stroke="var(--diagram-accent)" stroke-width="2" marker-end="url(#arr-flow)"/>
<!-- Cross-section labels -->
<text x="132" y="210" text-anchor="middle" font-size="11.5" fill="currentColor">průřez S₁ (p₁ &gt; p₂)</text>
<text x="322" y="210" text-anchor="middle" font-size="11.5" fill="currentColor">průřez S₂</text>
</svg>
<figcaption>Venturiho trubice: v zúženém místě o průřezu $S_2 &lt; S_1$ se proudění urychlí ($v_2 &gt; v_1$) a statický tlak poklesne o $\Delta p = p_1 - p_2$.</figcaption>
</figure>

### Aplikace Bernoulliho rovnice

::: {.priklad}
**1. Venturiho trubice (měření rychlosti proudění v potrubí).**

Z rozdílu tlaků $\Delta p = p_1 - p_2$ mezi širším ($S_1$) a užším ($S_2$) místem trubice:
$$\frac{1}{2}\rho v_1^2 + \Delta p = \frac{1}{2}\rho v_2^2 = \frac{1}{2}\rho v_1^2\,\frac{S_1^2}{S_2^2} \implies \frac{1}{2}\rho v_1^2\left(\frac{S_1^2}{S_2^2} - 1\right) = \Delta p$$
$$v_1 = \sqrt{\frac{2\Delta p}{\rho\left(\dfrac{S_1^2}{S_2^2} - 1\right)}}$$
:::

::: {.priklad}
**2. Pitotova trubice (měření rychlosti letadla za letu).**

Boční otvory měří statický tlak $p_0$ proudícího vzduchu, zatímco přední otvor směřující proti proudu vytváří **stagnační bod** ($v = 0$) s tlakem $p_s$:
$$p_s = \frac{1}{2}\rho v^2 + p_0 \implies v = \sqrt{\frac{2(p_s - p_0)}{\rho}}$$
:::

**3. Aerodynamický vztlak a kavitace:**

- *Aerodynamický vztlak (lift):* na křídle profilu proudí vzduch nad horní plochou rychleji než pod dolní ($v_H > v_D$), což podle jednoduchého argumentu z Bernoulliho rovnice vytváří přetlak zespodu a vztlakovou sílu. *(Pozn.: přesnější popis vyžaduje pojem cirkulace, viz Kuttův-Joukowského teorém na str. 59.)*
- *Kavitace:* při silném lokálním poklesu tlaku (např. za lodní vrtulí nebo v prudkém zúžení potrubí) se tvoří bubliny páry. *(V čisté vodě bez nukleačních center může voda ve skutečnosti snést i tah, tj. $p < 0$, což využívá transport vody ve stromech.)*

---

<span class="page-ref">str. 57</span>

## Reálné (viskózní) tekutiny

Reálné kapaliny vykazují vnitřní tření — bez působení vnějších sil se proudění postupně zastaví. Na pevných stěnách platí okrajová podmínka **bez skluzu** (*no-slip*): rychlost kapaliny bezprostředně u stěny je rovna rychlosti stěny (u nepohyblivé stěny $\vec{v} = 0$).

Pro **newtonovské kapaliny** je tenzor napětí lineární funkcí tenzoru rychlosti deformace:

$$\sigma_{ij} = -p\,\delta_{ij} + \eta\left(\frac{\partial v_i}{\partial x_j} + \frac{\partial v_j}{\partial x_i}\right)$$

kde $\eta$ je **dynamická viskozita** (jednotka $\mathrm{Pa\cdot s}$).

Dosazením do pohybové rovnice $\rho\,\frac{\mathrm{D}v_i}{\mathrm{D}t} = \sum_j \frac{\partial \sigma_{ij}}{\partial x_j}$ dostáváme pro nestlačitelnou kapalinu ($\nabla\cdot\vec{v} = 0$):

::: {.veta}
**Navierova-Stokesova rovnice** (pro nestlačitelnou newtonovskou tekutinu):
$$\frac{\partial \vec{v}}{\partial t} + (\vec{v}\cdot\nabla)\vec{v} = -\frac{1}{\rho}\nabla p + \nu\nabla^2\vec{v}$$
kde $\nu = \dfrac{\eta}{\rho}$ je **kinematická viskozita** (jednotka $\mathrm{m^2/s}$) a $\nabla^2\vec{v} = (\partial_x^2 + \partial_y^2 + \partial_z^2)\vec{v}$.
:::

Typické hodnoty viskozity (a jednotka stokes: $1\ \mathrm{St} = 100\ \mathrm{mm^2/s}$, $1\ \mathrm{cSt} = 10^{-6}\ \mathrm{m^2/s}$):

- **Voda:** $\eta \approx 10^{-3}\ \mathrm{Pa\cdot s}$, $\nu \approx 10^{-6}\ \mathrm{m^2/s} = 1\ \mathrm{cSt}$.
- **Med:** $\eta \approx 2\text{–}10\ \mathrm{Pa\cdot s}$, $\nu \approx 10^{-2}\ \mathrm{m^2/s}$.

### Reologie — smykové napětí a nenewtonovské kapaliny

Pro jednoduchý smykový tok newtonovské kapaliny platí:

$$\tau = \eta\,\frac{\mathrm{d}v_x}{\mathrm{d}y}$$

U **nenewtonovských kapalin** není závislost $\tau$ na rychlostním spádu $\frac{\mathrm{d}v}{\mathrm{d}y}$ lineární přímkou z počátku:

- **dilatantní kapaliny** (např. suspenze škrobu) — při větším smyku zdánlivá viskozita roste (látka tuhne),
- **pseudoplastické kapaliny** (např. barva) — při větším smyku řídnou,
- **Binghamovy látky** (např. vaječný bílek, majonéza) — potřebují nenulové mezní smykové napětí $\tau_0$, aby vůbec začaly téci.

::: {.priklad}
**Rotační viskozimetr.**

Kapalina vyplňuje válcovou mezeru mezi vnitřním pevným válcem o poloměru $R_0$ a výšce $l$ a vnějším válcem o poloměru $R$, který rotuje úhlovou rychlostí $\Omega$. Rychlostní pole má pouze tečnou složku $\vec{v} = v_\theta(r)\,\vec{e}_\theta$ (tj. $\vec{v} = \Omega(r)(-y, x, 0)$). Z rovnice $\nabla^2\vec{v} = 0$ plyne obecné řešení:
$$v_\theta(r) = A r + \frac{B}{r}$$
Pro úzkou mezeru ($R - R_0 \ll R_0$) lze profil aproximovat lineárně:
$$v(r) \approx \Omega R\,\frac{r - R_0}{R - R_0}$$
Tečné napětí je potom $\tau = \eta\frac{\mathrm{d}v}{\mathrm{d}r} \approx \eta\,\frac{\Omega R}{R - R_0}$ a moment sil působící na vnitřní válec výšky $l$ (který měříme):
$$M = F R_0 = \tau\cdot 2\pi R_0 l \cdot R_0 = \eta\Omega\,\frac{2\pi l R_0^2 R}{R - R_0}$$
*(Pozn.: v rukopise na str. 57 je výška válce $l$ ve výsledném řádku vynechána.)*
:::

---

<span class="page-ref">str. 58</span>

### Hagenův-Poiseuillův vztah (průtok kruhovou trubicí)

Uvažujme stacionární laminární proudění ($\partial_t\vec{v} = 0$) v přímé kruhové trubici poloměru $R$ orientované podél osy $y$, hnané konstantním tlakovým gradientem $\nabla p \equiv \frac{\partial p}{\partial y} = \mathrm{konst.}$ Hledáme řešení ve tvaru $\vec{v} = (0, v_y(r), 0)$.

V Navierově-Stokesově rovnici vymizí jak lokální derivace $\frac{\partial\vec{v}}{\partial t} = 0$, tak konvektivní člen $(v_x\partial_x + v_y\partial_y + v_z\partial_z)\vec{v} = 0$ (protože $v_x = v_z = 0$ a $v_y$ nezávisí na $y$). Zbývá:

$$\nu(\partial_x^2 + \partial_z^2) v_y = \frac{1}{\rho}\,\frac{\partial p}{\partial y}$$

*(Pro porovnání: u proudění mezi dvěma rovnoběžnými deskami závisí $v$ pouze na jedné souřadnici, takže $\frac{\mathrm{d}^2 v}{\mathrm{d}x^2} = \frac{1}{\eta}\nabla p \implies v(x) = \frac{1}{2\eta}\nabla p\,x^2 + ax + b$.)*

Válcová symetrie vede v polárních souřadnicích průřezu na rovnici:

$$\nu\,\frac{1}{r}\frac{\mathrm{d}}{\mathrm{d}r}\!\left(r\frac{\mathrm{d}v_y}{\mathrm{d}r}\right) = \frac{1}{\rho}\nabla p$$

První integrace dává:

$$r\frac{\mathrm{d}v}{\mathrm{d}r} = \frac{\nabla p}{2\rho\nu}\,r^2 + C$$

Z konečnosti rychlostního gradientu na ose trubice ($r = 0$) plyne $C = 0$, tedy $\frac{\mathrm{d}v}{\mathrm{d}r} = \frac{\nabla p}{2\rho\nu}r$. Druhou integrací s okrajovou podmínkou bez skluzu $v(R) = 0$ získáme **parabolický rychlostní profil**:

$$v(r) = \frac{\nabla p}{4\rho\nu}(r^2 - R^2) = \frac{\nabla p}{4\eta}(r^2 - R^2)$$

*(Stejný výsledek dostaneme z rovnováhy sil na válci kapaliny o poloměru $r$ a délce $l$: $\pi r^2\Delta p = 2\pi r l \tau$, kde $\tau = -\eta\frac{\mathrm{d}v}{\mathrm{d}r}$.)*

**Objemový průtok** $Q$ spočítáme integrací přes průřez trubice:

$$Q = \int_0^R v(r)\,2\pi r\,\mathrm{d}r = \frac{\nabla p}{4\eta}\left(\frac{1}{4}R^4 - \frac{1}{2}R^4\right)2\pi = -\frac{\pi\nabla p\,R^4}{8\eta}$$

Pro trubici délky $l$ s tlakovým spádem $\Delta p$ (tj. $\nabla p = -\frac{\Delta p}{l}$) tak dostáváme:

::: {.veta}
**Hagenův-Poiseuillův zákon.**
$$Q = \frac{\pi\,\Delta p\,R^4}{8 l \eta}$$
Povšimněme si mimořádně **silné závislosti průtoku na poloměru trubice** ($Q \propto R^4$).
:::

<figure class="diagram">
<svg viewBox="0 0 640 220" width="640" height="220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Hagenův-Poiseuillův parabolický rychlostní profil a reologické křivky">
<defs>
<marker id="arr-hp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
<marker id="arr-ax" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="currentColor"/></marker>
</defs>
<!-- Left: Parabolic Poiseuille profile -->
<g transform="translate(20,14)">
<text x="145" y="14" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Hagenův-Poiseuillův profil</text>
<!-- Pipe walls -->
<rect x="25" y="42" width="245" height="128" fill="var(--diagram-accent)" fill-opacity="0.06" stroke="none"/>
<line x1="25" y1="42" x2="270" y2="42" stroke="var(--diagram-stroke)" stroke-width="2.4"/>
<line x1="25" y1="170" x2="270" y2="170" stroke="var(--diagram-stroke)" stroke-width="2.4"/>
<!-- Hatching above/below walls -->
<line x1="35" y1="42" x2="45" y2="33" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="75" y1="42" x2="85" y2="33" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="115" y1="42" x2="125" y2="33" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="155" y1="42" x2="165" y2="33" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="195" y1="42" x2="205" y2="33" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="235" y1="42" x2="245" y2="33" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="35" y1="170" x2="45" y2="179" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="75" y1="170" x2="85" y2="179" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="115" y1="170" x2="125" y2="179" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="155" y1="170" x2="165" y2="179" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="195" y1="170" x2="205" y2="179" stroke="var(--diagram-muted)" stroke-width="1"/>
<line x1="235" y1="170" x2="245" y2="179" stroke="var(--diagram-muted)" stroke-width="1"/>
<!-- Center axis -->
<line x1="25" y1="106" x2="270" y2="106" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4 3"/>
<!-- Reference line -->
<line x1="95" y1="42" x2="95" y2="170" stroke="var(--diagram-muted)" stroke-width="1"/>
<!-- Parabola -->
<path d="M 95,42 Q 305,106 95,170" fill="var(--diagram-accent)" fill-opacity="0.14" stroke="var(--diagram-accent)" stroke-width="2.2"/>
<!-- Velocity arrows inside parabola -->
<line x1="95" y1="106" x2="196" y2="106" stroke="var(--diagram-accent)" stroke-width="2" marker-end="url(#arr-hp)"/>
<line x1="95" y1="84" x2="182" y2="84" stroke="var(--diagram-accent)" stroke-width="1.6" marker-end="url(#arr-hp)"/>
<line x1="95" y1="128" x2="182" y2="128" stroke="var(--diagram-accent)" stroke-width="1.6" marker-end="url(#arr-hp)"/>
<line x1="95" y1="62" x2="146" y2="62" stroke="var(--diagram-accent)" stroke-width="1.4" marker-end="url(#arr-hp)"/>
<line x1="95" y1="150" x2="146" y2="150" stroke="var(--diagram-accent)" stroke-width="1.4" marker-end="url(#arr-hp)"/>
<!-- Radius & labels -->
<text x="58" y="101" text-anchor="middle" font-size="11" fill="var(--diagram-accent2)">−∇p</text>
<line x1="40" y1="106" x2="72" y2="106" stroke="var(--diagram-accent2)" stroke-width="1.6" marker-end="url(#arr-hp)"/>
<text x="208" y="101" font-size="11" font-weight="600" fill="var(--diagram-accent)">vₘₐₓ</text>
<text x="165" y="196" text-anchor="middle" font-size="10.5" fill="var(--diagram-muted)">bez skluzu: v(±R) = 0, profil v(r) ∝ R² − r²</text>
</g>
<!-- Right: Rheology curves -->
<g transform="translate(345,14)">
<text x="135" y="14" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Reologické chování tekutin</text>
<line x1="35" y1="175" x2="255" y2="175" stroke="currentColor" stroke-width="1.4" marker-end="url(#arr-ax)"/>
<line x1="35" y1="175" x2="35" y2="30" stroke="currentColor" stroke-width="1.4" marker-end="url(#arr-ax)"/>
<text x="236" y="196" text-anchor="middle" font-size="11.5" font-style="italic" fill="currentColor">dv/dy</text>
<text x="21" y="38" font-size="12" font-style="italic" fill="currentColor">τ</text>
<!-- Newtonian -->
<line x1="35" y1="175" x2="225" y2="62" stroke="var(--diagram-accent)" stroke-width="2"/>
<text x="228" y="76" font-size="10" font-weight="600" fill="var(--diagram-accent)">Newton</text>
<!-- Dilatant -->
<path d="M 35,175 Q 115,158 175,38" fill="none" stroke="var(--diagram-accent2)" stroke-width="2"/>
<text x="172" y="34" font-size="10" fill="var(--diagram-accent2)">dilatantní (škrob)</text>
<!-- Pseudoplastic -->
<path d="M 35,175 Q 75,112 225,110" fill="none" stroke="var(--diagram-accent3)" stroke-width="2"/>
<text x="160" y="128" font-size="10" fill="var(--diagram-accent3)">pseudoplastická</text>
<text x="176" y="140" font-size="10" fill="var(--diagram-accent3)">(barva)</text>
<!-- Bingham -->
<line x1="35" y1="118" x2="128" y2="48" stroke="var(--diagram-stroke)" stroke-width="1.8" stroke-dasharray="5 3"/>
<circle cx="35" cy="118" r="3" fill="var(--diagram-stroke)"/>
<text x="44" y="102" font-size="10" fill="currentColor">Bingham</text>
</g>
</svg>
<figcaption>Parabolický profil rychlosti při laminárním proudění kruhovou trubicí (vlevo) a porovnání smykového napětí $\tau$ v závislosti na rychlostním spádu pro newtonovské a nenewtonovské kapaliny (vpravo).</figcaption>
</figure>

### Reynoldsovo číslo

Převeďme Navierovu-Stokesovu rovnici na bezrozměrný tvar zavedením charakteristické délky $L$, charakteristické rychlosti $U$ a charakteristického času $T = \frac{L}{U}$ (bezrozměrné proměnné značíme vlnovkou):

$$\frac{\partial\vec{v}}{\partial t} \to \frac{U^2}{L}\frac{\partial\tilde{\vec{v}}}{\partial\tilde{t}}, \qquad (\vec{v}\cdot\nabla)\vec{v} \to \frac{U^2}{L}(\tilde{\vec{v}}\cdot\tilde{\nabla})\tilde{\vec{v}}, \qquad -\frac{1}{\rho}\nabla p \to -\frac{U^2}{L}\tilde{\nabla}\tilde{p}, \qquad \nu\nabla^2\vec{v} \to \frac{\nu U}{L^2}\tilde{\nabla}^2\tilde{\vec{v}}$$

Po vydělení faktorem $\frac{U^2}{L}$ nabývá rovnice tvaru:

$$\frac{\partial\tilde{\vec{v}}}{\partial\tilde{t}} + (\tilde{\vec{v}}\cdot\tilde{\nabla})\tilde{\vec{v}} = -\tilde{\nabla}\tilde{p} + \frac{1}{\mathrm{Re}}\,\tilde{\nabla}^2\tilde{\vec{v}}$$

kde jsme zavedli bezrozměrné **Reynoldsovo číslo** (poměr setrvačných a viskózních sil):

$$\mathrm{Re} = \frac{UL}{\nu}$$

---

<span class="page-ref">str. 59</span>

### Laminární a turbulentní proudění, nestability

- **Malé $\mathrm{Re}$** — proudění je typicky **laminární** (hladké, vrstevnaté).
- **Velké $\mathrm{Re}$** — proudění je typicky **turbulentní** (chaotické, mnohorozměrové víry).
- Pro kruhovou trubici nastává přechod kolem kritické hodnoty $\mathrm{Re}_c \approx 2000$ *(tato hodnota však není univerzální pro jiné geometrie)*.
- Pro $\mathrm{Re}$ mírně převyšující $\mathrm{Re}_c$ vznikají **hydrodynamické nestability**, typicky doprovázené tvorbou pravidelných vírů.

**Příklady jevů:**

- **Taylorovo-Couetteovo proudění** — při dostatečně rychlé rotaci válců (úhlové rychlosti $\Omega_1, \Omega_2$, poloměry $R_1, R_2$) se v mezeře mezi nimi vytvářejí prstencové **Taylorovy víry** naskládané nad sebou.
- **Obtékání těles** — při vyšším $\mathrm{Re}$ se za obtékaným válcem odtrhává proud a vzniká vírová stopa.
- **Kuttův-Joukowského teorém (vztlak na křídle)** — kolem pohybujícího se křídla vzniká *vázaný vír* (a vzadu za odtokovou hranou se oddělí opačný *rozběhový vír*, angl. *starting vortex*). Vztlak na jednotku rozpětí křídla je:
  $$L = \rho_\infty v_\infty \Gamma, \qquad \Gamma = \oint_C \vec{v}\cdot\mathrm{d}\vec{l}$$
  kde $\Gamma$ je **cirkulace** rychlostního pole podél uzavřené křivky obepínající křídlo.

## Disipace energie

Uvažujme celkovou kinetickou energii nestlačitelné kapaliny na jednotku hustoty (tj. klademe $\rho = 1$):

$$E = \int_V \frac{1}{2}v^2\,\mathrm{d}V$$

Derivací podle času a dosazením z Navierovy-Stokesovy rovnice dostaneme:

$$\frac{1}{2}\frac{\partial v^2}{\partial t} = \vec{v}\cdot\frac{\partial\vec{v}}{\partial t} = \underbrace{-v_i(v_k\partial_k)v_i}_{(1)} \underbrace{-\frac{1}{\rho}v_i\partial_i p}_{(2)} + \underbrace{\nu v_i\partial_k\partial_k v_i}_{(3)}$$

První dva členy přepíšeme pomocí rovnice kontinuity $\partial_k v_k = 0$ na čisté divergence:

1. $\displaystyle -\frac{1}{2}v_k\partial_k(v^2) = -\frac{1}{2}\partial_k(v_k v^2) + \underbrace{\frac{1}{2}v^2\partial_k v_k}_{0} = -\frac{1}{2}\nabla\cdot(\vec{v}\,v^2)$
2. $\displaystyle -\partial_i\!\left(\frac{v_i p}{\rho}\right) + \underbrace{\frac{p}{\rho}\partial_i v_i}_{0} = -\nabla\cdot\!\left(\frac{p}{\rho}\vec{v}\right)$

---

<span class="page-ref">str. 60</span>

::: {.veta}
**Gaussova věta (věta o divergenci).** Pro libovolné hladké, spojité vektorové pole $\vec{v}$ a objem $V$ ohraničený uzavřenou plochou $\partial V$ platí:
$$\int_V \nabla\cdot\vec{v}\,\mathrm{d}V = \int_{\partial V} \vec{v}\cdot\mathrm{d}\vec{S}$$
kde vektorový element plochy $\mathrm{d}\vec{S}$ směřuje vně objemu $V$.
:::

*Ilustrace na rovnici kontinuity:* z $\frac{\partial\rho}{\partial t} + \nabla\cdot(\rho\vec{v}) = 0$ integrací přes pevný objem $V$ plyne:

$$\frac{\partial}{\partial t}\int_V \rho\,\mathrm{d}V = -\int_V \nabla\cdot(\rho\vec{v})\,\mathrm{d}V = -\int_{\partial V} \rho\vec{v}\cdot\mathrm{d}\vec{S}$$

Kladné $\vec{v}\cdot\mathrm{d}\vec{S}$ tedy odpovídá vytékání kapaliny z objemu a úbytku hmotnosti uvnitř.

V uzavřené nádobě s nepohyblivými viskózními stěnami platí na hranici $\vec{v} = 0$, takže objemové integrály z divergenčních členů (1) a (2) přes Gaussovu větu mizí:

$$\int_V \nabla\cdot(\vec{v}\,v^2)\,\mathrm{d}V = \int_{\partial V} v^2\,\vec{v}\cdot\mathrm{d}\vec{S} = 0$$

Zbývá pouze třetí člen (3), který přepíšeme pomocí **vířivosti** $\vec{\omega} = \nabla \times \vec{v}$. Využijeme vektorovou identitu (odvoditelnou z identity $\epsilon_{ijk}\epsilon_{ilm} = \delta_{jl}\delta_{km} - \delta_{jm}\delta_{kl}$):

$$\nabla \times (\nabla \times \vec{v}) = \nabla(\nabla\cdot\vec{v}) - \nabla^2\vec{v}$$

Protože je kapalina nestlačitelná ($\nabla\cdot\vec{v} = 0$), platí $\nabla^2\vec{v} = -\nabla \times \vec{\omega}$. Dosazením dostaneme:

$$\begin{aligned}
\vec{v}\cdot\nabla^2\vec{v} &= -\vec{v}\cdot\left[\nabla \times (\nabla \times \vec{v})\right] = -v_k\,\varepsilon_{klm}\partial_l\omega_m \\
&= -\varepsilon_{klm}\partial_l(v_k\omega_m) + \varepsilon_{klm}\omega_m\partial_l v_k \\
&= -\nabla\cdot(\vec{\omega} \times \vec{v}) - \omega_m\,\underbrace{\varepsilon_{mlk}\partial_l v_k}_{\omega_m} \\
&= -\nabla\cdot(\vec{\omega} \times \vec{v}) - \omega^2
\end{aligned}$$

Integrací přes objem $V$ divergenční člen opět díky podmínce $\vec{v} = 0$ na stěnách zmizí a dostáváme výsledný zákon úbytku energie:

$$\frac{\mathrm{d}E}{\mathrm{d}t} = -\int_V \nu\omega^2\,\mathrm{d}V$$

Veličina $\varepsilon = \nu\omega^2$ (v jednotkách $\mathrm{W/kg}$) je **hustota disipace energie**. Viskózní ztráty jsou tedy vždy nezáporné a koncentrují se v oblastech s velkou vířivostí.
