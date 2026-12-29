# Mechanika kontinua a pružnost

<span class="page-ref">str. 47</span>

Souvislý (kontinuální) systém se pod působením vnějších sil **deformuje** (tuhé látky) nebo **teče** (tekutiny). Síly působící na kontinuum dělíme na dva typy:

- **Objemové síly** — působí na každý objemový element tělesa (např. gravitace, ale i zdánlivé síly jako odstředivá síla). Jejich hustotu značíme $\vec{G}$, takže celková objemová síla na těleso o objemu $V$ je $\vec{P} = \int_V \vec{G}\,\mathrm{d}V$.
- **Plošné síly** — působí na povrch tělesa nebo na myšlené vnitřní řezy (tlak, tah a smyk).

## Deformace kontinua a tenzor napětí

Při deformaci vznikají v tělese **vnitřní napětí**, která se snaží uvést těleso zpět do původního tvaru. Napětí na elementu plochy $\mathrm{d}S$ definujeme jako sílu vztaženou na jednotku plochy:

$$\vec{\sigma} = \frac{\mathrm{d}\vec{F}}{\mathrm{d}S}$$

Rozkládáme jej na složku kolmou k uvažované ploše (**normálové napětí** — tlak a tah) a složku ležící v rovině plochy (**tečné / smykové napětí**):

$$\vec{\sigma}_n = \frac{\mathrm{d}\vec{F}_n}{\mathrm{d}S}, \qquad \vec{\sigma}_t = \frac{\mathrm{d}\vec{F}_t}{\mathrm{d}S}$$

::: {.definice}
**Tenzor napětí.** Uvažujme v tělese myšlenou krychli orientovanou podél kartézských os $x, y, z$. Na stěně kolmé k ose $x$ působí vektor napětí $\vec{\sigma}_x$, obdobně na stěnách kolmých k osám $y$ a $z$ působí vektory $\vec{\sigma}_y$ a $\vec{\sigma}_z$. Jejich složky tvoří **tenzor napětí** $\sigma_{ij}$:
$$\vec{\sigma}_x = (\sigma_{xx},\, \sigma_{xy},\, \sigma_{xz})$$
$$\vec{\sigma}_y = (\sigma_{yx},\, \sigma_{yy},\, \sigma_{yz})$$
$$\vec{\sigma}_z = (\sigma_{zx},\, \sigma_{zy},\, \sigma_{zz})$$
První index určuje orientaci plochy (směr její normály) a druhý směr složky síly. Diagonální prvky $\sigma_{xx}, \sigma_{yy}, \sigma_{zz}$ jsou normálová napětí (kladná pro tah, záporná pro tlak), mimodiagonální prvky jsou smyková napětí.
:::

<figure class="diagram">
<svg viewBox="0 0 640 270" width="640" height="270" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Infinitezimální krychle se složkami tenzoru napětí a Cauchyův čtyřstěn">
<defs>
<marker id="arr-stress" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
<marker id="arr-shear" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/></marker>
<marker id="arr-axis" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-muted)"/></marker>
<marker id="arr-norm" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent3)"/></marker>
</defs>
<!-- Left: Stress cube -->
<g transform="translate(20,10)">
<text x="130" y="16" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Složky tenzoru napětí na krychli</text>
<!-- Back edges -->
<line x1="95" y1="80" x2="95" y2="170" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="95" y1="170" x2="185" y2="170" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4 3"/>
<line x1="95" y1="170" x2="55" y2="205" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4 3"/>
<!-- Front, top, right faces -->
<polygon points="55,115 145,115 145,205 55,205" fill="var(--diagram-accent)" fill-opacity="0.06" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
<polygon points="55,115 95,80 185,80 145,115" fill="var(--diagram-accent)" fill-opacity="0.10" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
<polygon points="145,115 185,80 185,170 145,205" fill="var(--diagram-accent)" fill-opacity="0.08" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
<!-- Axes -->
<line x1="55" y1="205" x2="18" y2="237" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr-axis)"/>
<text x="10" y="246" font-size="12" font-style="italic" fill="var(--diagram-muted)">x</text>
<line x1="185" y1="170" x2="235" y2="170" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr-axis)"/>
<text x="240" y="174" font-size="12" font-style="italic" fill="var(--diagram-muted)">y</text>
<line x1="95" y1="80" x2="95" y2="38" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr-axis)"/>
<text x="86" y="34" font-size="12" font-style="italic" fill="var(--diagram-muted)">z</text>
<!-- Front face (x-face) arrows -->
<line x1="100" y1="160" x2="72" y2="185" stroke="var(--diagram-accent)" stroke-width="1.8" marker-end="url(#arr-stress)"/>
<text x="58" y="198" font-size="11" font-weight="600" fill="var(--diagram-accent)">σₓₓ</text>
<line x1="100" y1="160" x2="136" y2="160" stroke="var(--diagram-accent2)" stroke-width="1.6" marker-end="url(#arr-shear)"/>
<text x="122" y="153" font-size="11" fill="var(--diagram-accent2)">σₓᵧ</text>
<line x1="100" y1="160" x2="100" y2="124" stroke="var(--diagram-accent2)" stroke-width="1.6" marker-end="url(#arr-shear)"/>
<text x="105" y="132" font-size="11" fill="var(--diagram-accent2)">σₓ𝓏</text>
<!-- Top face (z-face) arrows -->
<line x1="120" y1="98" x2="120" y2="54" stroke="var(--diagram-accent)" stroke-width="1.8" marker-end="url(#arr-stress)"/>
<text x="126" y="60" font-size="11" font-weight="600" fill="var(--diagram-accent)">σ𝓏𝓏</text>
<line x1="120" y1="98" x2="156" y2="98" stroke="var(--diagram-accent2)" stroke-width="1.6" marker-end="url(#arr-shear)"/>
<text x="148" y="92" font-size="11" fill="var(--diagram-accent2)">σ𝓏ᵧ</text>
<line x1="120" y1="98" x2="96" y2="112" stroke="var(--diagram-accent2)" stroke-width="1.6" marker-end="url(#arr-shear)"/>
<text x="72" y="106" font-size="11" fill="var(--diagram-accent2)">σ𝓏ₓ</text>
<!-- Right face (y-face) arrows -->
<line x1="165" y1="143" x2="215" y2="143" stroke="var(--diagram-accent)" stroke-width="1.8" marker-end="url(#arr-stress)"/>
<text x="206" y="135" font-size="11" font-weight="600" fill="var(--diagram-accent)">σᵧᵧ</text>
<line x1="165" y1="143" x2="165" y2="108" stroke="var(--diagram-accent2)" stroke-width="1.6" marker-end="url(#arr-shear)"/>
<text x="170" y="114" font-size="11" fill="var(--diagram-accent2)">σᵧ𝓏</text>
<line x1="165" y1="143" x2="148" y2="162" stroke="var(--diagram-accent2)" stroke-width="1.6" marker-end="url(#arr-shear)"/>
<text x="153" y="176" font-size="11" fill="var(--diagram-accent2)">σᵧₓ</text>
</g>
<!-- Right: Cauchy tetrahedron -->
<g transform="translate(340,10)">
<text x="135" y="16" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Cauchyův čtyřstěn</text>
<!-- Axes -->
<line x1="90" y1="165" x2="25" y2="225" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr-axis)"/>
<text x="15" y="232" font-size="12" font-style="italic" fill="var(--diagram-muted)">x</text>
<line x1="90" y1="165" x2="230" y2="165" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr-axis)"/>
<text x="236" y="169" font-size="12" font-style="italic" fill="var(--diagram-muted)">y</text>
<line x1="90" y1="165" x2="90" y2="42" stroke="var(--diagram-muted)" stroke-width="1.2" marker-end="url(#arr-axis)"/>
<text x="80" y="38" font-size="12" font-style="italic" fill="var(--diagram-muted)">z</text>
<!-- Hidden back edges -->
<line x1="90" y1="165" x2="50" y2="202" stroke="var(--diagram-stroke)" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="90" y1="165" x2="188" y2="165" stroke="var(--diagram-stroke)" stroke-width="1.3" stroke-dasharray="4 3"/>
<line x1="90" y1="165" x2="90" y2="75" stroke="var(--diagram-stroke)" stroke-width="1.3" stroke-dasharray="4 3"/>
<!-- Oblique face dS -->
<polygon points="50,202 188,165 90,75" fill="var(--diagram-accent3)" fill-opacity="0.14" stroke="var(--diagram-stroke)" stroke-width="1.7"/>
<!-- Labels for intercepts -->
<text x="36" y="200" font-size="11" fill="currentColor">dx</text>
<text x="184" y="182" font-size="11" fill="currentColor">dy</text>
<text x="72" y="78" font-size="11" fill="currentColor">dz</text>
<!-- Area labels -->
<text x="58" y="150" font-size="10.5" fill="var(--diagram-muted)">dSᵧ</text>
<text x="108" y="190" font-size="10.5" fill="var(--diagram-muted)">dS𝓏</text>
<text x="102" y="128" font-size="10.5" fill="var(--diagram-muted)">dSₓ</text>
<text x="135" y="138" font-size="11" font-weight="600" fill="var(--diagram-accent3)">dS</text>
<!-- Normal vector -->
<line x1="115" y1="145" x2="165" y2="102" stroke="var(--diagram-accent3)" stroke-width="2" marker-end="url(#arr-norm)"/>
<text x="169" y="99" font-size="12" font-weight="600" fill="var(--diagram-accent3)">ν⃗ (|ν⃗| = 1)</text>
<!-- Equilibrium label -->
<text x="135" y="242" text-anchor="middle" font-size="11" fill="currentColor">σ⃗ᵥ dS = σ⃗ₓ dSₓ + σ⃗ᵧ dSᵧ + σ⃗𝓏 dS𝓏</text>
</g>
</svg>
<figcaption>Složky tenzoru napětí na elementární krychli (vlevo; modře normálová napětí, zeleně/oranžově smyková napětí) a Cauchyův čtyřstěn pro výpočet napětí na obecně orientované ploše s normálou $\vec{\nu}$ (vpravo).</figcaption>
</figure>

### Síla v obecném směru (Cauchyův vztah)

Vyřízněme z kontinua infinitezimální čtyřstěn s hranami $\mathrm{d}x, \mathrm{d}y, \mathrm{d}z$ podél souřadných os a šikmou stěnou o obsahu $\mathrm{d}S$ s vnějším jednotkovým normálovým vektorem $\vec{\nu}$ ($|\vec{\nu}| = 1$). Vektorová plocha šikmé stěny je dána vektorovým součinem dvou jejích hran:

$$\mathrm{d}\vec{S} = \mathrm{d}S\,\vec{\nu} = \frac{1}{2}(-\mathrm{d}x, \mathrm{d}y, 0) \times (-\mathrm{d}x, 0, \mathrm{d}z) = \frac{1}{2}(\mathrm{d}y\,\mathrm{d}z,\, \mathrm{d}x\,\mathrm{d}z,\, \mathrm{d}x\,\mathrm{d}y)$$

Jednotkový normálový vektor tedy má tvar:

$$\vec{\nu} = \frac{1}{\sqrt{\dfrac{1}{\mathrm{d}x^2} + \dfrac{1}{\mathrm{d}y^2} + \dfrac{1}{\mathrm{d}z^2}}}\left(\frac{1}{\mathrm{d}x},\, \frac{1}{\mathrm{d}y},\, \frac{1}{\mathrm{d}z}\right)$$

Průměty šikmé stěny do souřadných rovin jsou $\mathrm{d}S_k = \mathrm{d}S\,\nu_k$. Z podmínky silové rovnováhy čtyřstěnu (objemové síly jsou řádu $\mathrm{d}V \propto \mathrm{d}l^3$ a v limitě vymizí rychleji než plošné síly $\propto \mathrm{d}l^2$) dostáváme:

$$\vec{\sigma}_\nu\,\mathrm{d}S = \vec{\sigma}_x\,\mathrm{d}S_x + \vec{\sigma}_y\,\mathrm{d}S_y + \vec{\sigma}_z\,\mathrm{d}S_z$$

Po vydělení $\mathrm{d}S$ plyne **Cauchyův vztah**:

$$\vec{\sigma}_\nu = \vec{\sigma}_x\,\nu_x + \vec{\sigma}_y\,\nu_y + \vec{\sigma}_z\,\nu_z, \qquad \text{ve složkách } \sigma_{\nu,i} = \sum_k \sigma_{ik}\,\nu_k$$

::: {.veta}
**Symetrie tenzoru napětí.** Z podmínky rovnováhy momentů sil působících na infinitezimální krychli (jinak by elementární krychle získala nekonečné úhlové zrychlení) plyne, že tenzor napětí je symetrický:
$$\sigma_{ik} = \sigma_{ki}$$
Má tedy pouze 6 nezávislých složek místo 9.
:::

---

<span class="page-ref">str. 48</span>

### Hlavní směry napětí

Podobně jako u tenzoru setrvačnosti $I_{ik}$ existují i pro symetrický tenzor napětí $\sigma_{ik}$ tři vzájemně kolmé směry $\vec{\nu}$, v nichž je vektor napětí rovnoběžný s normálou (tzn. napětí je čistě normálové, smykové složky mizí):

$$\sigma_{ik}\,\nu_k = \sigma_\nu\,\nu_i$$

Tato homogenní soustava má netriviální řešení právě tehdy, když je determinant nulový:

$$\begin{vmatrix}
\sigma_{xx} - \sigma & \sigma_{xy} & \sigma_{xz} \\
\sigma_{xy} & \sigma_{yy} - \sigma & \sigma_{yz} \\
\sigma_{xz} & \sigma_{yz} & \sigma_{zz} - \sigma
\end{vmatrix} = 0$$

Rozvinutím determinantu dostaneme charakteristický polynom 3. stupně v $\sigma$. Jeho tři reálné kořeny $\sigma_1, \sigma_2, \sigma_3$ nazýváme **hlavní napětí**. Odpovídající vlastní vektory $\vec{\nu}_1, \vec{\nu}_2, \vec{\nu}_3$ (jednoznačně určené až na orientaci) určují **hlavní směry napětí** a k nim kolmé roviny jsou **hlavní roviny napětí**.

## Popis deformace

Označme polohu bodu tělesa před deformací $\vec{r}$ a po deformaci $\vec{r}'$. **Vektor posunutí** je definován jako:

$$\vec{u} = \vec{r}' - \vec{r}$$

Pro relativní prodloužení krátké úsečky původní délky $l_{x0}$ (která se prodloužila na $l_x$) podél osy $x$ platí:

$$\varepsilon_{xx} = \frac{l_x - l_{x0}}{l_{x0}} = \frac{u_x(x+\mathrm{d}x) - u_x(x)}{\mathrm{d}x} = \frac{\partial u_x}{\partial x}$$

Obdobně definujeme $\varepsilon_{yy} = \frac{\partial u_y}{\partial y}$ a $\varepsilon_{zz} = \frac{\partial u_z}{\partial z}$.

Pro **smykové komponenty** posunuje změna $u_x(y)$ svislou hranu o úhel $\alpha$, takže platí $\frac{\partial u_x}{\partial y} = \tan\alpha \approx \alpha$.

Všechny první derivace posunutí skládáme do **tenzoru gradientu posunutí**:

$$(\nabla\vec{u})_{ij} = \frac{\partial u_i}{\partial x_j}$$

Tuto matici lze jednoznačně rozložit na symetrickou část (čistá deformace) a antisymetrickou část (infinitesimální rotace jako tuhé těleso). Protože samotné pootočení tělesa bez změny tvaru nechceme považovat za deformaci, provádíme symetrizaci:

::: {.definice}
**Tenzor malých deformací a tenzor rotace.**
- Symetrický **tenzor malých deformací** ($\varepsilon_{ij} = \varepsilon_{ji}$):
  $$\varepsilon_{ij} = \frac{1}{2}\left(\frac{\partial u_i}{\partial x_j} + \frac{\partial u_j}{\partial x_i}\right)$$
- Antisymetrický **tenzor rotace**:
  $$\Omega_{ij} = \frac{\partial u_i}{\partial x_j} - \frac{\partial u_j}{\partial x_i}$$
  (V některých učebnicích se zavádí s faktorem $\frac{1}{2}$.) Příslušný vektor rotace souvisí s rotací pole posunutí:
  $$\Omega_i = \sum_{j,k} \epsilon_{ijk}\,\frac{\partial u_k}{\partial x_j} = (\nabla \times \vec{u})_i$$
:::

::: {.poznamka}
V rukopise na str. 48 je pořadí indexů u vektoru rotace zapsáno jako $\Omega_i = \sum_{jk} \epsilon_{ijk}\frac{\partial u_j}{\partial x_k}$, což se od standardního značení $(\nabla\times\vec{u})_i$ liší pouze celkovým znaménkem.
:::

Obecně tenzor $\varepsilon_{ij}(\vec{r})$ závisí na poloze. Pokud je $\varepsilon_{ij}$ konstantní v celém tělese (tedy $u_k = \sum_i \varepsilon_{ki} r_i$), mluvíme o **homogenní deformaci**.

Časovou derivací tenzoru deformace dostáváme **tenzor rychlosti deformace** (významný zejména v mechanice tekutin):

$$D_{ij} = \frac{\partial \varepsilon_{ij}}{\partial t} = \frac{1}{2}\left(\frac{\partial v_i}{\partial x_j} + \frac{\partial v_j}{\partial x_i}\right)$$

---

<span class="page-ref">str. 49</span>

## Pohybová rovnice kontinua

Vyřízněme uvnitř kontinua malý kvádr o hranách $\mathrm{d}x, \mathrm{d}y, \mathrm{d}z$ a objemu $\mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z$. Kromě povrchových napětí na něj působí objemová síla o hustotě $\vec{G}$. Výsledná síla ve směru osy $x$ je dána rozdíly napětí na protilehlých stěnách plus objemovou silou:

$$\begin{aligned}
F_x &= \left[\sigma_{xx}(\mathrm{d}x) - \sigma_{xx}(0)\right]\mathrm{d}y\,\mathrm{d}z \\
    &\quad + \left[\sigma_{yx}(\mathrm{d}y) - \sigma_{yx}(0)\right]\mathrm{d}x\,\mathrm{d}z \\
    &\quad + \left[\sigma_{zx}(\mathrm{d}z) - \sigma_{zx}(0)\right]\mathrm{d}x\,\mathrm{d}y \\
    &\quad + G_x\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z
\end{aligned}$$

Po vydělení objemem $\mathrm{d}V$ a přechodu k limitě dostáváme hustotu síly:

$$\frac{1}{\mathrm{d}V} F_x = \frac{\partial \sigma_{xx}}{\partial x} + \frac{\partial \sigma_{yx}}{\partial y} + \frac{\partial \sigma_{zx}}{\partial z} + G_x$$

Obecně pro libovolnou složku $i$ (s využitím symetrie $\sigma_{ik} = \sigma_{ki}$):

$$\frac{1}{\mathrm{d}V} F_i = \sum_k \frac{\partial \sigma_{ik}}{\partial x_k} + G_i$$

::: {.veta}
**Rovnice rovnováhy a pohybová rovnice kontinua.**
- Ve **statické rovnováze** ($\vec{F} = 0$) platí:
  $$\sum_k \frac{\partial \sigma_{ik}}{\partial x_k} + G_i = 0 \qquad \forall i$$
- Pro **časový průběh deformace** (Newtonův 2. zákon $\mathrm{d}m\,\frac{\partial^2 u_i}{\partial t^2} = F_i$, vydělený objemem $\mathrm{d}V$):
  $$\rho\,\frac{\partial^2 u_i}{\partial t^2} = \sum_k \frac{\partial \sigma_{ik}}{\partial x_k} + G_i$$
  Aby deformace nerostla do nekonečna, musí ji zastavit vnitřní reakce materiálu — například pružnost. Úlohu uzavírají **okrajové podmínky**, tj. předepsané hodnoty napětí $\sigma_{ij}$ (nebo posunutí) na povrchu tělesa.
:::

## Hookeův zákon a materiálové konstanty

Pro jednoosý tah (nebo tlak) tyče původní délky $l_0$ a průřezu $S$ působí normálové napětí $\sigma_n = \frac{F}{S}$ (v tahu $\sigma_n > 0$, v tlaku $\sigma_n < 0$). Pro **malé, vratné (elastické) deformace** platí **Hookeův zákon**:

$$\varepsilon = \frac{l - l_0}{l_0} = \frac{\sigma_n}{E}$$

kde konstanta $E$ je **Youngův modul** (modul pružnosti v tahu).

Pro větší, ale stále elastické deformace (logaritmická deformace) lze uvažovat diferenciální tvar:

$$\frac{\mathrm{d}l}{l} = k\,\mathrm{d}\sigma_n \implies \ln\!\left(\frac{l}{l_0}\right) = k\,\sigma_n \implies l = l_0\,\mathrm{e}^{k\sigma_n} \approx l_0 + l_0 k\sigma_n + \mathcal{O}(k\sigma_n)^2$$

Odtud pro malé deformace opět plyne $\frac{l - l_0}{l_0} \approx k\,\sigma_n$, kde $k = \frac{1}{E}$ se nazývá **poddajnost**.

### Příčná kontrakce a Poissonův poměr

Při protažení tyče v jednom směru dochází k jejímu zúžení ve směrech kolmých (a při stlačení naopak k rozšíření). Pro původní příčný rozměr $a_0$ a nový rozměr $a$ definujeme příčnou deformaci:

$$\eta = \frac{a_0 - a}{a_0} = \frac{1}{\mu_p E}\,\sigma_n \qquad \Longleftrightarrow \qquad \varepsilon_{yy} = -\frac{\nu}{E}\,\sigma_{xx}$$

Dvojice základních materiálových konstant pro izotropní látku je buď $(E, \mu_p)$, nebo častěji $(E, \nu)$, kde:

- $\mu_p$ je **Poissonova konstanta**,
- $\nu = \dfrac{1}{\mu_p}$ je **Poissonův poměr**.

---

<span class="page-ref">str. 50</span>

### Izotropně stlačovaný kvádr (hydrostatické namáhání)

Uvažujme kvádr o hranách $a_0, b_0, c_0$ vystavený ze všech stran stejnému tlakovému napětí o velikosti $\sigma_n = P$. Označme podélné zkrácení $\varepsilon = \frac{l_0 - l}{l_0} = \frac{\sigma_n}{E}$ a příčné rozšíření $\eta = \frac{a - a_0}{a_0} = \frac{\sigma_n}{\mu_p E}$.

Jednotlivé účinky podél os dávají:

- podél osy $x$: $a = a_0(1 - \varepsilon)$,
- podél osy $y$: $a = a_0(1 + \eta)$, $b = b_0(1 + \eta)$,
- podél osy $z$: $c = c_0(1 + \eta)$.

Superpozicí pro malé $\varepsilon, \eta$ (zanedbáním členů vyššího řádu) dostaneme změnu hrany $a$ (a analogicky $b, c$):

$$a = a_0(1 - \varepsilon)(1 + \eta)^2 \approx a_0(1 - \varepsilon + 2\eta)$$

Nový objem kvádru je tedy:

$$V = a_0 b_0 c_0 (1 - \varepsilon + 2\eta)^3 \approx V_0\left[1 - 3(\varepsilon - 2\eta)\right]$$

Relativní změna objemu vychází:

$$\frac{\Delta V}{V_0} = \frac{V - V_0}{V_0} = -3(\varepsilon - 2\eta) = -3\left(\frac{1}{E} - \frac{2}{\mu_p E}\right)\sigma_n = -\frac{3(\mu_p - 2)}{\mu_p E}\,\sigma_n$$

::: {.definice}
**Objemová stlačitelnost a objemový modul pružnosti.**
- **Objemová stlačitelnost** $\varkappa$:
  $$\varkappa = -\frac{\Delta V}{V_0\,\sigma_n} = 3\,\frac{\mu_p - 2}{\mu_p E} = \frac{3(1 - 2\nu)}{E}$$
- **Objemový modul pružnosti** $K$:
  $$K = \frac{1}{\varkappa} = \frac{E}{3(1 - 2\nu)}$$

Pro $\nu = \frac{1}{2}$ vychází $\varkappa = 0$ — těleso se chová jako **nestlačitelné**.
:::

Obecně platí pro normálovou deformaci podél osy $x$ v trojosém napětí:

$$\frac{a - a_0}{a_0} = \frac{\sigma_{xx}}{E} - \frac{\nu}{E}(\sigma_{yy} + \sigma_{zz})$$

Pro hydrostatický tlak $\sigma_{xx} = \sigma_{yy} = \sigma_{zz} = -P$ to dává $\frac{a - a_0}{a_0} = -\frac{P}{E}(1 - 2\nu)$.

### Deformace ve smyku

Působí-li na horní podstavu krychle o obsahu $S$ tečná síla $F_t$, vyvolá smykové napětí $\sigma_t = \frac{F_t}{S}$, které zkosí krychli o malý úhel $\alpha$:

$$\alpha = \frac{1}{G}\,\sigma_t$$

kde $G$ je **modul pružnosti ve smyku** (modul tuhosti). U izotropního tělesa není $G$ nezávislou konstantou — souvisí s $E$ a $\nu$ vztahem:

$$G = \frac{E}{2(1 + \nu)}$$

Pro běžné materiály platí meze $0 \le \nu \le \frac{1}{2}$ (pozn.: v rukopise je omylem otočená nerovnost $0 \ge \nu \ge \frac{1}{2}$), z čehož plyne:

$$\frac{E}{3} \le G \le \frac{E}{2}$$

| Materiál | $E$ [GPa] | $G$ [GPa] | $\nu$ | $\varkappa$ [$\mathrm{Pa}^{-1}$] |
|---|---:|---:|---:|---:|
| Hliník (Al) | $72$ | $27$ | $0{,}34$ | $1{,}3 \times 10^{-11}$ |
| Železo (Fe) | $210$ | $78$ | $0{,}28$ | $6{,}3 \times 10^{-12}$ |

::: {.poznamka}
U hodnot stlačitelnosti $\varkappa$ v tabulce na str. 50 je v rukopise hůře čitelný exponent (připomíná $-7$); přímým výpočtem ze vzorce $\varkappa = \frac{3(1-2\nu)}{E}$ vychází pro Al $1{,}33 \times 10^{-11}\ \mathrm{Pa}^{-1}$ a pro Fe $6{,}29 \times 10^{-12}\ \mathrm{Pa}^{-1}$.
:::

---

<span class="page-ref">str. 51</span>

### Zobecněný Hookeův zákon

Nejobecnější lineární vztah mezi tenzorem napětí a tenzorem malých deformací má tvar:

$$\sigma_{ij} = \sum_{k,l} C_{ijkl}\,\varepsilon_{kl}$$

Tenzor elastických konstant (tuhosti) $C_{ijkl}$ má obecně $3^4 = 81$ složek. Využitím symetrie $\sigma_{ij}$ a $\varepsilon_{ij}$, existence elastické potenciální energie a krystalové symetrie se počet nezávislých složek výrazně snižuje:

- triklinická krystalová soustava $\Rightarrow$ $21$ složek,
- kubická krystalová soustava $\Rightarrow$ $3$ složky,
- **izotropní těleso** $\Rightarrow$ pouze $2$ nezávislé složky.

Pro izotropní těleso zapisujeme zobecněný Hookeův zákon pomocí **Lamého koeficientů** $\lambda$ a $\mu$:

$$\sigma_{ij} = \lambda\,\delta_{ij}\,\varepsilon_I + 2\mu\,\varepsilon_{ij}$$

kde $\varepsilon_I = \mathrm{Tr}\,\varepsilon_{ij} = \sum_k \varepsilon_{kk}$ je první invariant (stopa) tenzoru deformace (fyzikálně vyjadřuje relativní změnu objemu $\frac{\Delta V}{V_0}$).

Vyjádření Lamého koeficientů pomocí $G$ a $E$:

$$\sigma_{ij} = \underbrace{\frac{G(E - 2G)}{3G - E}}_{\lambda}\,\delta_{ij}\,\varepsilon_I + 2\underbrace{G}_{\mu}\,\varepsilon_{ij}$$

### Deformační křivka (tahový diagram)

Závislost normálového napětí $\sigma_{xx} = \frac{F}{S}$ na relativním prodloužení $\varepsilon = \frac{l - l_0}{l_0}$ vykazuje několik charakteristických oblastí:

1. **Oblast elastické deformace** — až po **mez úměrnosti** platí lineární Hookeův zákon; deformace je plně vratná.
2. **Mez pružnosti** — maximální napětí, po jehož odlehčení se těleso ještě zcela vrátí do původního tvaru (i když závislost už nemusí být přesně lineární).
3. **Oblast plastické deformace** — dochází k trvalé změně tvaru.
4. **Mez pevnosti** — maximální napětí, které těleso snese před přetržením.

<figure class="diagram">
<svg viewBox="0 0 640 245" width="640" height="245" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Deformační křivka a disipace energie při plastické deformaci">
<defs>
<marker id="arr-diag" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="currentColor"/></marker>
<pattern id="hatch" width="7" height="7" patternTransform="rotate(45)" patternUnits="userSpaceOnUse"><line x1="0" y1="0" x2="0" y2="7" stroke="var(--diagram-accent2)" stroke-width="1.2" stroke-opacity="0.55"/></pattern>
</defs>
<!-- Left: Stress-strain curve -->
<g transform="translate(30,15)">
<text x="140" y="12" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Tahový diagram (σₓₓ – ε)</text>
<!-- Axes -->
<line x1="35" y1="190" x2="290" y2="190" stroke="currentColor" stroke-width="1.4" marker-end="url(#arr-diag)"/>
<line x1="35" y1="190" x2="35" y2="26" stroke="currentColor" stroke-width="1.4" marker-end="url(#arr-diag)"/>
<text x="294" y="194" font-size="12" font-style="italic" fill="currentColor">ε</text>
<text x="16" y="34" font-size="12" font-style="italic" fill="currentColor">σₓₓ</text>
<!-- Curve -->
<path d="M 35,190 L 95,88 Q 108,68 122,63 Q 158,52 205,46 Q 225,44 238,52" fill="none" stroke="var(--diagram-accent)" stroke-width="2.4"/>
<!-- Rupture cross -->
<circle cx="238" cy="52" r="3.5" fill="var(--diagram-accent2)"/>
<text x="245" y="49" font-size="10.5" fill="var(--diagram-accent2)">přetržení</text>
<!-- Guide lines -->
<line x1="95" y1="88" x2="95" y2="190" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="35" y1="88" x2="95" y2="88" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="35" y1="63" x2="122" y2="63" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="35" y1="46" x2="205" y2="46" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<!-- Labels -->
<circle cx="95" cy="88" r="3" fill="var(--diagram-stroke)"/>
<text x="103" y="96" font-size="10" fill="currentColor">mez úměrnosti</text>
<circle cx="122" cy="63" r="3" fill="var(--diagram-stroke)"/>
<text x="128" y="74" font-size="10" fill="currentColor">mez pružnosti</text>
<circle cx="205" cy="46" r="3" fill="var(--diagram-stroke)"/>
<text x="166" y="37" font-size="10" fill="currentColor">mez pevnosti</text>
<!-- Brackets/annotations -->
<text x="65" y="208" text-anchor="middle" font-size="10" fill="var(--diagram-accent)">elastická</text>
<text x="175" y="208" text-anchor="middle" font-size="10" fill="var(--diagram-accent2)">plastická deformace</text>
<line x1="37" y1="196" x2="93" y2="196" stroke="var(--diagram-accent)" stroke-width="1.5"/>
<line x1="122" y1="196" x2="238" y2="196" stroke="var(--diagram-accent2)" stroke-width="1.5"/>
</g>
<!-- Right: Work / dissipation -->
<g transform="translate(360,15)">
<text x="125" y="12" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Práce a disipace energie</text>
<line x1="35" y1="190" x2="245" y2="190" stroke="currentColor" stroke-width="1.4" marker-end="url(#arr-diag)"/>
<line x1="35" y1="190" x2="35" y2="26" stroke="currentColor" stroke-width="1.4" marker-end="url(#arr-diag)"/>
<text x="249" y="194" font-size="12" font-style="italic" fill="currentColor">l</text>
<text x="22" y="34" font-size="12" font-style="italic" fill="currentColor">F</text>
<!-- Shaded dissipated area -->
<path d="M 35,190 L 85,102 Q 110,64 175,54 L 118,190 Z" fill="url(#hatch)" stroke="none"/>
<!-- Loading curve -->
<path d="M 35,190 L 85,102 Q 110,64 175,54" fill="none" stroke="var(--diagram-accent)" stroke-width="2.2"/>
<!-- Unloading curve -->
<line x1="175" y1="54" x2="118" y2="190" stroke="var(--diagram-accent2)" stroke-width="2" stroke-dasharray="5 3"/>
<text x="115" y="122" font-size="10.5" fill="var(--diagram-accent2)" font-weight="600">disipovaná</text>
<text x="122" y="135" font-size="10.5" fill="var(--diagram-accent2)" font-weight="600">energie</text>
<text x="118" y="208" text-anchor="middle" font-size="10" fill="currentColor">trvalá deformace</text>
<text x="175" y="208" text-anchor="middle" font-size="10" fill="var(--diagram-muted)">Δl</text>
<line x1="175" y1="54" x2="175" y2="190" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="2 3"/>
</g>
</svg>
<figcaption>Tahový diagram s vyznačenými charakteristickými mezemi (vlevo) a plocha představující energii disipovanou při cyklu zatížení a odlehčení s plastickou deformací (vpravo).</figcaption>
</figure>

**Práce při deformaci a odlehčení** na cyklu $0 \to \Delta l \to 0$:

$$W = \int_0^{\Delta l} F\,\mathrm{d}l + \int_{\Delta l}^0 F\,\mathrm{d}l$$

U čistě elastické deformace je tato práce nulová. Při plastické deformaci (nebo u **gumičky vlivem vnitřního tření**, kde vzniká elastická hysterezní smyčka) zůstává plocha uzavřená mezi křivkami zatížení a odlehčení rovna energii disipované v materiálu.

Základní úloha teorie pružnosti tedy zní: najít taková pole $\sigma_{ij}(\vec{r})$ a $\varepsilon_{ij}(\vec{r})$, aby bylo těleso v rovnováze a zároveň byly splněny materiálové vztahy a okrajové podmínky.

---

<span class="page-ref">str. 52</span>

## Příklady

::: {.priklad}
**Příklad 1: Nepružné srážky.**

Uvažujme srážku dvou těles $A$ a $B$. Bez vnějších sil se vždy zachovává celková hybnost:
$$\vec{p}_A^i + \vec{p}_B^i = \vec{p}_A^f + \vec{p}_B^f$$
(u dokonale nepružné srážky je pravá strana rovna $\vec{p}_{A+B}^f$).

- Při **dokonale pružné srážce** se zachovává i mechanická energie:
  $$\frac{(p_A^i)^2}{2m_A} + \frac{(p_B^i)^2}{2m_B} = \frac{(p_A^f)^2}{2m_A} + \frac{(p_B^f)^2}{2m_B} \quad \left(+\,\tfrac{1}{2} I_{kl}^A \omega_k^{Ai}\omega_l^{Ai} + \dots\right)$$
- **Obecně** platí:
  $$E^i = E^f + E^D$$
  kde $E^D$ je energie disipovaná neelastickou deformací těles.
:::

::: {.priklad}
**Příklad 2: Jednoosý tah válcové tyče.**

Uvažujme svislou válcovou tyč orientovanou podél osy $x$, zatíženou na horní podstavě (s normálou $\vec{\nu} = (1, 0, 0)$) silou $F$ (napětí $F/S$). Objemovou sílu (tíhu) zanedbáváme: $G_i = 0$.

1. **Rovnováha:** $\sum_j \frac{\partial \sigma_{ij}}{\partial x_j} = 0$. Hledáme homogenní řešení $\sigma_{ij} = \mathrm{konst.}$ všude.
2. **Okrajové podmínky:**
   - Horní stěna, $\vec{\nu} = (1, 0, 0)$: $\sigma_{xx} = \frac{F}{S}$.
   - Dolní řez (průřez), $\vec{\nu} = (-1, 0, 0)$: vnější síla $-\frac{F}{S} = \sigma_{xx}\cdot(-1) \implies \sigma_{xx} = \frac{F}{S}$ (kompatibilní s $\sigma_{xx} = \mathrm{konst.}$).
   - Volný plášť válce, $\vec{\nu} = (0, \nu_y, \nu_z)$: musí platit $\sum_j \sigma_{ij}\nu_j = 0$:
     - pro $(0, 1, 0) \implies \sigma_{yy} = 0$ (a $\sigma_{xy} = \sigma_{zy} = 0$),
     - pro $(0, 0, 1) \implies \sigma_{zz} = 0$ (a $\sigma_{xz} = \sigma_{yz} = 0$),
     - pro $(0, \frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}) \implies \sigma_{yz} = 0$.
3. **Deformace** (z Lamého tvaru Hookeova zákona $\sigma_{ij} = \lambda\delta_{ij}\varepsilon_I + 2\mu\varepsilon_{ij}$):
   - Pro mimodiagonální prvky ($i \ne j$): $0 = 2\mu\varepsilon_{ij} \implies \varepsilon_{ij} = 0$.
   - Pro diagonální prvky:
     $$\sigma_{xx} = \lambda\varepsilon_I + 2\mu\varepsilon_{xx}, \qquad 0 = \lambda\varepsilon_I + 2\mu\varepsilon_{yy}, \qquad 0 = \lambda\varepsilon_I + 2\mu\varepsilon_{zz}$$
   - Sečtením všech tří rovnic získáme stopu tenzoru deformace:
     $$\sigma_{xx} = (3\lambda + 2\mu)\varepsilon_I \implies \varepsilon_I = \frac{\sigma_{xx}}{3\lambda + 2\mu}$$
   - Dosazením zpět do první rovnice:
     $$\sigma_{xx}\underbrace{\left(1 - \frac{\lambda}{3\lambda + 2\mu}\right)}_{\frac{2(\lambda + \mu)}{3\lambda + 2\mu}} = 2\mu\varepsilon_{xx} \implies \sigma_{xx} = \frac{F}{S} = \frac{\mu(3\lambda + 2\mu)}{\lambda + \mu}\,\varepsilon_{xx}$$
   - Odtud okamžitě vidíme vyjádření Youngova modulu pomocí Lamého koeficientů:
     $$E = \frac{\mu(3\lambda + 2\mu)}{\lambda + \mu}$$
   - Příčné složky deformace jsou:
     $$\varepsilon_{yy} = \varepsilon_{zz} = -\frac{\lambda}{2\mu}\,\varepsilon_I = -\frac{\lambda}{2\mu(3\lambda + 2\mu)}\,\sigma_{xx}$$
:::

---

<span class="page-ref">str. 53 (1)</span>

Dosazením $\sigma_{xx} = E\varepsilon_{xx}$ do výrazů z předchozího příkladu dostáváme přehledné vztahy pro jednoosý tah:

$$\varepsilon_{xx} = \frac{\sigma_{xx}}{E}, \qquad \varepsilon_I = \frac{\mu}{\lambda + \mu}\,\varepsilon_{xx}$$

$$\varepsilon_{yy} = \varepsilon_{zz} = -\frac{\lambda}{2(\lambda + \mu)}\,\varepsilon_{xx} = -\frac{\nu}{E}\,\sigma_{xx}$$

### Vektor posunutí při homogenní deformaci

Pro homogenní diagonální deformaci platí $u_i = \varepsilon_{ik} x_k$ (což přímo splňuje $\varepsilon_{ii} = \frac{\partial u_i}{\partial x_i}$). V našem případě jednoosého tahu podél osy $x$ má pole posunutí tvar:

$$u_x = \frac{\sigma_{xx}}{E}\,x, \qquad u_y = \varepsilon_{yy}\,y = -\frac{\nu}{E}\,\sigma_{xx}\,y, \qquad u_z = \varepsilon_{zz}\,z = -\frac{\nu}{E}\,\sigma_{xx}\,z$$

*(Pozn.: v rukopise je na str. 53 (1) u složky $u_y$ přepsaná souřadnice $z$ místo $y$.)*
