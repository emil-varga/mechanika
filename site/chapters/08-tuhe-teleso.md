# Soustava částic a tuhé těleso

## Soustava hmotných bodů <span class="page-ref">str. 35</span>

Chceme přejít k popisu objektů, které jsou větší než jediný hmotný bod. Uvažujme soustavu $N$ částic (hmotných bodů), kde $i$-tá částice ($i = 1, \dots, N$) má polohu $\vec{r}_i$, rychlost $\vec{v}_i = \frac{d\vec{r}_i}{dt}$ a hmotnost $m_i$.

::: {.definice}
**Celková hmotnost a těžiště (hmotný střed).** Celková hmotnost soustavy $N$ částic je
$$M = \sum_{i=1}^{N} m_i.$$
**Těžiště** (hmotný střed) soustavy má polohový vektor
$$\vec{R}_T = \frac{\sum_i m_i \vec{r}_i}{\sum_i m_i} = \frac{1}{M}\sum_i m_i \vec{r}_i.$$
:::

**Celková hybnost** soustavy je rovna součtu hybností všech částic a vyjadřuje se pomocí pohybu těžiště:
$$\vec{P} = \sum_i m_i \vec{v}_i = M \frac{\sum_i m_i \vec{v}_i}{M} = M \frac{d}{dt}\left(\frac{\sum_i m_i \vec{r}_i}{M}\right) = M \frac{d\vec{R}_T}{dt}.$$

Soustavu lze rozdělit na dvě podsoustavy $A$ a $B$ o hmotnostech $M_A = \sum_A m_i$ a $M_B = \sum_B m_i$ s vlastními těžišti $\vec{R}_T^A$ a $\vec{R}_T^B$. Těžiště celé soustavy pak dostaneme váženým průměrem:
$$\vec{R}_T = \frac{\sum_A m_i \vec{r}_i + \sum_B m_i \vec{r}_i}{M_A + M_B} = \frac{M_A \vec{R}_T^A + M_B \vec{R}_T^B}{M_A + M_B}.$$

::: {.poznamka}
**Stupně volnosti a limita kontinua.**
- Soustava $N$ volných (interagujících) částic (např. plyn) má **$3N$ stupňů volnosti** (souřadnice $x_i, y_i, z_i$ pro každou z $N$ částic).
- V **tuhém (pevném) tělese** jsou všechny vzájemné vzdálenosti $r_{ij} = |\vec{r}_i - \vec{r}_j|$ konstantní. To představuje $\frac{1}{2}N(N-1)$ vazebních podmínek (pro velké $N$ tedy mnohem více než $3N$, takže ne všechny jsou nezávislé; v zápiscích je orientačně uvedeno $N(N-1) \gg 3N$). K úplnému určení stavu tělesa však stačí poloha jednoho bodu (např. těžiště) a prostorové natočení, což dává pouhých **$6$ stupňů volnosti**.
- V limitě $N \gg 1$ přecházíme ke **kontinuu** s hustotou $\rho = \frac{dm}{dV}$. Suma se mění na objemový integrál:
  $$\vec{R}_T = \frac{\int_V \rho(\vec{r})\,\vec{r}\,d^3r}{\int_V \rho(\vec{r})\,d^3r}.$$
:::

### Pohybová rovnice a 1. věta impulsová

Na $i$-tý hmotný bod působí celková síla rozdělená na vnější (externí) a vnitřní (interní) složku:
$$\vec{F}_i = \vec{F}_i^E + \vec{F}_i^I, \qquad \vec{F}_i^I = \sum_{k \neq i} \vec{F}_{ik}^I,$$
kde $\vec{F}_i^I$ je výslednice vnitřních sil působících na $i$-tý bod od ostatních částic soustavy. Pokud pro všechna $i$ platí $\vec{F}_i^E = \vec{0}$, nazýváme soustavu **izolovanou**.

Podle 3. Newtonova zákona (akce a reakce) platí $\vec{F}_{ik}^I = -\vec{F}_{ki}^I$, takže při sčítání přes celou soustavu se všechny vnitřní síly po dvojicích vyruší:
$$\vec{F} = \sum_i \vec{F}_i = \sum_i m_i \ddot{\vec{r}}_i = \frac{d^2}{dt^2}\sum_i m_i \vec{r}_i = \frac{d^2}{dt^2}\left(M\vec{R}_T\right) = \frac{d\vec{P}}{dt},$$
a současně díky 3. Newtonovu zákonu
$$\vec{F} = \sum_i \vec{F}_i^E = \vec{F}^E.$$

::: {.veta}
**1. věta impulsová (a zákon zachování hybnosti).** Časová změna celkové hybnosti soustavy částic je rovna výslednici všech vnějších sil:
$$\frac{d\vec{P}}{dt} = \vec{F}^E.$$
V integrálním tvaru (impuls síly):
$$\Delta \vec{P} = \vec{P}_2 - \vec{P}_1 = \int_{t_1}^{t_2} \vec{F}^E\,dt.$$
Speciálně platí **zákon zachování hybnosti (ZZH)**: pokud $\sum_i \vec{F}_i^E = \vec{0}$, pak $\vec{P} = \text{konst.}$ (těžiště se pohybuje rovnoměrně přímočaře nebo zůstává v klidu).
:::

::: {.priklad}
**Příklad: Raketa (Ciolkovského rovnice).** <span class="page-ref">str. 36</span>

Uvažujme raketu pohybující se rychlostí $v_r$ (resp. $v$) v prostoru bez vnějších sil, která spaluje a vyvrhuje palivo stálou výtokovou rychlostí $v_{\mathrm{ex}}$ (vzhledem k raketě) proti směru letu.

Z **bilance hybnosti** celé uzavřené soustavy (raketa + vyvržené spaliny) mezi okamžiky $t$ a $t + dt$: v čase $t$ je hybnost $P(t) = mv$. V čase $t + dt$ má raketa hmotnost $m - dm$ a rychlost $v + dv$, zatímco za čas $dt$ vyvržený prvek spalin o hmotnosti $dm > 0$ má v laboratorní soustavě rychlost $-(v_{\mathrm{ex}} - v)$ (ve směru letu rakety tedy $v - v_{\mathrm{ex}}$). Zákon zachování hybnosti $P(t) = P(t + dt)$ dává:
$$mv = (m - dm)(v + dv) - (v_{\mathrm{ex}} - v)\,dm.$$
Roznásobíme a zanedbáme člen druhého řádu $-dm\,dv$:
$$mv = mv - v\,dm + m\,dv + v\,dm - v_{\mathrm{ex}}\,dm \implies m\,dv = v_{\mathrm{ex}}\,dm.$$
*(V zápiscích je nejprve uveden i náčrt derivace $P = m_r v_r - m_{\mathrm{ex}}(v_{\mathrm{ex}} - v_r)$ se zákonem zachování hmotnosti $-\frac{dm_r}{dt} = \frac{dm_{\mathrm{ex}}}{dt} = \frac{dm}{dt} = \text{konst.}$, kde při důsledném započtení derivace členu $m_{\mathrm{ex}} v_r$ získáme týž vztah $m_r \frac{dv_r}{dt} = v_{\mathrm{ex}}\frac{dm}{dt}$.)*

Jelikož $dm > 0$ označuje úbytek hmotnosti rakety, platí pro samotnou hmotnost rakety $m(t)$ vztah $dm_r = -dm$. Tedy:
$$dv = -v_{\mathrm{ex}}\frac{dm_r}{m_r}.$$
Integrujeme od počátečního času $t_0$ (hmotnost $m_0$, rychlost $v_0$) do času $t$ (hmotnost $m(t)$, rychlost $v(t)$):
$$v(t) - v_0 = -v_{\mathrm{ex}} \int_{m_0}^{m(t)} \frac{dm}{m} = -v_{\mathrm{ex}} \ln\frac{m(t)}{m_0} = v_{\mathrm{ex}} \ln\frac{m_0}{m(t)}.$$
*(V rukopisných poznámkách se pro přirozený logaritmus používá značení $\log$.)*
:::

---

## Moment hybnosti a moment sil

Pro jediný hmotný bod o hmotnosti $m$ s polohovým vektorem $\vec{r}$ vůči pevnému referenčnímu bodu $O$ a působící silou $\vec{F}$ definujeme:
- **moment síly**: $\vec{M} = \vec{r} \times \vec{F}$,
- **moment hybnosti**: $\vec{b} = \vec{r} \times \vec{p}$.

Derivací momentu hybnosti podle času dostáváme (protože $\frac{d\vec{r}}{dt} \times \vec{p} = \vec{v} \times m\vec{v} = \vec{0}$):
$$\frac{d\vec{b}}{dt} = \vec{r} \times \frac{d\vec{p}}{dt} = \vec{r} \times \vec{F} = \vec{M}.$$

*(Poznámka k značení: v této kapitole používáme pro moment hybnosti autorovo značení $\vec{b}$ pro částici a $\vec{B}$ pro soustavu; v závěrečné části o Larmorově precesi se přechází k rovněž běžnému značení $\vec{L}$.)*

Pro soustavu hmotných bodů definujeme celkový moment hybnosti $\vec{B} = \sum_i \vec{b}_i = \sum_i \vec{r}_i \times \vec{p}_i$. Pokud jsou vnitřní párové síly **centrální** (tj. $\vec{F}_{ij}^I \parallel \vec{r}_{ij} = \vec{r}_i - \vec{r}_j$), pak se vnitřní momenty sil po dvojicích vyruší:
$$\vec{r}_i \times \vec{F}_{ij}^I + \vec{r}_j \times \vec{F}_{ji}^I = (\vec{r}_i - \vec{r}_j) \times \vec{F}_{ij}^I = \vec{0}.$$
Zbývají pouze momenty vnějších sil:
$$\frac{d\vec{B}}{dt} = \vec{M}^E = \sum_i \vec{r}_i \times \vec{F}_i^E.$$

::: {.veta}
**2. věta impulsová.** Časová změna celkového momentu hybnosti soustavy je rovna výslednému momentu vnějších sil:
$$\frac{d\vec{B}}{dt} = \sum_i \vec{M}_i^E = \vec{M}^E.$$
Momenty hybnosti a sil závisí na volbě referenčního bodu $O$, avšak pro **libovolný** pevný bod $O$ uvedená rovnice platí. Platí také v těžišťové soustavě vztažené přímo k **těžišti** $\vec{R}_T$ (i tehdy, když těžiště zrychluje).
:::

### Moment sil homogenního silového pole <span class="page-ref">str. 37</span>

Uvažujme soustavu částic v homogenním tíhovém poli o intenzitě $\vec{g}$. Celková tíhová síla je
$$\vec{F}_G = \sum_i m_i \vec{g} = M_{\mathrm{tot}}\vec{g},$$
a celkový moment tíhových sil vůči bodu $O$ vychází:
$$\vec{M} = \sum_i \vec{r}_i \times \vec{F}_i = \sum_i \vec{r}_i \times (m_i \vec{g}) = \left(\sum_i m_i \vec{r}_i\right) \times \vec{g} = M_{\mathrm{tot}} \frac{\sum_i m_i \vec{r}_i}{M_{\mathrm{tot}}} \times \vec{g} = M_{\mathrm{tot}} \vec{R}_T \times \vec{g} = \vec{R}_T \times \vec{F}_G.$$
Výsledná tíhová síla tedy staticky i dynamicky „působí" přímo v těžišti soustavy.

---

## Celková energie a Königova věta

Rozložme rychlost $i$-té částice na rychlost těžiště $\vec{v}_T$ a relativní rychlost $\vec{v}_i'$ částice vzhledem k těžišti:
$$\vec{v}_i = \vec{v}_i' + \vec{v}_T.$$

<figure class="diagram">
<svg viewBox="0 0 540 230" width="100%" style="max-width:540px" role="img" aria-label="Rozklad polohy a rychlosti v těžišťové soustavě (Königova věta)">
<defs>
<marker id="arr-dark" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/></marker>
<marker id="arr-acc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
<marker id="arr-acc2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/></marker>
<marker id="arr-acc3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent3)"/></marker>
</defs>
<line x1="40" y1="190" x2="180" y2="190" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr-dark)"/>
<line x1="40" y1="190" x2="40" y2="55" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr-dark)"/>
<text x="24" y="204" font-size="13" fill="currentColor" font-style="italic">O</text>
<path d="M 195 105 C 210 55, 290 45, 345 65 C 390 80, 405 140, 355 170 C 310 198, 225 180, 200 140 Z" fill="none" stroke="var(--diagram-muted)" stroke-width="1.4" stroke-dasharray="5,4"/>
<circle cx="285" cy="128" r="4.5" fill="var(--diagram-accent)"/>
<text x="275" y="148" font-size="13" fill="var(--diagram-accent)" font-weight="bold">T</text>
<circle cx="348" cy="82" r="4" fill="var(--diagram-stroke)"/>
<text x="357" y="84" font-size="13" fill="currentColor" font-style="italic">mᵢ</text>
<line x1="40" y1="190" x2="279" y2="130" stroke="var(--diagram-accent)" stroke-width="2" marker-end="url(#arr-acc)"/>
<text x="150" y="175" font-size="13" fill="var(--diagram-accent)" font-style="italic">R⃗_T</text>
<line x1="40" y1="190" x2="342" y2="85" stroke="var(--diagram-stroke)" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#arr-dark)"/>
<text x="165" y="120" font-size="13" fill="currentColor" font-style="italic">r⃗ᵢ = R⃗_T + r⃗ᵢ′</text>
<line x1="285" y1="128" x2="343" y2="86" stroke="var(--diagram-accent2)" stroke-width="2" marker-end="url(#arr-acc2)"/>
<text x="303" y="102" font-size="13" fill="var(--diagram-accent2)" font-style="italic">r⃗ᵢ′</text>
<line x1="348" y1="82" x2="418" y2="82" stroke="var(--diagram-accent)" stroke-width="1.8" marker-end="url(#arr-acc)"/>
<text x="380" y="75" font-size="12" fill="var(--diagram-accent)" font-style="italic">v⃗_T</text>
<line x1="418" y1="82" x2="448" y2="42" stroke="var(--diagram-accent2)" stroke-width="1.8" marker-end="url(#arr-acc2)"/>
<text x="441" y="68" font-size="12" fill="var(--diagram-accent2)" font-style="italic">v⃗ᵢ′</text>
<line x1="348" y1="82" x2="443" y2="44" stroke="var(--diagram-accent3)" stroke-width="2.2" marker-end="url(#arr-acc3)"/>
<text x="382" y="48" font-size="12.5" fill="var(--diagram-accent3)" font-weight="bold" font-style="italic">v⃗ᵢ = v⃗_T + v⃗ᵢ′</text>
<text x="200" y="216" font-size="12" fill="var(--diagram-muted)">Eₖ = ½ M v_T² + Eₖᴵ  (Σ mᵢ v⃗ᵢ′ = 0⃗)</text>
</svg>
<figcaption>Rozklad polohy a rychlosti částice <em>mᵢ</em> vůči těžišti <em>T</em>. Křížový člen v kinetické energii díky definici těžiště vymizí (Königova věta).</figcaption>
</figure>

Dosazením do celkové kinetické energie dostaneme:
$$\begin{aligned}
E_k &= \sum_i \frac{1}{2} m_i v_i^2 = \sum_i \frac{1}{2} m_i \left(v_i'^2 + v_T^2 + 2\vec{v}_T \cdot \vec{v}_i'\right) \\
&= \frac{1}{2}\underbrace{\left(\sum_i m_i\right)}_{M} v_T^2 + \underbrace{\sum_i \frac{1}{2} m_i v_i'^2}_{E_k^I} + \vec{v}_T \cdot \underbrace{\left(\sum_i m_i \vec{v}_i'\right)}_{=\,\vec{0}}.
\end{aligned}$$
Poslední člen je nulový přímo z definice těžiště, neboť $\sum_i m_i \vec{r}_i' = \sum_i m_i (\vec{r}_i - \vec{R}_T) = M\vec{R}_T - M\vec{R}_T = \vec{0}$, a derivací podle času získáme $\sum_i m_i \vec{v}_i' = \vec{0}$.

::: {.veta}
**Königova věta.** Celková kinetická energie soustavy částic je rovna součtu translační kinetické energie celkové hmotnosti soustavy soustředěné v těžišti a vnitřní kinetické energie pohybu částic vzhledem k těžišti:
$$E_k = \frac{1}{2} M v_T^2 + E_k^I.$$
Pro konzervativní síly s potenciální energií $V = \sum_i V(\vec{r}_i)$ sice obecně neplatí, že by $V$ byla pouze funkcí polohy těžiště $V(\vec{R}_T)$, avšak **celková mechanická energie** $E = \frac{1}{2} M v_T^2 + E_k^I + V$ se zachovává.
:::

---

## Tuhé těleso a Chaslesova věta

Polohu a orientaci **tuhého tělesa** v prostoru můžeme jednoznačně určit pomocí **$6$ stupňů volnosti**:
1. polohou jednoho referenčního bodu $A(x, y, z)$ ($3$ souřadnice),
2. směrem jednotkové osy $\vec{n} = (n_x, n_y, n_z)$, $|\vec{n}| = 1$, procházející bodem $A$ ($2$ nezávislé parametry),
3. úhlem otočení $\varphi$ kolem této osy ($1$ parametr).

Rozlišujeme:
- **Rotaci kolem pevné osy**: směr $\vec{n}$ je stálý, mění se jen $\varphi = \varphi(t)$. Úhlová rychlost je $\omega = \frac{d\varphi}{dt}$, úhlové zrychlení $\varepsilon = \frac{d^2\varphi}{dt^2}$.
- **Rotaci kolem pevného bodu**: bod $A$ zůstává v klidu, avšak směr osy $\vec{n}(t)$ se může v čase měnit. Zavádíme vektor úhlové rychlosti $\vec{\omega} = \omega\vec{n}$; rychlost libovolného bodu tělesa s polohovým vektorem $\vec{r}$ měřeným od $A$ je $\vec{v} = \vec{\omega}(t) \times \vec{r}$.

::: {.veta}
**Chaslesova věta.** <span class="page-ref">str. 38</span> Libovolný pohyb tuhého tělesa lze v každém okamžiku složit z posuvného pohybu (translace) a rotace kolem osy procházející zvoleným referenčním bodem $A$.

Translační rychlost je pro všechny body tělesa stejná (zvolíme-li za $A$ těžiště, jde o rychlost těžiště $\vec{v}_T$). Pro rychlost libovolného bodu tělesa pak platí:
$$\vec{v}_i = \vec{v}_T + \vec{\omega}(t) \times \vec{r}_i,$$
kde $\vec{r}_i$ je polohový vektor bodu měřený od referenčního bodu $A$ (typicky $A = \vec{R}_T$).
:::

---

## Moment setrvačnosti

Uvažujme nejprve rotaci tělesa kolem pevného bodu $A = O$ (tedy $\vec{v}_T = \vec{0}$, osa rotace prochází počátkem). Celkový moment hybnosti vypočítáme pomocí vektorové identity $\vec{a} \times (\vec{b} \times \vec{c}) = \vec{b}(\vec{a}\cdot\vec{c}) - \vec{c}(\vec{a}\cdot\vec{b})$:
$$\vec{B} = \sum_i \vec{r}_i \times \vec{p}_i = \sum_i m_i \vec{r}_i \times \vec{v}_i = \sum_i m_i \vec{r}_i \times (\vec{\omega} \times \vec{r}_i) = \sum_i m_i \left[r_i^2 \vec{\omega} - (\vec{r}_i \cdot \vec{\omega})\vec{r}_i\right].$$

Rozložíme polohový vektor $\vec{r}_i$ na složku kolmou a rovnoběžnou s $\vec{\omega}$: $\vec{r}_i = \vec{r}_{i\perp} + \vec{r}_{i\parallel}$ ($\vec{r}_{i\perp} \perp \vec{\omega}$, $\vec{r}_{i\parallel} \parallel \vec{\omega}$). Pak platí:
- $r_i^2 \vec{\omega} = (r_{i\perp}^2 + r_{i\parallel}^2)\vec{\omega}$,
- $(\vec{r}_i \cdot \vec{\omega})\vec{r}_i = (\vec{r}_{i\parallel} \cdot \vec{\omega})(\vec{r}_{i\parallel} + \vec{r}_{i\perp}) = r_{i\parallel}^2\vec{\omega} + (\vec{r}_{i\parallel} \cdot \vec{\omega})\vec{r}_{i\perp}$.

Odečtením obou výrazů dostaneme:
$$\vec{B} = \sum_i m_i \left[r_{i\perp}^2 \vec{\omega} - (\vec{r}_{i\parallel} \cdot \vec{\omega})\vec{r}_{i\perp}\right].$$
Druhý člen je kolmý na $\vec{\omega}$ a způsobuje precesi (zatím jej odložíme, vrátíme se k němu u tenzoru momentu setrvačnosti).

**Komponenta momentu hybnosti rovnoběžná s osou rotace $\vec{\omega}$** je:
$$B_\parallel = \left(\sum_i m_i r_{i\perp}^2\right)\omega = J\omega,$$
kde veličina
$$J = \sum_i m_i r_{i\perp}^2$$
se nazývá **moment setrvačnosti** tělesa vůči dané ose.

Pro pevnou osu rotace (zvolíme ji jako osu $z$) dává 2. věta impulsová pohybovou rovnici:
$$\frac{dB_z}{dt} = M_z^E \implies J\frac{d\omega}{dt} = \left[\vec{r} \times \vec{F}\right]_z,$$
kde $\vec{r}$ označuje polohu působiště síly $\vec{F}$.

**Kinetická energie** rotace kolem pevné osy:
$$E_k = \sum_i \frac{1}{2} m_i (\vec{\omega} \times \vec{r}_i)^2 = \sum_i \frac{1}{2} m_i r_{i\perp}^2 \omega^2 = \frac{1}{2} J\omega^2.$$
Obecný pohyb tuhého tělesa můžeme podle Königovy věty vyjádřit jako posuvný pohyb těžiště a rotaci kolem osy procházející těžištěm:
$$E_k = \frac{1}{2} M v_T^2 + \frac{1}{2} J_0 \omega^2.$$

::: {.poznamka}
**Analogie mezi posuvným a rotačním pohybem** (kolem pevné osy):
$$J \longleftrightarrow m, \qquad \omega \longleftrightarrow v, \qquad \vec{M} \longleftrightarrow \vec{F}, \qquad \vec{B} \longleftrightarrow \vec{p}.$$
:::

### Moment setrvačnosti kontinua a základní příklady <span class="page-ref">str. 39</span>

Pro kontinuum s objemovou hustotou $\rho$ přechází suma v integrál:
$$J = \int_V \rho\, r_\perp^2\,d^3r.$$
*(V zápiscích je na tomto řádku omylem napsáno „moment hybnosti“, správně jde samozřejmě o moment setrvačnosti vůči dané ose.)*

::: {.priklad}
**Příklad 1: Homogenní válec a valení po nakloněné rovině.**

Mějme homogenní plný válec o poloměru $R$, délce $L$, hustotě $\rho$ a hmotnosti $M = \rho V = \rho \pi R^2 L$, který rotuje kolem své osy souměrnosti. Ve válcových souřadnicích ($dV = r\,dr\,d\varphi\,dz$):
$$J = \int_V \rho r^2\,dV = \int_0^L dz \int_0^R dr \int_0^{2\pi} r\,d\varphi\;\rho r^2 = 2\pi \rho L \int_0^R r^3\,dr = \frac{1}{2}\pi \rho L R^4 = \frac{1}{2} MR^2.$$

<figure class="diagram">
<svg viewBox="0 0 500 220" width="100%" style="max-width:500px" role="img" aria-label="Valení válce bez smyku po nakloněné rovině">
<defs>
<marker id="arr-r1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/></marker>
<marker id="arr-r2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
<marker id="arr-r3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/></marker>
<marker id="arr-r4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent3)"/></marker>
</defs>
<line x1="42" y1="185" x2="42" y2="35" stroke="var(--diagram-muted)" stroke-width="1.3" marker-end="url(#arr-r1)"/>
<text x="27" y="45" font-size="13" fill="currentColor" font-style="italic">z</text>
<polygon points="85,48 445,185 85,185" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<path d="M 402,185 A 43,43 0 0 1 405,170" fill="none" stroke="var(--diagram-muted)" stroke-width="1.3"/>
<text x="383" y="179" font-size="13" fill="currentColor" font-style="italic">α</text>
<circle cx="222" cy="65" r="35" fill="none" stroke="var(--diagram-accent)" stroke-width="2.2"/>
<circle cx="222" cy="65" r="3" fill="var(--diagram-accent)"/>
<line x1="222" y1="65" x2="210" y2="98" stroke="var(--diagram-accent)" stroke-width="1.5" stroke-dasharray="3,2"/>
<text x="200" y="84" font-size="12" fill="var(--diagram-accent)" font-style="italic">R</text>
<line x1="222" y1="65" x2="288" y2="90" stroke="var(--diagram-accent2)" stroke-width="2.2" marker-end="url(#arr-r3)"/>
<text x="282" y="83" font-size="13" fill="var(--diagram-accent2)" font-style="italic">v⃗</text>
<path d="M 250,42 A 37,37 0 0 1 260,72" fill="none" stroke="var(--diagram-accent3)" stroke-width="1.8" marker-end="url(#arr-r4)"/>
<text x="263" y="54" font-size="13" fill="var(--diagram-accent3)" font-style="italic">ω</text>
<line x1="222" y1="65" x2="222" y2="128" stroke="var(--diagram-stroke)" stroke-width="1.8" marker-end="url(#arr-r1)"/>
<text x="229" y="128" font-size="12.5" fill="currentColor" font-style="italic">Mg⃗</text>
<line x1="210" y1="98" x2="164" y2="80" stroke="var(--diagram-accent3)" stroke-width="1.9" marker-end="url(#arr-r4)"/>
<text x="150" y="96" font-size="12" fill="var(--diagram-accent3)" font-style="italic">F⃗ₜ</text>
<text x="128" y="206" font-size="12" fill="var(--diagram-muted)">valení bez smyku: v = ωR,  dz/dt = −v sin α</text>
</svg>
<figcaption>Těleso (válec či koule) valící se bez smyku po nakloněné rovině o sklonu <em>α</em>. Statická třecí síla <em>F⃗ₜ</em> nekoná práci, takže se zachovává mechanická energie.</figcaption>
</figure>

**Valení bez smyku po nakloněné rovině** se sklonem $\alpha$ popíšeme pomocí zákona zachování energie (podmínka valení bez smyku: $v = \omega R$):
$$E = Mgz + \frac{1}{2}Mv^2 + \frac{1}{2}J\omega^2 = Mgz + \frac{1}{2}\left(M + \frac{J}{R^2}\right)v^2 = \text{konst.}$$
Derivujeme podle času (přitom $\frac{dz}{dt} = -v\sin\alpha$ a $\frac{dv}{dt} = a$):
$$\frac{dE}{dt} = -Mgv\sin\alpha + \frac{1}{2}\left(M + \frac{J}{R^2}\right)2va = 0.$$
Odtud vyjádříme zrychlení těžiště po nakloněné rovině:
$$a = \frac{Mg\sin\alpha}{M + \frac{J}{R^2}} = \frac{g\sin\alpha}{1 + \frac{J}{MR^2}}.$$
Speciálně pro **homogenní válec** ($J = \frac{1}{2}MR^2$):
$$a = \frac{2}{3}g\sin\alpha.$$
*(Pro srovnání: homogenní koule má $J = \frac{2}{5}MR^2$, takže $a = \frac{5}{7}g\sin\alpha$ a valí se rychleji než válec.)*
:::

::: {.priklad}
**Příklad 2: Tenká homogenní tyč.**

Mějme tenkou tyč délky $L$ a lineární hustoty $\rho$ (tedy hmotnosti $M = \rho L$).

1. **Osa kolmá na tyč procházející středem (těžištěm):**
   $$J_0 = \int_{-L/2}^{L/2} \rho x^2\,dx = \frac{1}{3}\rho\left[x^3\right]_{-L/2}^{L/2} = \frac{1}{3}\rho\frac{2L^3}{8} = \frac{1}{12}\rho L^3 = \frac{1}{12}ML^2.$$
2. **Osa kolmá na tyč procházející jejím koncem:**
   $$J_1 = \int_0^L \rho x^2\,dx = \frac{1}{3}\rho L^3 = \frac{1}{3}ML^2.$$

Porovnáním obou výsledků vidíme:
$$J_1 = J_0 + M\left(\frac{L}{2}\right)^2,$$
kde $J_0$ je moment setrvačnosti vůči ose procházející těžištěm a $\frac{L}{2}$ je vzdálenost rovnoběžných os. To je konkrétní případ **Steinerovy věty**.
:::

---

## Steinerova věta <span class="page-ref">str. 40</span>

::: {.veta}
**Steinerova věta.** Moment setrvačnosti $J'$ tuhého tělesa vůči libovolné ose $O'$ rovnoběžné s osou $O_T$ procházející těžištěm je roven součtu momentu setrvačnosti $J_0$ vůči těžišťové ose $O_T$ a součinu celkové hmotnosti tělesa $M$ s druhou mocninou kolmé vzdálenosti $d = r_{0\perp}$ obou os:
$$J' = J_0 + M d^2.$$
:::

**Obecný důkaz.** Položme počátek souřadnic do těžiště ($\vec{R}_T = \vec{0}$), takže $\vec{r}$ je polohový vektor měřený od těžiště. Osa $O_T$ prochází těžištěm a rovnoběžná osa $O' \parallel O_T$ prochází bodem $\vec{r}_0$. Označme indexem $\perp$ projekci do roviny kolmé na osy $O_T$ a $O'$. Pak $J_0 = \int_V \rho r_\perp^2\,dV$ a pro novou osu $O'$ platí:
$$\begin{aligned}
J' &= \int_V \rho (\vec{r} - \vec{r}_0)_\perp^2\,dV = \int_V \rho \left[r^2 - 2\vec{r}\cdot\vec{r}_0 + r_0^2\right]_\perp dV \\
&= \int_V \rho r_\perp^2\,dV - 2\vec{r}_{0\perp} \cdot \underbrace{\int_V \rho \vec{r}_\perp\,dV}_{=\,\vec{0}} + r_{0\perp}^2 \int_V \rho\,dV = J_0 + M r_{0\perp}^2.
\end{aligned}$$
Prostřední člen mizí podle definice těžiště ($\vec{R}_T = \vec{0}$).

**Totéž ve složkách:** nechť osa $O_T$ splývá s osou $z$ a rovnoběžná osa $O'$ je posunuta o vzdálenost $d$ ve směru osy $x$. Pak:
$$J' = \int_V \rho\left[(x + d)^2 + y^2\right]dV = \int_V \rho\left(x^2 + y^2 + 2xd + d^2\right)dV = J_0 + 2d\underbrace{\int_V \rho x\,dV}_{=\,0} + d^2\int_V \rho\,dV = J_0 + Md^2.$$

---

## Fyzikální kyvadlo

Uvažujme tuhé těleso zavěšené v pevném bodě $O$ (osa otáčení $z$ kolmá na rovinu kmitů). Těžiště $T$ leží ve vzdálenosti $R$ od bodu $O$ a spojnice $OT$ svírá se svislicí úhel $\varphi$.

Z 2. věty impulsové:
$$M_z = \frac{dB_z}{dt} = J\frac{d\omega}{dt} = J\frac{d^2\varphi}{dt^2},$$
kde $J$ je moment setrvačnosti tělesa vůči ose závěsu $z$ (lze jej určit pomocí Steinerovy věty jako $J = J_0 + MR^2$). Moment tíhové síly působící v těžišti je:
$$M_z = -MgR\sin\varphi \approx -MgR\varphi \qquad (\varphi \ll 1).$$
Pro malé kmity tedy dostáváme rovnici harmonického oscilátoru:
$$J\frac{d^2\varphi}{dt^2} = -MgR\varphi \implies \frac{d^2\varphi}{dt^2} = -\frac{MgR}{J}\varphi.$$
Úhlová frekvence a perioda malých kmitů fyzikálního kyvadla jsou:
$$\omega_0^2 = \frac{MgR}{J}, \qquad T = 2\pi\sqrt{\frac{J}{MgR}}.$$

---

## Další výpočty momentů setrvačnosti <span class="page-ref">str. 41</span>

::: {.priklad}
**Příklad 3: Homogenní kvádr.**

Mějme homogenní kvádr o hranách $a, b, c$ (podél os $x, y, z$) a hmotnosti $M = \rho abc$ s počátkem v těžišti:
$$\begin{aligned}
J_z &= \rho\int (x^2 + y^2)\,dV = \rho \int_{-a/2}^{a/2} dx \int_{-b/2}^{b/2} dy \int_{-c/2}^{c/2} dz\,(x^2 + y^2) \\
&= \rho c\left(b\frac{a^3}{12} + a\frac{b^3}{12}\right) = \rho abc\frac{a^2 + b^2}{12} = \frac{1}{12}M(a^2 + b^2).
\end{aligned}$$
Analogicky pro zbývající dvě osy procházející těžištěm rovnoběžně s hranami:
$$J_x = \frac{1}{12}M(b^2 + c^2), \qquad J_y = \frac{1}{12}M(a^2 + c^2).$$
:::

::: {.priklad}
**Příklad 4: Homogenní koule.**

Mějme homogenní plnou kouli o poloměru $R$ a hustotě $\rho$ (hmotnost $M = \frac{4}{3}\pi\rho R^3$). Vzdálenost od osy $z$ je $r_\perp = r\sin\theta$, objemový element ve sférických souřadnicích je $dV = r^2\sin\theta\,dr\,d\theta\,d\varphi$:
$$J_z = \rho \int_0^R r^2\,dr \int_0^\pi \sin\theta\,d\theta \int_0^{2\pi} d\varphi\cdot (r\sin\theta)^2 = 2\pi\rho \int_0^R r^4\,dr \int_0^\pi \sin^3\theta\,d\theta.$$
Po integraci přes $r$ upravíme integrál ze $\sin^3\theta = (1 - \cos^2\theta)\sin\theta$ a použijeme substituci $z = \cos\theta$, $dz = -\sin\theta\,d\theta$:
$$\begin{aligned}
J_z &= \frac{2}{5}\pi\rho R^5 \int_0^\pi (1 - \cos^2\theta)\sin\theta\,d\theta \\
&= \frac{2}{5}\pi\rho R^5 \left(\left[-\cos\theta\right]_0^\pi - \int_{-1}^{1} z^2\,dz\right) \\
&= \frac{2}{5}\pi\rho R^5 \left(2 - \frac{2}{3}\right) = \frac{2}{5}\pi\rho R^5 \cdot \frac{4}{3} = \frac{2}{5}\left(\frac{4}{3}\pi\rho R^3\right)R^2 = \frac{2}{5}MR^2.
\end{aligned}$$
*(V zápiscích je nad tímto výpočtem přeškrtnutý pokus, kde byla omylem zaměněna třetí mocnina $\sin^3\theta$ za $\sin^2\theta = \frac{1}{2}(1 - \cos 2\theta)$, ihned poté opravený správným postupem výše.)*
:::

---

## Tenzor momentu setrvačnosti <span class="page-ref">str. 42</span>

Vraťme se k obecnému vztahu pro moment hybnosti tělesa rotujícího kolem pevného bodu:
$$\vec{B} = \sum_i \vec{r}_i \times \vec{p}_i = \sum_i m_i \vec{r}_i \times (\vec{\omega} \times \vec{r}_i) = \sum_i m_i\left[r_i^2\vec{\omega} - (\vec{r}_i \cdot \vec{\omega})\vec{r}_i\right].$$

Rozepíšeme $x$-ovou složku:
$$\begin{aligned}
B_x &= \sum_i m_i r_i^2 \omega_x - \sum_i m_i (r_{ix}\omega_x + r_{iy}\omega_y + r_{iz}\omega_z) r_{ix} \\
&= \sum_i m_i (y_i^2 + z_i^2)\omega_x - \left(\sum_i m_i x_i y_i\right)\omega_y - \left(\sum_i m_i x_i z_i\right)\omega_z.
\end{aligned}$$
Analogicky vyjdou složky $B_y$ a $B_z$. V maticovém zápisu (pro kontinuum):
$$\vec{B} = \begin{pmatrix}
\int_V \rho(y^2 + z^2)\,dV & -\int_V \rho xy\,dV & -\int_V \rho xz\,dV \\
-\int_V \rho yx\,dV & \int_V \rho(x^2 + z^2)\,dV & -\int_V \rho yz\,dV \\
-\int_V \rho zx\,dV & -\int_V \rho zy\,dV & \int_V \rho(x^2 + y^2)\,dV
\end{pmatrix}
\begin{pmatrix} \omega_x \\ \omega_y \\ \omega_z \end{pmatrix}.$$

- **Diagonální prvky** ($J_{xx}, J_{yy}, J_{zz}$) jsou **momenty setrvačnosti** vůči osám $x, y, z$.
- **Mimodiagonální prvky** ($J_{xy}, J_{xz}, J_{yz}$) jsou **deviační momenty** (součiny setrvačnosti).

Stručně píšeme pomocí **tenzoru momentu setrvačnosti** $\mathbf{J}$ (v zápiscích značeného též $\overleftrightarrow{J}$):
$$\vec{B} = \mathbf{J}\vec{\omega}, \qquad \mathbf{J} = \begin{pmatrix}
J_{xx} & J_{xy} & J_{xz} \\
J_{xy} & J_{yy} & J_{yz} \\
J_{xz} & J_{yz} & J_{zz}
\end{pmatrix}.$$
Matice $\mathbf{J}$ závisí na volbě počátku souřadnic; ten se typicky volí jako pevný bod otáčení (nebo těžiště). Moment setrvačnosti vůči libovolné ose určené jednotkovým vektorem $\vec{n}$ dostaneme jako (s užitím Einsteinovy sumační konvence):
$$J_{\vec{n}} = J_{ij} n_i n_j, \qquad \vec{B}\cdot\vec{n} = J_{\vec{n}}\omega \quad (\text{pro }\vec{\omega} = \omega\vec{n}).$$

### Vlastní (hlavní) osy setrvačnosti

Hledáme směry $\vec{n} \parallel \vec{\omega}$, pro které platí $\vec{B} \parallel \vec{\omega}$, tedy:
$$B_i = J_{ik}\omega_k = J\omega_i \implies (J_{ik} - J\delta_{ik})\omega_k = 0.$$
V maticovém zápisu:
$$\begin{pmatrix}
J_{xx} - J & J_{xy} & J_{xz} \\
J_{xy} & J_{yy} - J & J_{yz} \\
J_{xz} & J_{yz} & J_{zz} - J
\end{pmatrix}
\begin{pmatrix} \omega_x \\ \omega_y \\ \omega_z \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}.$$
Podmínka netriviálního řešení je $\det(J_{ik} - J\delta_{ik}) = 0$. Jejími kořeny jsou tři **hlavní momenty setrvačnosti** $J_1, J_2, J_3$ a jim příslušné **hlavní osy setrvačnosti** $\vec{n}_1, \vec{n}_2, \vec{n}_3$.

### Rotační energie a vlastnosti tenzoru $\mathbf{J}$ <span class="page-ref">str. 43</span>

Kinetickou energii rotace vyjádříme indexově pomocí Levi-Civitova symbolu $\varepsilon_{klm}$ a identity $\varepsilon_{klm}\varepsilon_{kpq} = \delta_{lp}\delta_{mq} - \delta_{mp}\delta_{lq}$:
$$\begin{aligned}
E_k &= \frac{1}{2}\sum_i m_i (\vec{r}_i \times \vec{\omega})\cdot(\vec{r}_i \times \vec{\omega}) = \frac{1}{2}\sum_i m_i \left(\varepsilon_{klm} r_i^l \omega_m\right)\left(\varepsilon_{kpq} r_i^p \omega_q\right) \\
&= \frac{1}{2}\sum_i m_i \left(\delta_{lp}\delta_{mq} - \delta_{mp}\delta_{lq}\right) r_i^l r_i^p \omega_m \omega_q \\
&= \frac{1}{2}\underbrace{\sum_i m_i \left(\sum_l r_i^l r_i^l\,\delta_{mq} - r_i^m r_i^q\right)}_{J_{mq}} \omega_m \omega_q = \frac{1}{2} J_{kl}\omega_k\omega_l,
\end{aligned}$$
kde $\sum_l r_i^l r_i^l = x_i^2 + y_i^2 + z_i^2$.

V soustavě **hlavních os** (kde je tenzor $\mathbf{J}$ diagonální) se výraz výrazně zjednoduší:
$$E_k = \frac{1}{2}\left(J_1\omega_1^2 + J_2\omega_2^2 + J_3\omega_3^2\right) = \frac{1}{2}\left(\frac{B_1^2}{J_1} + \frac{B_2^2}{J_2} + \frac{B_3^2}{J_3}\right),$$
kde $B_1, B_2, B_3$ jsou složky momentu hybnosti do hlavních os.

::: {.poznamka}
**Minimální energie a stabilita rotace.** V laboratorní soustavě při fixním momentu hybnosti $\vec{B}$ rotuje těleso s **nejmenší energií** kolem hlavní osy s **největším** momentem setrvačnosti $J$. Je-li pro tzv. volnou osu přítomna disipace energie (vnitřní tření, deformace), těleso se postupně samo natočí do rotace právě kolem osy s největším $J$.
:::

Přechodem z laboratorní soustavy do **soustavy spojené s tělesem** dosáhneme toho, že složky $J_{kl}$ jsou časově **konstantní** (neboť polohové vektory $\vec{r}_i$ všech bodů tělesa jsou konstantní). Zvolíme-li tyto osy rovnou rovnoběžně s hlavními osami, platí:
$$J_{kl} = \operatorname{diag}(J_1, J_2, J_3).$$

**Odbočka k lineární algebře:**
1. Matice $\mathbf{J}$ je reálná a **symetrická** ($J_{kl} = J_{lk} \in \mathbb{R}$) $\implies$ všechna vlastní čísla $J_1, J_2, J_3$ jsou **reálná** a vlastní vektory $\vec{n}_1, \vec{n}_2, \vec{n}_3$ lze zvolit navzájem **kolmé** (ortonormální).
2. Pro každé nenulové $\vec{\omega}$ je $E_k > 0$ $\implies$ všechny hlavní momenty setrvačnosti jsou kladné: $J_1, J_2, J_3 > 0$ (pozitivně definitní matice).

**Příklady hlavních os a diagonálních tenzorů:**

- **Homogenní tenký válec / tyč** ($R \ll L$, poloměr $R$, délka $L$):
  $$\mathbf{J} = \begin{pmatrix} \frac{1}{2}MR^2 & 0 & 0 \\ 0 & \frac{1}{12}ML^2 & 0 \\ 0 & 0 & \frac{1}{12}ML^2 \end{pmatrix}.$$
  *(Pozn.: v zápiscích je tato matice uvedena pro limitu tenkého válce s osou souměrnosti jako první složkou; pro obecný válec o konečném poloměru $R$ a délce $L$ platí $J_\perp = M\left(\frac{L^2}{12} + \frac{R^2}{4}\right)$, jak je uvedeno níže na str. 44.)*
- **Homogenní kvádr** (hrany $a, b, c$):
  $$\mathbf{J} = \begin{pmatrix} \frac{1}{12}M(b^2 + c^2) & 0 & 0 \\ 0 & \frac{1}{12}M(a^2 + c^2) & 0 \\ 0 & 0 & \frac{1}{12}M(a^2 + b^2) \end{pmatrix}.$$
- **Homogenní koule** (poloměr $R$):
  $$\mathbf{J} = \frac{2}{5}MR^2 \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

---

## Eulerovy rovnice <span class="page-ref">str. 44</span>

Zaveďme dvě ortonormální báze: nehybnou laboratorní bázi $\{\bar{\vec{e}}_1, \bar{\vec{e}}_2, \bar{\vec{e}}_3\}$ a bázi $\{\vec{e}_1(t), \vec{e}_2(t), \vec{e}_3(t)\}$ pevně spojenou s tělesem (v níž je $J_{ik}$ konstantní). Libovolný vektor lze vyjádřit v obou bázích: $\vec{x}(t) = x_i\vec{e}_i(t) = \bar{x}_i(t)\bar{\vec{e}}_i$.

Pro volné těleso ($\vec{M} = \vec{0}$) dává 2. věta impulsová:
$$\frac{d\vec{B}}{dt} = \vec{0} = \sum_i \frac{dB_i}{dt}\vec{e}_i + \sum_i B_i\frac{d\vec{e}_i}{dt} = \sum_i \frac{dB_i}{dt}\vec{e}_i + \sum_i B_i(\vec{\omega} \times \vec{e}_i),$$
protože bázové vektory spojené s tělesem se v laboratorní soustavě otáčejí rychlostí $\frac{d\vec{e}_i}{dt} = \vec{\omega} \times \vec{e}_i$.

Zvolíme bázi přímo ve směru hlavních os setrvačnosti ($\vec{e}_1 \parallel \vec{n}_1$, $\vec{e}_2 \parallel \vec{n}_2$, $\vec{e}_3 \parallel \vec{n}_3$), takže $B_i = J_i\omega_i$. V této bázi mají vektorové součiny složky:
$$\vec{\omega} \times \vec{e}_1 = (0, \omega_3, -\omega_2), \qquad \vec{\omega} \times \vec{e}_2 = (-\omega_3, 0, \omega_1), \qquad \vec{\omega} \times \vec{e}_3 = (\omega_2, -\omega_1, 0).$$
*(V rukopisných poznámkách vypadlo znaménko minus u složky $-\omega_2$ v prvním vektoru a u $-\omega_3$ ve druhém vektoru; výsledné Eulerovy rovnice jsou tam však správně.)*

Skalárním vynásobením celé rovnice vektorem $\vec{e}_1$ získáme (využíváme též cyklickou záměnu $(\vec{\omega}\times\vec{e}_i)\cdot\vec{e}_1 = \vec{\omega}\cdot(\vec{e}_i\times\vec{e}_1)$):
$$J_1\frac{d\omega_1}{dt} + \sum_i J_i\omega_i(\vec{\omega}\times\vec{e}_i)\cdot\vec{e}_1 = 0 \implies J_1\frac{d\omega_1}{dt} - J_2\omega_2\omega_3 + J_3\omega_3\omega_2 = 0.$$

::: {.veta}
**Eulerovy rovnice.** V hlavní bázi pevně spojené s tělesem splňují složky úhlové rychlosti soustavu:
$$\begin{aligned}
J_1\frac{d\omega_1}{dt} + \omega_3\omega_2(J_3 - J_2) &= M_1, \\
J_2\frac{d\omega_2}{dt} + \omega_3\omega_1(J_1 - J_3) &= M_2, \\
J_3\frac{d\omega_3}{dt} + \omega_1\omega_2(J_2 - J_1) &= M_3,
\end{aligned}$$
kde pravá strana je nulová ($M_1 = M_2 = M_3 = 0$) pro volný pohyb bez vnějších momentů sil; působí-li vnější síly, dosadíme na pravou stranu složky jejich výsledného momentu $\vec{M}$ v hlavní bázi tělesa.
:::

---

## Setrvačník a precese

**Setrvačník** je tuhé těleso otáčející se kolem pevného bodu (např. zavěšené v těžišti pomocí **Kardanova závěsu**). Podle hodnot hlavních momentů setrvačnosti jej dělíme na:
- **asymetrický setrvačník**: $J_1 \neq J_2 \neq J_3$ (např. obecný kvádr),
- **symetrický setrvačník**: $J_1 = J_2 \neq J_3$ (např. válec o poloměru $R$ a výšce $h$: $J_3 = \frac{1}{2}MR^2$, $J_1 = J_2 = M\!\left(\frac{h^2}{12} + \frac{R^2}{4}\right)$),
- **kulový (sférický) setrvačník**: $J_1 = J_2 = J_3$ (např. koule, nebo krychle o hraně $a$: $J_1 = J_2 = J_3 = \frac{1}{6}Ma^2$).

### Volný setrvačník ($\vec{M} = \vec{0}$) <span class="page-ref">str. 45</span>

Z 2. věty impulsové okamžitě plyne, že celkový moment hybnosti je v laboratorní soustavě zachován: $\vec{B} = \text{konst.}$

- **Kulový setrvačník** ($J_1 = J_2 = J_3$): všechny závorkové členy v Eulerových rovnicích jsou nulové, takže $J_k\frac{d\omega_k}{dt} = 0 \implies \omega_k = \text{konst.}$ a tedy $\vec{\omega} = \text{konst.}$
- **Symetrický setrvačník** ($J_1 = J_2 \neq J_3$): ze třetí Eulerovy rovnice plyne
  $$J_3\frac{d\omega_3}{dt} = 0 \implies \omega_3 = \text{konst.}$$
  První dvě Eulerovy rovnice mají tvar:
  $$J_1\frac{d\omega_1}{dt} + \omega_3\omega_2(J_3 - J_1) = 0, \qquad J_1\frac{d\omega_2}{dt} + \omega_3\omega_1(J_1 - J_3) = 0.$$
  Zavedeme konstantu úhlové frekvence
  $$\Omega = -\omega_3\frac{J_3 - J_1}{J_1} = \omega_3\frac{J_1 - J_3}{J_1}.$$
  Z první rovnice vyjádříme $\omega_2 = \frac{1}{\Omega}\frac{d\omega_1}{dt}$ a dosadíme do druhé rovnice:
  $$\frac{1}{\Omega}\frac{d^2\omega_1}{dt^2} + \Omega\omega_1 = 0 \implies \frac{d^2\omega_1}{dt^2} + \Omega^2\omega_1 = 0.$$
  Řešením jsou harmonické oscilace (volba fáze odpovídá počátečním podmínkám):
  $$\omega_1 = \omega_0\sin(\Omega t), \qquad \omega_2 = \omega_0\cos(\Omega t).$$
  Vektor úhlové rychlosti $\vec{\omega}$ tedy v soustavě spojené s tělesem opisuje kužel — koná **precesi osy rotace kolem osy souměrnosti $\vec{e}_3$** s úhlovou rychlostí $\Omega = \omega_3\frac{J_1 - J_3}{J_1}$.

**Pohled z laboratorní soustavy:** pro $\mathbf{J} = \operatorname{diag}(J_1, J_1, J_3)$ vyjádříme zachovaný moment hybnosti $\vec{B}$:
$$\vec{B} = \mathbf{J}\vec{\omega} = J_1\omega_1\vec{e}_1 + J_1\omega_2\vec{e}_2 + J_3\omega_3\vec{e}_3 = J_1\vec{\omega} + (J_3 - J_1)\omega_3\vec{e}_3.$$
Odtud vyjádříme $\vec{\omega}$:
$$\vec{\omega} = \frac{\vec{B}}{J_1} + \frac{J_1 - J_3}{J_1}\omega_3\vec{e}_3.$$
Dosazením do rovnice pro časovou změnu osy souměrnosti $\vec{e}_3$ dostáváme (protože $\vec{e}_3 \times \vec{e}_3 = \vec{0}$):
$$\frac{d\vec{e}_3}{dt} = \vec{\omega} \times \vec{e}_3 = \left(\frac{\vec{B}}{J_1}\right) \times \vec{e}_3.$$
Osa souměrnosti $\vec{e}_3$ tedy v laboratorní soustavě precesuje kolem pevného směru momentu hybnosti $\vec{B}$ s úhlovou rychlostí $\Omega_{\mathrm{lab}} = \frac{|\vec{B}|}{J_1}$.

### Symetrický setrvačník v gravitačním poli <span class="page-ref">str. 46</span>

Uvažujme těžký symetrický setrvačník podepřený v bodě $O$, jehož těžiště leží na ose souměrnosti $\vec{n}$ ve vzdálenosti $R$ od bodu podpory ($\vec{R}_T = R\vec{n}$). Tíhová síla $\vec{F} = M\vec{g}$ vyvolává moment síly $\vec{M} = \vec{R}_T \times \vec{F} = M\vec{R}_T \times \vec{g}$.

<figure class="diagram">
<svg viewBox="0 0 500 265" width="100%" style="max-width:500px" role="img" aria-label="Precese těžkého setrvačníku v tíhovém poli">
<defs>
<marker id="arr-g1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/></marker>
<marker id="arr-g2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
<marker id="arr-g3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/></marker>
<marker id="arr-g4" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent3)"/></marker>
</defs>
<line x1="165" y1="225" x2="165" y2="28" stroke="var(--diagram-muted)" stroke-width="1.4" stroke-dasharray="5,4"/>
<line x1="165" y1="225" x2="165" y2="120" stroke="var(--diagram-accent3)" stroke-width="2.2" marker-end="url(#arr-g4)"/>
<text x="132" y="132" font-size="13.5" fill="var(--diagram-accent3)" font-weight="bold" font-style="italic">Ω⃗ₚ</text>
<ellipse cx="165" cy="94" rx="92" ry="18" fill="none" stroke="var(--diagram-accent3)" stroke-width="1.3" stroke-dasharray="4,3"/>
<path d="M 248,86 A 92,18 0 0 1 215,109" fill="none" stroke="var(--diagram-accent3)" stroke-width="1.6" marker-end="url(#arr-g4)"/>
<circle cx="165" cy="225" r="4.5" fill="var(--diagram-stroke)"/>
<text x="148" y="242" font-size="13" fill="currentColor" font-style="italic">O</text>
<line x1="165" y1="225" x2="318" y2="80" stroke="var(--diagram-stroke)" stroke-width="2.2"/>
<g transform="translate(260,135) rotate(-43.5)">
<ellipse cx="0" cy="0" rx="16" ry="52" fill="none" stroke="var(--diagram-accent)" stroke-width="2.2"/>
<path d="M -8,-38 A 10,18 0 0 1 12,-34" fill="none" stroke="var(--diagram-accent)" stroke-width="1.5" marker-end="url(#arr-g2)"/>
</g>
<circle cx="260" cy="135" r="3.5" fill="var(--diagram-stroke)"/>
<text x="242" y="128" font-size="12" fill="currentColor" font-style="italic">T</text>
<line x1="165" y1="225" x2="255" y2="139" stroke="var(--diagram-muted)" stroke-width="1.5" marker-end="url(#arr-g1)"/>
<text x="217" y="190" font-size="12.5" fill="currentColor" font-style="italic">R⃗_T</text>
<line x1="260" y1="135" x2="352" y2="48" stroke="var(--diagram-accent)" stroke-width="2.5" marker-end="url(#arr-g2)"/>
<text x="358" y="55" font-size="13.5" fill="var(--diagram-accent)" font-weight="bold" font-style="italic">L⃗ ≈ J₃ωn⃗</text>
<line x1="260" y1="135" x2="260" y2="218" stroke="var(--diagram-stroke)" stroke-width="2.1" marker-end="url(#arr-g1)"/>
<text x="268" y="216" font-size="13" fill="currentColor" font-style="italic">F⃗ = Mg⃗</text>
<line x1="352" y1="48" x2="405" y2="62" stroke="var(--diagram-accent2)" stroke-width="2.1" marker-end="url(#arr-g3)"/>
<text x="410" y="67" font-size="12.5" fill="var(--diagram-accent2)" font-weight="bold" font-style="italic">dL⃗ = M⃗ dt</text>
<circle cx="325" cy="160" r="10" fill="none" stroke="var(--diagram-accent2)" stroke-width="1.6"/>
<line x1="319" y1="154" x2="331" y2="166" stroke="var(--diagram-accent2)" stroke-width="1.6"/>
<line x1="331" y1="154" x2="319" y2="166" stroke="var(--diagram-accent2)" stroke-width="1.6"/>
<text x="342" y="165" font-size="12.5" fill="var(--diagram-accent2)" font-style="italic">M⃗ = R⃗_T × Mg⃗</text>
<text x="115" y="258" font-size="12" fill="var(--diagram-muted)">Ωₚ = MgR / (J₃ω)  —  nezávisí na sklonu osy</text>
</svg>
<figcaption>Precese rychle rotujícího symetrického setrvačníku v tíhovém poli. Moment tíhové síly <em>M⃗</em> je kolmý na <em>L⃗</em> (směřuje do nákresny ⊗) a mění proto pouze směr momentu hybnosti s úhlovou rychlostí precese <em>Ω⃗ₚ</em>.</figcaption>
</figure>

V **aproximaci rychlé rotace** (vlastní rotační moment hybnosti $J_3\omega$ výrazně převyšuje příspěvek od samotné precese, takže $\vec{B} \approx J_3\vec{\omega} = J_3\omega\vec{n}$; v zápiscích poznamenáno jako podmínka rychlé rotace) dostáváme z 2. věty impulsové:
$$\frac{d\vec{B}}{dt} = J_3\frac{d\vec{\omega}}{dt} = M\vec{R}_T \times \vec{g} \implies J_3\omega\frac{d\vec{n}}{dt} = -MR\,\vec{g} \times \vec{n},$$
neboli
$$\frac{d\vec{n}}{dt} = \left(-\frac{MR}{J_3\omega}\vec{g}\right) \times \vec{n}.$$
Osa setrvačníku tedy opisuje kužel kolem svislého směru s **úhlovou rychlostí precese**:
$$\vec{\Omega}_p = -\frac{MR}{J_3\omega}\vec{g}, \qquad \Omega_p = \frac{MRg}{J_3\omega}.$$
Pozoruhodná vlastnost: precesní rychlost $\Omega_p$ **nezávisí na úhlu náklonu** osy setrvačníku vůči svislici.

### Larmorova precese

Částice nebo jádro s momentem hybnosti $\vec{L}$ a **magnetickým momentem**
$$\vec{m} = \gamma\vec{L},$$
kde $\gamma$ je **gyromagnetický poměr**, pociťuje v homogenním magnetickém poli $\vec{B}_0$ moment síly $\vec{M} = \vec{m} \times \vec{B}_0$. Pohybová rovnice dává:
$$\frac{d\vec{L}}{dt} = \vec{M} = \gamma\vec{L} \times \vec{B}_0 = (-\gamma\vec{B}_0) \times \vec{L}.$$
Magnetický moment i moment hybnosti tedy konají **Larmorovu precesi** kolem směru pole $\vec{B}_0$ s úhlovou frekvencí:
$$\Omega_{PL} = \gamma B_0.$$

::: {.poznamka}
**Magnetická rezonance (příčné oscilační pole).** Přiložíme-li kolmo na statické pole $\vec{B}_0$ oscilační magnetické pole $\vec{B}_{\mathrm{ex}}\cos(\nu t)$, lze jej rozložit na dvě protiběžně rotující kruhově polarizované složky $\vec{B}^-$ a $\vec{B}^+$:
- jedna složka ($\vec{B}^-$) rotující stejně s precesí $\vec{m}$ je vůči precesujícímu vektoru $\vec{m}$ **statická**,
- druhá složka ($\vec{B}^+$) vůči $\vec{m}$ osciluje na dvojnásobné frekvenci $2\Omega_L$ (v průměru se její vliv vyruší).

Je-li splněna rezonanční podmínka $\nu = \Omega_p$ ($= \Omega_{PL}$), působí v rotující soustavě konstantní moment síly $\vec{\tau} \perp \vec{m}$, což vyvolá **rovnoměrné stáčení náklonu** vektoru $\vec{m}$:
- **$\frac{\pi}{2}$-pulz**: sklopí $\vec{m}$ ze směru $\vec{B}_0$ do kolmé roviny (otočení o $\pi/2$),
- **$\pi$-pulz**: překlopí $\vec{m}$ do opačného směru $-\vec{B}_0$ (otočení o $\pi$).
:::

### Precese zemské osy (Chandlerovo kolísání)

Země je díky svému zploštění na pólech přibližně **symetrický setrvačník** s relativním rozdílem hlavních momentů setrvačnosti (v zápiscích použito značení $I_1, I_3$ místo $J_1, J_3$):
$$\frac{I_1 - I_3}{I_1} \approx -\frac{1}{300}.$$
Při rotaci Země s úhlovou rychlostí $\omega_3 = 2\pi \cdot (1\text{ den})^{-1}$ by osa rotace dokonale tuhé Země konala volnou precesi v soustavě Země s úhlovou frekvencí:
$$\Omega = \omega_3\frac{I_1 - I_3}{I_1} \approx -\frac{2\pi}{300}\,\text{den}^{-1},$$
což odpovídá teoretické periodě přibližně **$300\text{ dní}$**.

Ve **skutečnosti** (Chandlerovo kolísání) činí pozorovaná perioda **asi $435\text{ dní}$**; rozdíl je způsoben tím, že Země není dokonale tuhé těleso (roli hraje její pružnost, oceány a atmosféra).
