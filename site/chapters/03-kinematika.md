# Kinematika hmotného bodu

<span class="page-ref">str. 7</span>

Kinematika popisuje geometrii pohybu těles (v nejjednodušším případě hmotných bodů) v závislosti na čase, aniž by se zabývala příčinami pohybu.

## Trajektorie a rychlost

::: {.definice}
**Trajektorie.** Trajektorie je křivka v dvourozměrném (2D) nebo trojrozměrném (3D) prostoru parametrizovaná časem $t$, po které se hmotný bod pohybuje.
:::

Polohu bodu na trajektorii popisuje **polohový vektor** $\vec{r}(t)$ v závislosti na zvolené souřadnicové soustavě:

- **Kartézské souřadnice:**
  $$\vec{r}(t) = \begin{cases} x = x(t), \\ y = y(t), \\ z = z(t). \end{cases}$$
- **Cylindrické (válcové) souřadnice:** $\rho = \rho(t),\; \varphi = \varphi(t),\; z = z(t)$ (v rovině také $r(t)$ místo $\rho(t)$).
- **Sférické (kulové) souřadnice:** $r = r(t),\; \theta = \theta(t),\; \varphi = \varphi(t)$.

### Rychlost

Uvažujme dva body $A$ a $B$ na trajektorii $\vec{r}(t)$ v časech $t_A$ a $t_B$, s časovým rozdílem $\Delta t = t_B - t_A$. Délku oblouku trajektorie mezi body $A$ a $B$ označíme jako **dráhu** $\Delta s_{AB}$.

> **Pozor:** Obecně platí $\Delta s_{AB} \neq |\vec{r}_B - \vec{r}_A|$, protože dráha měří délku zakřivené trajektorie, zatímco $|\vec{r}_B - \vec{r}_A|$ je délka tětivy (velikost posunutí).

<figure class="diagram">
<svg viewBox="0 0 520 230" width="520" height="230" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Trajektorie, polohové vektory r_A a r_B, dráha delta s_AB a jednotkový tečný vektor tau_0">
  <defs>
    <marker id="arr3a-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
    <marker id="arr3a-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/>
    </marker>
    <marker id="arr3a-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/>
    </marker>
  </defs>
  <path d="M 55 150 Q 130 65, 215 70 T 455 95" fill="none" stroke="var(--diagram-muted)" stroke-width="1.6" stroke-dasharray="5,4"/>
  <path d="M 162 82 Q 245 55, 330 78" fill="none" stroke="var(--diagram-accent)" stroke-width="2.8"/>
  <line x1="90" y1="205" x2="160" y2="85" stroke="var(--diagram-stroke)" stroke-width="1.8" marker-end="url(#arr3a-s)"/>
  <line x1="90" y1="205" x2="326" y2="80" stroke="var(--diagram-stroke)" stroke-width="1.8" marker-end="url(#arr3a-s)"/>
  <line x1="162" y1="82" x2="326" y2="78" stroke="var(--diagram-accent3)" stroke-width="1.6" stroke-dasharray="4,3"/>
  <line x1="162" y1="82" x2="225" y2="52" stroke="var(--diagram-accent2)" stroke-width="2.2" marker-end="url(#arr3a-a2)"/>
  <circle cx="90" cy="205" r="3" fill="var(--diagram-stroke)"/>
  <circle cx="162" cy="82" r="4" fill="var(--diagram-accent)"/>
  <circle cx="330" cy="78" r="4" fill="var(--diagram-accent)"/>
  <text x="74" y="218" fill="currentColor" font-size="14" font-style="italic">O</text>
  <text x="108" y="142" fill="currentColor" font-size="14" font-style="italic">r⃗ₐ</text>
  <text x="220" y="156" fill="currentColor" font-size="14" font-style="italic">r⃗ᵦ</text>
  <text x="133" y="75" fill="currentColor" font-size="13">A (tₐ)</text>
  <text x="338" y="74" fill="currentColor" font-size="13">B (tᵦ)</text>
  <text x="242" y="54" fill="var(--diagram-accent)" font-size="13">Δsₐᵦ (dráha)</text>
  <text x="220" y="96" fill="var(--diagram-accent3)" font-size="12">|r⃗ᵦ − r⃗ₐ| = |Δr⃗|</text>
  <text x="190" y="45" fill="var(--diagram-accent2)" font-size="14" font-style="italic">τ⃗₀</text>
  <text x="64" y="128" fill="var(--diagram-muted)" font-size="12" font-style="italic">r⃗(t)</text>
  <text x="355" y="114" fill="var(--diagram-muted)" font-size="12">Δt = tᵦ − tₐ</text>
</svg>
<figcaption>Obr. 3.1: Trajektorie hmotného bodu v čase, polohové vektory $\vec{r}_A, \vec{r}_B$, uražená dráha $\Delta s_{AB}$, velikost posunutí $|\Delta\vec{r}|$ a jednotkový tečný vektor $\vec{\tau}_0$.</figcaption>
</figure>

**Průměrná rychlost** (skalární, vztažená k dráze) je dána podílem

$$\bar{v} = \frac{\Delta s_{AB}}{\Delta t}.$$

Když však přecházíme k limitě $\Delta t \to 0$, přestává být rozdíl mezi délkou oblouku a délkou tětivy podstatný:

$$\Delta s_{AB} \sim |\vec{r}_B - \vec{r}_A| = |\Delta \vec{r}| = |\vec{r}(t + \Delta t) - \vec{r}(t)|.$$

::: {.definice}
**Okamžitá rychlost.** Vektor okamžité rychlosti definujeme jako časovou derivaci polohového vektoru:
$$\vec{v}(t) = \lim_{\Delta t \to 0} \frac{\vec{r}(t + \Delta t) - \vec{r}(t)}{\Delta t} = \frac{\mathrm{d}}{\mathrm{d}t}\vec{r}(t).$$
:::

V kartézských souřadnicích má vektor rychlosti složky

$$\vec{v} = \begin{pmatrix} \mathrm{d}x/\mathrm{d}t \\ \mathrm{d}y/\mathrm{d}t \\ \mathrm{d}z/\mathrm{d}t \end{pmatrix} = \begin{pmatrix} v_x \\ v_y \\ v_z \end{pmatrix},$$

a jeho velikost (okamžitá velikost rychlosti) je rovna časové derivaci dráhy:

$$v = |\vec{v}| = \frac{\mathrm{d}s}{\mathrm{d}t} = \sqrt{v_x^2 + v_y^2 + v_z^2}.$$

Rozměr rychlosti je $[v] = L T^{-1}$, jednotka v soustavě SI je $\mathrm{m\,s^{-1}}$. Uraženou dráhu za čas $t$ pak dostaneme integrací:

$$s(t) = \int_0^t |\vec{v}(t')|\,\mathrm{d}t'.$$

**Tečný vektor k trajektorii** $\vec{\tau}_0$ je jednotkový vektor ve směru okamžité rychlosti:

$$\vec{\tau}_0 = \frac{\vec{v}}{|\vec{v}|}.$$

Pomocí $\vec{\tau}_0$ a $|\vec{v}|$ můžeme snadno klasifikovat základní typy pohybu:

- **Přímočarý pohyb** — nemění se směr, tj. $\vec{\tau}_0 = \text{konst.}$
- **Rovnoměrný pohyb** — nemění se velikost rychlosti, tj. $|\vec{v}| = \text{konst.}$

### Zrychlení

::: {.definice}
**Zrychlení.** Analogicky k rychlosti definujeme vektor zrychlení jako časovou derivaci vektoru rychlosti:
$$\vec{a}(t) = \frac{\mathrm{d}\vec{v}(t)}{\mathrm{d}t} = \frac{\mathrm{d}^2\vec{r}(t)}{\mathrm{d}t^2}.$$
Rozměr zrychlení je $[a] = L T^{-2}$, jednotka v SI je $\mathrm{m\,s^{-2}}$.
:::

::: {.priklad}
**1D harmonický pohyb.** Hmotný bod na pružině koná jednorozměrné harmonické kmity kolem rovnovážné polohy $x_0$:
$$\begin{aligned}
x(t) &= A \sin(\omega t) + x_0, \\
v(t) &= \frac{\mathrm{d}x}{\mathrm{d}t} = \omega A \cos(\omega t), \\
a(t) &= \frac{\mathrm{d}v}{\mathrm{d}t} = \frac{\mathrm{d}^2 x}{\mathrm{d}t^2} = -\omega^2 A \sin(\omega t).
\end{aligned}$$
Zde je $A$ amplituda a $\omega$ úhlová frekvence. V souvislosti s tímto příkladem zavádíme pojem **fázový prostor** (množina všech možných stavů $(x, v)$ systému).
:::

## Pohyb po kružnici a rozklad zrychlení

<span class="page-ref">str. 8</span>

::: {.priklad}
**Rovnoměrný pohyb po kružnici.** V **polárních souřadnicích** v rovině $(x, y)$ je pohyb po kružnici o poloměru $r$ popsán vztahy
$$r(t) = r = \text{konst.}, \qquad \varphi(t) = \omega t = \frac{2\pi}{T} t,$$
kde $T$ je perioda a
$$\omega = \frac{\mathrm{d}\varphi}{\mathrm{d}t}$$
je **úhlová rychlost**.

V kartézských složkách máme
$$x(t) = r\cos(\omega t), \qquad y(t) = r\sin(\omega t),$$
tedy polohový vektor, rychlost a zrychlení jsou postupně
$$\begin{aligned}
\vec{r}(t) &= r\bigl(\cos(\omega t),\; \sin(\omega t)\bigr), \\
\vec{v}(t) &= \omega r\bigl(-\sin(\omega t),\; \cos(\omega t)\bigr), \\
\vec{a}(t) &= -\omega^2 r\bigl(\cos(\omega t),\; \sin(\omega t)\bigr) = -\omega^2 \vec{r}(t).
\end{aligned}$$
S využitím identity $\cos^2\alpha + \sin^2\alpha = 1$ dostáváme velikosti
$$v = |\vec{v}| = \omega r, \qquad a = |\vec{a}| = \omega^2 r = \frac{v^2}{r}.$$
Vektor $\vec{a}$ míří do středu kružnice — jde o **dostředivé zrychlení** (normálové zrychlení).
:::

::: {.poznamka}
**Poznámka k rukopisu.** Na str. 8 je u vztahu $a = v^2/r$ v poznámkách omylem uvedeno *„odstředivá rychlost“* — správný fyzikální pojem je **dostředivé zrychlení**, protože vektor $\vec{a} = -\omega^2\vec{r}$ směřuje do středu kružnice a má rozměr zrychlení.
:::

### Tečné a normálové zrychlení

Pro obecný pohyb po křivce je užitečné rozložit vektor zrychlení $\vec{a}$ na složku rovnoběžnou s rychlostí a složku k ní kolmou:

- **Tečné zrychlení** $\vec{a}_t$ je projekce $\vec{a}$ do směru okamžité rychlosti $\vec{v}$ (udává změnu velikosti rychlosti):
  $$\vec{a}_t = \left(\frac{\vec{a}\cdot\vec{v}}{v}\right)\frac{\vec{v}}{v} = (\vec{a}\cdot\vec{\tau}_0)\,\vec{\tau}_0.$$
- **Normálové zrychlení** $\vec{a}_n$ je zbytková složka kolmá k $\vec{v}$ (udává zakřivení dráhy):
  $$\vec{a}_n = \vec{a} - \vec{a}_t.$$
  Pro pohyb po kružnici o poloměru $R$ směřuje $\vec{a}_n$ do středu zakřivení (ve směru $-\vec{R}$), tedy je dáno projekcí na směr polohového vektoru:
  $$\vec{a}_n = \left(\frac{\vec{a}\cdot\vec{R}}{R}\right)\frac{\vec{R}}{R}.$$
  Pro obecnou křivku lze v každém bodě definovat oskulační kružnici a **poloměr křivosti** $R$ (pak $|\vec{a}_n| = v^2 / R$). Složitější trajektorie lze snadno numericky analyzovat a vizualizovat v přiložených Jupyter notebookech.

<figure class="diagram">
<svg viewBox="0 0 540 245" width="540" height="245" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Rozklad zrychlení na tečnou a normálovou složku a polární bázové vektory">
  <defs>
    <marker id="arr3b-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
    <marker id="arr3b-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/>
    </marker>
    <marker id="arr3b-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/>
    </marker>
    <marker id="arr3b-a3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent3)"/>
    </marker>
  </defs>
  <text x="14" y="22" fill="var(--diagram-muted)" font-size="12" font-weight="600">a) Rozklad zrychlení na křivce</text>
  <path d="M 25 185 Q 95 45, 250 115" fill="none" stroke="var(--diagram-muted)" stroke-width="1.8"/>
  <circle cx="132" cy="116" r="68" fill="none" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3,4" opacity="0.65"/>
  <line x1="115" y1="88" x2="188" y2="70" stroke="var(--diagram-stroke)" stroke-width="1.8" marker-end="url(#arr3b-s)"/>
  <line x1="115" y1="88" x2="173" y2="74" stroke="var(--diagram-accent2)" stroke-width="2.4" marker-end="url(#arr3b-a2)"/>
  <line x1="115" y1="88" x2="132" y2="152" stroke="var(--diagram-accent3)" stroke-width="2.4" marker-end="url(#arr3b-a3)"/>
  <line x1="115" y1="88" x2="189" y2="138" stroke="var(--diagram-accent)" stroke-width="2.4" marker-end="url(#arr3b-a)"/>
  <line x1="173" y1="74" x2="189" y2="138" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3,3"/>
  <line x1="132" y1="152" x2="189" y2="138" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3,3"/>
  <circle cx="115" cy="88" r="4" fill="var(--diagram-stroke)"/>
  <text x="188" y="65" fill="currentColor" font-size="13" font-style="italic">v⃗</text>
  <text x="148" y="67" fill="var(--diagram-accent2)" font-size="13" font-style="italic">a⃗ₜ</text>
  <text x="108" y="160" fill="var(--diagram-accent3)" font-size="13" font-style="italic">a⃗ₙ</text>
  <text x="195" y="143" fill="var(--diagram-accent)" font-size="14" font-style="italic">a⃗</text>
  <text x="48" y="196" fill="var(--diagram-muted)" font-size="11">oskulační kružnice (R)</text>
  <line x1="278" y1="16" x2="278" y2="230" stroke="var(--diagram-muted)" stroke-width="1" opacity="0.4"/>
  <text x="296" y="22" fill="var(--diagram-muted)" font-size="12" font-weight="600">b) Pohyb po kružnici (polární souř.)</text>
  <line x1="305" y1="145" x2="515" y2="145" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr3b-s)"/>
  <line x1="395" y1="228" x2="395" y2="38" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr3b-s)"/>
  <circle cx="395" cy="145" r="72" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
  <line x1="395" y1="145" x2="452" y2="100" stroke="var(--diagram-stroke)" stroke-width="2" marker-end="url(#arr3b-s)"/>
  <line x1="452" y1="100" x2="486" y2="73" stroke="var(--diagram-accent2)" stroke-width="2.2" marker-end="url(#arr3b-a2)"/>
  <line x1="452" y1="100" x2="424" y2="64" stroke="var(--diagram-accent3)" stroke-width="2.2" marker-end="url(#arr3b-a3)"/>
  <line x1="452" y1="100" x2="412" y2="132" stroke="var(--diagram-accent)" stroke-width="2.2" marker-end="url(#arr3b-a)"/>
  <path d="M 424 145 A 29 29 0 0 0 417 126" fill="none" stroke="var(--diagram-accent)" stroke-width="1.4"/>
  <text x="427" y="136" fill="var(--diagram-accent)" font-size="13" font-style="italic">φ</text>
  <text x="519" y="150" fill="currentColor" font-size="13" font-style="italic">x</text>
  <text x="383" y="42" fill="currentColor" font-size="13" font-style="italic">y</text>
  <text x="415" y="114" fill="currentColor" font-size="13" font-style="italic">r⃗(t)</text>
  <text x="488" y="70" fill="var(--diagram-accent2)" font-size="13" font-style="italic">êᵣ</text>
  <text x="405" y="61" fill="var(--diagram-accent3)" font-size="13" font-style="italic">ê_φ</text>
  <text x="421" y="140" fill="var(--diagram-accent)" font-size="11" font-style="italic">a⃗</text>
  <circle cx="452" cy="100" r="3.5" fill="var(--diagram-stroke)"/>
</svg>
<figcaption>Obr. 3.2: a) Rozklad zrychlení $\vec{a} = \vec{a}_t + \vec{a}_n$ na obecné zakřivené trajektorii. b) Polární souřadnice $(r, \varphi)$ a lokální ortonormální báze $(\hat{e}_r, \hat{e}_\varphi)$ při rovnoměrném pohybu po kružnici, kdy $\vec{a}$ míří do středu.</figcaption>
</figure>

::: {.poznamka}
**Otázka z přednášky.** *Jaký je rozměr fázového prostoru?* $\Longleftrightarrow$ *Kolik nezávislých čísel potřebujeme k přesnému určení pohybového stavu?* Pro jeden hmotný bod v $d$-rozměrném prostoru potřebujeme $d$ souřadnic a $d$ složek rychlosti (nebo hybnosti), celkem tedy $2d$ čísel (v 1D jsou to 2 čísla: $(x, v)$, ve 3D pak 6 čísel).
:::

## Obloukový element a objemový element

V obecných ortogonálních křivočarých souřadnicích $(q_1, q_2, q_3)$ má infinitezimální **obloukový element** $\mathrm{d}s$ tvar

$$\mathrm{d}s^2 = h_1^2\,\mathrm{d}q_1^2 + h_2^2\,\mathrm{d}q_2^2 + h_3^2\,\mathrm{d}q_3^2 = \mathrm{d}s_1^2 + \mathrm{d}s_2^2 + \mathrm{d}s_3^2,$$

kde $h_1, h_2, h_3$ jsou **Laméovy koeficienty** (škálové faktory):

| Soustava | Obloukový element $\mathrm{d}s^2$ | Laméovy koeficienty |
| --- | --- | --- |
| Kartézské $(x, y, z)$ | $\mathrm{d}x^2 + \mathrm{d}y^2 + \mathrm{d}z^2$ | $h_1 = h_2 = h_3 = 1$ |
| Cylindrické $(r, \varphi, z)$ | $\mathrm{d}r^2 + (r\,\mathrm{d}\varphi)^2 + \mathrm{d}z^2$ | $h_r = 1,\; h_\varphi = r,\; h_z = 1$ |
| Sférické $(r, \theta, \varphi)$ | $\mathrm{d}r^2 + (r\,\mathrm{d}\theta)^2 + (r\sin\theta\,\mathrm{d}\varphi)^2$ | $h_r = 1,\; h_\theta = r,\; h_\varphi = r\sin\theta$ |

Ze složek obloukového elementu okamžitě plyne:

- **Objemový element:** $\mathrm{d}V = \mathrm{d}s_1\,\mathrm{d}s_2\,\mathrm{d}s_3$ (ve sférických souřadnicích $\mathrm{d}V = r^2\sin\theta\,\mathrm{d}r\,\mathrm{d}\theta\,\mathrm{d}\varphi$, kde hrany elementu mají délky $\mathrm{d}r$, $r\,\mathrm{d}\theta$ a $r\sin\theta\,\mathrm{d}\varphi$).
- **Element plochy na povrchu sféry** (o poloměru $r$):
  $$\mathrm{d}S = \mathrm{d}s_\varphi\,\mathrm{d}s_\theta = r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi.$$
- **Prostorový úhel:**
  $$\mathrm{d}\Omega = \frac{\mathrm{d}S}{r^2} = \sin\theta\,\mathrm{d}\theta\,\mathrm{d}\varphi.$$

## Úhlová rychlost v obecném směru

<span class="page-ref">str. 9</span>

Pro otáčivý pohyb kolem libovolné osy v prostoru zavádíme **vektor úhlové rychlosti** $\vec{\omega}$ (směřující podél osy rotace podle pravidla pravé ruky) o velikosti

$$|\vec{\omega}| = \frac{\mathrm{d}\varphi}{\mathrm{d}t},$$

a **vektor úhlového zrychlení**

$$\vec{\varepsilon} = \frac{\mathrm{d}\vec{\omega}}{\mathrm{d}t}.$$

Rychlost bodu s polohovým vektorem $\vec{r}(t)$ (vzhledem k bodu ležícímu na ose otáčení) je dána vektorovým součinem

$$\vec{v}(t) = \vec{\omega}(t) \times \vec{r}(t)$$

(s počáteční polohou $\vec{r}(t=0) = \vec{r}_0$).

<figure class="diagram">
<svg viewBox="0 0 460 225" width="460" height="225" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Vektor úhlové rychlosti omega, polohový vektor r(t) a rychlost v = omega x r">
  <defs>
    <marker id="arr3c-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
    <marker id="arr3c-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/>
    </marker>
    <marker id="arr3c-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/>
    </marker>
  </defs>
  <g transform="rotate(14, 210, 128)">
    <ellipse cx="210" cy="128" rx="115" ry="34" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
    <line x1="210" y1="128" x2="210" y2="28" stroke="var(--diagram-accent)" stroke-width="2.5" marker-end="url(#arr3c-a)"/>
    <line x1="210" y1="128" x2="210" y2="178" stroke="var(--diagram-muted)" stroke-width="1.2" stroke-dasharray="4,3"/>
    <path d="M 193 66 A 18 7 0 1 0 227 66" fill="none" stroke="var(--diagram-accent)" stroke-width="1.5" marker-end="url(#arr3c-a)"/>
    <line x1="210" y1="172" x2="310" y2="140" stroke="var(--diagram-stroke)" stroke-width="1.8" marker-end="url(#arr3c-s)"/>
    <line x1="210" y1="128" x2="309" y2="138" stroke="var(--diagram-muted)" stroke-width="1.3" stroke-dasharray="4,3"/>
    <line x1="312" y1="139" x2="312" y2="85" stroke="var(--diagram-accent2)" stroke-width="2.3" marker-end="url(#arr3c-a2)"/>
    <path d="M 244 132 A 34 10 0 0 1 236 140" fill="none" stroke="var(--diagram-accent2)" stroke-width="1.3"/>
    <circle cx="210" cy="172" r="3" fill="var(--diagram-stroke)"/>
    <circle cx="312" cy="139" r="3.8" fill="var(--diagram-accent2)"/>
  </g>
  <text x="235" y="34" fill="var(--diagram-accent)" font-size="15" font-style="italic">ω⃗</text>
  <text x="255" y="182" fill="currentColor" font-size="13" font-style="italic">r⃗(t)</text>
  <text x="322" y="128" fill="var(--diagram-accent2)" font-size="14" font-style="italic">v⃗ = ω⃗ × r⃗</text>
  <text x="191" y="183" fill="currentColor" font-size="12" font-style="italic">O</text>
  <text x="241" y="148" fill="var(--diagram-accent2)" font-size="12" font-style="italic">φ</text>
  <text x="36" y="112" fill="var(--diagram-muted)" font-size="12">kružnice v rovině</text>
  <text x="36" y="128" fill="var(--diagram-muted)" font-size="12">kolmé na ω⃗</text>
</svg>
<figcaption>Obr. 3.3: Obecný vektor úhlové rychlosti $\vec{\omega}$ a tangenciální rychlost $\vec{v} = \vec{\omega} \times \vec{r}$ (směr určuje pravidlo pravé ruky).</figcaption>
</figure>

Derivováním vztahu $\vec{v} = \vec{\omega} \times \vec{r}$ podle času dostáváme obecný výraz pro zrychlení:

$$\begin{aligned}
\vec{a} = \frac{\mathrm{d}\vec{v}}{\mathrm{d}t} &= \frac{\mathrm{d}}{\mathrm{d}t}(\vec{\omega} \times \vec{r}) = \frac{\mathrm{d}\vec{\omega}}{\mathrm{d}t}\times\vec{r} + \vec{\omega}\times\frac{\mathrm{d}\vec{r}}{\mathrm{d}t} \\
&= \underbrace{\vec{\varepsilon}\times\vec{r}}_{\vec{a}_t \text{ (pokud }\vec{\varepsilon}\parallel\vec{\omega}\text{)}} + \underbrace{\vec{\omega}\times\vec{v}}_{\vec{a}_n}.
\end{aligned}$$

Význam obou členů:

- Člen $\vec{\omega} \times \vec{v}$ je vždy kolmý na $\vec{v}$ a míří dovnitř (do osy rotace podle pravidla pravé ruky) — jde o **dostředivé (normálové) zrychlení**.
- Člen $\vec{\varepsilon} \times \vec{r}$ představuje **tečné zrychlení** $\vec{a}_t$, pokud se nemění směr osy rotace ($\vec{\varepsilon} \parallel \vec{\omega}$).

## Získání dráhy integrací rychlosti

Původně jsme definovali rychlost (a její velikost) přes infinitezimálně malé úseky dráhy. Jak ale ze známé rychlosti $\vec{v}(t)$ získat zpět uraženou dráhu? **Integrací**!

Rozdělíme-li trajektorii na $N$ krátkých úseků délky $\Delta s_i \approx \bar{v}_i\,\Delta t$, je celková dráha

$$s = \sum_{i=1}^{N} \Delta s_i = \sum_{i=1}^{N} \bar{v}_i\,\Delta t \;\xrightarrow{\Delta t \to 0,\; N \to \infty}\; s(t) = \int_0^t v(t')\,\mathrm{d}t',$$

kde $v(t') = |\vec{v}(t')| = \sqrt{v_x^2 + v_y^2 + v_z^2}$.

> **Důležité rozlišení:** Vektorový integrál $\int_0^t \vec{v}(t')\,\mathrm{d}t' = \vec{r}(t) - \vec{r}(0)$ **není totéž jako dráha** $s(t)$! Dává pouze vektor posunutí (přímou spojnici počátečního a koncového bodu).

::: {.priklad}
**Dráha při pohybu po kružnici za jednu periodu.**
Pro rovnoměrný pohyb po kružnici máme:
$$\begin{aligned}
x(t) &= r\cos(\omega t), & y(t) &= r\sin(\omega t), \\
v_x &= -\omega r\sin(\omega t), & v_y &= \omega r\cos(\omega t).
\end{aligned}$$
Velikost rychlosti je konstantní,
$$v = \sqrt{v_x^2 + v_y^2} = \omega r,$$
a perioda je $T = \frac{2\pi}{\omega}$. Integrací za jednu periodu dostáváme obvod kružnice:
$$s = \int_0^T \omega r\,\mathrm{d}t = \omega r T = \omega r \frac{2\pi}{\omega} = 2\pi r.$$
(Naproti tomu vektorový integrál $\int_0^T \vec{v}(t)\,\mathrm{d}t = \vec{0}$, protože se bod vrátí do výchozí polohy.)
:::

## Doprovodné Jupyter notebooky

- [`03_kinematika.ipynb`](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/03_kinematika.ipynb) — trajektorie, rychlost, zrychlení a jeho rozklad na tečnou a normálovou složku
- [`04_rotacni_pohyb.ipynb`](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/04_rotacni_pohyb.ipynb) — pohyb po kružnici a úhlová rychlost ve 3D
