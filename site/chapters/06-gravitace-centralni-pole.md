# Gravitace a pohyb v centrálním poli

*Doprovodné notebooky:* [10_gravitace.ipynb](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/10_gravitace.ipynb) (numerická simulace oběžných drah a Keplerových zákonů), [11_slapove_javy.ipynb](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/11_slapove_javy.ipynb) (slapové síly a deformace těles v gravitačním poli).

## Newtonův gravitační zákon a Cavendishův experiment

<span class="page-ref">str. 18</span>

Gravitace je **empirický zákon přírody** — nelze ji odvodit z Newtonových pohybových zákonů (NBZ). Mezi dvěma hmotnými body o hmotnostech $m_1, m_2$ v polohách $\vec{r}_1, \vec{r}_2$ se spojovacím vektorem $\vec{r}_{12} = \vec{r}_2 - \vec{r}_1$ působí na těleso $m_1$ přitažlivá síla:
$$
\vec{F}_G^{(1)} = G\frac{m_1 m_2}{r_{12}^2}\cdot\frac{\vec{r}_{12}}{r_{12}}, \qquad G = 6{,}67 \times 10^{-11}\ \mathrm{N\cdot m^2\cdot kg^{-2}}.
$$
Na druhé těleso působí opačná síla $\vec{F}_G^{(2)} = -\vec{F}_G^{(1)}$ (zákon akce a reakce).

Podstatným experimentálním faktem je, že hmotnost $m$ vystupující v gravitačním zákoně je **totožná** s hmotností v 2. Newtonově zákoně:
- **Slabý princip ekvivalence:** gravitační a setrvačná (*inerciální*) hmotnost jsou si rovny — gravitace působí na všechna hmotná tělesa stejně (nezávisle na jejich složení).

### Tíha na povrchu Země a hmotnost Země

Pro těleso o hmotnosti $m$ na povrchu Země (hmotnost $M_Z$, poloměr $R_Z$) dostáváme:
$$
F = G\frac{M_Z m}{R_Z^2} = \left(G\frac{M_Z}{R_Z^2}\right) m = m g \implies G\frac{M_Z}{R_Z^2} = g.
$$
Poloměr Země $R_Z$ znali už staří Egypťané a Řekové (například z pozorování lodí mizejících za obzorem nebo z porovnání délky stínů na dvou místech Země — Eratosthenův odhad). Pro určení samotné hmotnosti Země $M_Z$ však bylo nutné nejprve změřit gravitační konstantu $G$.

### Cavendishův experiment

Henry Cavendish změřil konstantu $G$ pomocí **torzních vah**: dvě malé koule o hmotnosti $m$ jsou zavěšeny na rameni délky $R$ od osy torzního vlákna. Přiblížením dvou velkých koulí o hmotnosti $M$ do vzdálenosti $d$ se rameno pootočí o úhel $\alpha$ oproti klidové poloze. Z rovnováhy momentu gravitačních sil a torzního momentu vlákna ($\tau\alpha$) plyne:
$$
\tau \alpha = 2 R G \frac{M m}{d^2} \implies G = \frac{d^2 \tau \alpha}{2 R M m}.
$$
Odtud pak lze určit hmotnost Země:
$$
M_Z = \frac{g R_Z^2}{G} \approx 6 \times 10^{24}\ \mathrm{kg}.
$$

::: {.poznamka}
**Poznámka k zápisu ve skenu.** V ručně psaných poznámkách vypadlo v momentu síly písmeno pro délku ramene $R$ ($2\vec{r}\times\vec{F}$ bylo přepsáno jako $2G\frac{Mm}{d^2}$) a ve vyjádření pro $G$ se ve jmenovateli omylem objevilo $G$ místo $R$. Správný rozměrově souhlasící vztah je $G = \frac{d^2 \tau \alpha}{2 R M m}$.
:::

### Srovnání gravitace a elektromagnetismu

Gravitační i elektrostatická (Coulombova) síla klesají se čtvercem vzdálenosti:
$$
F_G = G\frac{m_1 m_2}{r^2}, \qquad F_e = \frac{1}{4\pi\varepsilon_0}\frac{q_1 q_2}{r^2},
$$
kde $q_1, q_2$ jsou elektrické náboje v coulombech ($\mathrm{C}$) a $\varepsilon_0$ je permitivita vakua. Pro dva elektrony ($e^-$) ve vzdálenosti $1\ \mathrm{nm} = 10^{-9}\ \mathrm{m}$ vychází:
$$
F_G \approx 5{,}5 \times 10^{-53}\ \mathrm{N}, \qquad F_e \approx 2{,}3 \times 10^{-10}\ \mathrm{N} \implies \frac{F_e}{F_G} \approx 4{,}2 \times 10^{42}.
$$
Na mikroskopické škále je tedy gravitace naprosto zanedbatelná oproti elektromagnetické interakci; v kosmických měřítkách však dominuje, protože makroskopická tělesa jsou elektricky téměř neutrální.

## Gravitační pole, potenciál a přiblížení u povrchu Země

<span class="page-ref">str. 19</span>

Uvažujme centrální těleso o hmotnosti $M \gg m$ umístěné v počátku souřadnicové soustavy. Na testovací částici $m$ v poloze $\vec{r}$ působí síla
$$
\vec{F} = -G\frac{M m}{r^2}\frac{\vec{r}}{r}.
$$
Zavádíme **intenzitu gravitačního pole** $\vec{I}$ a **gravitační potenciál** $\varphi$:
$$
\vec{I} = \frac{\vec{F}}{m} = -G\frac{M}{r^2}\vec{e}_r \quad \left(\vec{e}_r = \frac{\vec{r}}{r}\right), \qquad \vec{I} = -\nabla \varphi.
$$
Odtud dostáváme (v české a slovenské literatuře se pro gravitační konstantu někdy používá i značka $\kappa \equiv G$):
$$
\varphi(r) = -G\frac{M}{r} + C, \qquad \vec{F} = -\nabla(\varphi m).
$$

### Práce proti gravitační síle a potenciální energie

Chceme-li těleso $m$ přemístit ze vzdálenosti $r_1$ do $r_2$ ($r_2 > r_1$), musíme vnější silou $\vec{F}_{\mathrm{ext}} = -\vec{F}$ vykonat práci:
$$
W = \int_{r_1}^{r_2} \vec{F}_{\mathrm{ext}}\cdot d\vec{r} = G M m \int_{r_1}^{r_2} \frac{dr}{r^2} = G M m \left[-\frac{1}{r}\right]_{r_1}^{r_2} = G M m \left(\frac{1}{r_1} - \frac{1}{r_2}\right) = \bigl[\varphi(r_2) - \varphi(r_1)\bigr] m.
$$
Při standardní volbě nulové hladiny v nekonečnu ($C = 0$, neboť těleso necítí gravitační pole pro $r \to \infty$) má **gravitační potenciální energie** tvar:
$$
V(\vec{r}) = -G\frac{M m}{r}.
$$
Plochy konstantního potenciálu $V(\vec{r}) = \text{konst.}$ se nazývají **ekvipotenciální plochy**; gradient $\nabla V$ (a tedy i síla $\vec{F}$) je vždy kolmý na ekvipotenciální plochu.

### Gravitace v blízkosti povrchu Země

Pro výšku $h \ll R_Z$ nad povrchem Země (například pro $h \sim 1\ \mathrm{m}$ je $h/R_Z \sim 10^{-6}$, takže $(h/R_Z)^2 \sim 10^{-12}$):
$$
V(r) = -G\frac{M_Z m}{\bigl|R_Z\vec{e}_r + h\vec{e}_r\bigr|} = -G\frac{M_Z m}{\sqrt{R_Z^2 + 2 R_Z h + h^2}}.
$$
Rozvojem do prvního řádu v malém parametru $h/R_Z$ dostaneme:
$$
V \approx -G\frac{M_Z m}{R_Z\sqrt{1 + \frac{2h}{R_Z}}} \approx -G\frac{M_Z m}{R_Z\left(1 + \frac{h}{R_Z}\right)} = -G\frac{M_Z m}{R_Z + h} \approx -G\frac{M_Z m}{R_Z}\left(1 - \frac{h}{R_Z}\right) = \underbrace{-G\frac{M_Z m}{R_Z}}_{\text{konstanta}} + \underbrace{G\frac{M_Z}{R_Z^2}}_{g}\, m h.
$$
Až na nedůležitou aditivní konstantu se tedy obecný gravitační potenciál u povrchu Země redukuje na známý vztah $V(h) = mgh$.

## Tíže, neinerciální soustavy a Schwarzschildův poloměr

<span class="page-ref">str. 20</span>

### Váha ve výtahu a princip ekvivalence

Váha neměří přímo hmotnost, ale **sílu**, která na ni působí. Vzhledem k tomu, že je váha zkalibrována na tíhové zrychlení $g$ na povrchu Země, registruje ve výtahu zrychlujícím svisle vzhůru se zrychlením $\vec{a}$ (kde na člověka kromě tíhy $mg$ působí i fiktivní setrvačná síla $-m\vec{a}$ směrem dolů) zdánlivou hmotnost $\mu$:
$$
\mu g = m g + m a \implies \mu = m\left(1 + \frac{a}{g}\right).
$$
Na jiné planetě s tíhovým zrychlením $\tilde{g}$ by stejná váha ukazovala $\tilde{\mu} g = m \tilde{g}$, tedy $\tilde{\mu} = m\frac{\tilde{g}}{g}$.

Klíčový případ nastává při **volném pádu** výtahu ($a = -g$): tehdy $F = \mu g = 0$ (beztížný stav).

::: {.definice}
**Silný princip ekvivalence.** Zrychlené (neinerciální) vztažné soustavy se lokálně projevují stejně jako gravitační pole — jde o základní kámen obecné teorie relativity (OTR).
:::

### Simulace beztížného stavu: parabolický let

Chceme-li simulovat beztížný stav bez nebezpečného volného pádu, může letadlo sledovat parabolickou dráhu:
$$
z(t) = -a t^2 + b t + c, \qquad x(t) = v_x t.
$$
Složky zrychlení jsou $a_z = -2a$ a $a_x = 0$. Zvolíme-li $a = \frac{1}{2}g$, pak $a_z = -g$: setrvačná síla se vyruší s tíhovou a uvnitř letadla nastává beztížný stav.

::: {.poznamka}
**Foucaultovo kyvadlo.** Rotace Země se projevuje v neinerciální vztažné soustavě Coriolisovou silou; pohybová rovnice kyvadla obsahuje člen $-2\vec{\Omega}\times\vec{v}$ (např. $\ddot{\vec{r}} = -\omega^2\vec{r} - 2\vec{\Omega}\times\vec{v}$ pro malé vodorovné výchylky). Kyvadlo kmitá v rovině pevné vůči vzdáleným hvězdám, zatímco Země se pod ním otáčí úhlovou rychlostí $\frac{360^\circ}{24\ \mathrm{h}}\sin\varphi$ (pro zeměpisnou šířku $\varphi \approx 50^\circ$ asi $11{,}5^\circ/\mathrm{h}$).
:::

### Schwarzschildův poloměr

Zeptejme se klasicky, jakou rychlost potřebujeme, abychom z povrchu tělesa o hmotnosti $M$ a poloměru $R$ unikli do nekonečna:
$$
\frac{1}{2} m v^2 - G\frac{M m}{R} = 0.
$$
(V ručně psaném skenu je před potenciálním členem omylem znaménko plus; fyzikálně správně je mínus.) Dosadíme-li za únikovou rychlost rychlost světla $v = c$, vyjde **Schwarzschildův poloměr**:
$$
R_S = \frac{2 G M}{c^2}.
$$
Pro Slunce ($M_\odot \approx 2\times 10^{30}\ \mathrm{kg}$) vychází $R_S \approx 3\ \mathrm{km}$. Jde o přesný výsledek pro poloměr horizontu událostí nerotující černé díry z obecné teorie relativity — avšak z hlediska klasické fyziky jde víceméně o šťastnou náhodu.

## Zákon zachování momentu hybnosti v centrálním poli

<span class="page-ref">str. 21</span>

Pro soustavu částic, mezi nimiž působí vnitřní síly $\vec{F}_{ij}$ (síla od částice $i$ na $j$), platí:
- zákon akce a reakce $\vec{F}_{ij} = -\vec{F}_{ji} \implies$ **zákon zachování hybnosti**,
- jsou-li navíc síly **centrální**, tedy rovnoběžné se spojnicí částic ($\vec{F}_{ij} \parallel \vec{r}_{ij}$, kde $\vec{r}_{ij} = \vec{r}_j - \vec{r}_i$) $\implies$ **zákon zachování momentu hybnosti** ($\vec{l}_i = \vec{r}_i \times \vec{p}_i$, $\vec{L} = \sum_i \vec{l}_i$).

### Jednoduchý příklad: jedna částice v centrálním poli

Nachází-li se pevný zdroj síly $M$ v počátku $\vec{r} = \vec{0}$, pak na částici $m$ působí $\vec{F} = -G\frac{Mm}{r^3}\vec{r}$, takže:
$$
\frac{d\vec{l}}{dt} = \underbrace{\vec{v}\times\vec{p}}_{=\,\vec{0}} + \vec{r}\times\frac{d\vec{p}}{dt} = -G\frac{M m}{r^3}\,\underbrace{\vec{r}\times\vec{r}}_{=\,\vec{0}} = \vec{0}.
$$

### Obecný důkaz pro soustavu částic

$$
\begin{aligned}
\frac{d\vec{L}}{dt} &= \sum_i \vec{r}_i \times \frac{d\vec{p}_i}{dt} = \sum_i \vec{r}_i \times \left(\sum_{j \neq i} \vec{F}_{ij}\right) \\
&= \frac{1}{2}\sum_{i \neq j}\left(\vec{r}_i \times \vec{F}_{ij} + \vec{r}_j \times \vec{F}_{ji}\right)
\stackrel{\text{3. NZ}}{=} \frac{1}{2}\sum_{i \neq j}\left(\vec{r}_i \times \vec{F}_{ij} - \vec{r}_j \times \vec{F}_{ij}\right) \\
&= \frac{1}{2}\sum_{i \neq j}(\vec{r}_i - \vec{r}_j) \times \vec{F}_{ij} = \vec{0},
\end{aligned}
$$
protože $(\vec{r}_i - \vec{r}_j) = -\vec{r}_{ij} \parallel \vec{F}_{ij}$. **Celkový moment hybnosti izolované soustavy v centrálních silách se nemění.**

## Keplerovy zákony

Keplerovy zákony ve skutečnosti nejsou základními přírodními zákony — jsou důsledkem Newtonova gravitačního zákona ($\propto 1/r^2$) a skutečnosti, že Slunce obsahuje drtivou většinu hmotnosti Sluneční soustavy:
$$
\frac{M_{\mathrm{Sol}}}{M_{\mathrm{Sol\text{-}syst}}} = 0{,}9986.
$$

### 1. Keplerův zákon (tvar trajektorií)

Planety se pohybují po **elipsách**, v jejichž jednom ohnisku (*fokálním bodě*) leží Slunce. Označme velkou poloosu $a$, malou poloosu $b$ a lineární excentricitu $e$:
$$
e^2 = a^2 - b^2, \qquad \text{numerická excentricita } \varepsilon = \frac{e}{a}.
$$
(Pro Zemi je $\varepsilon \approx 0{,}017$ — dráha je téměř kruhová.) Nejmenší a největší vzdálenost od Slunce (**perihelium** a **afelium**) jsou:
$$
r_{\min} = a - e = a(1 - \varepsilon), \qquad r_{\max} = a + e = a(1 + \varepsilon),
$$
odkud obráceně platí $\frac{r_{\max} + r_{\min}}{2} = a$ a $\frac{r_{\max} - r_{\min}}{2} = e$.

<figure class="diagram">
<svg viewBox="0 0 600 260" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Geometrie eliptické dráhy s ohnisky a 2. Keplerův zákon">
  <!-- Elipsa: stred (300,130), a=195, b=112, e=sqrt(195^2-112^2)=159.6 -->
  <!-- Vysetrene vysece pro 2. KZ (od ohniska F1 = (460, 130)) -->
  <!-- Vysec S1 pobliz perihelia (vpravo) -->
  <path d="M 460 130 L 495 130 A 195 112 0 0 0 475 76 Z" fill="var(--diagram-accent2)" fill-opacity="0.24" stroke="var(--diagram-accent2)" stroke-width="1.2"/>
  <!-- Vysec S2 pobliz afelia (vlevo) -->
  <path d="M 460 130 L 106 116 A 195 112 0 0 1 114 96 Z" fill="var(--diagram-accent2)" fill-opacity="0.24" stroke="var(--diagram-accent2)" stroke-width="1.2"/>
  <!-- Elipsa -->
  <ellipse cx="300" cy="130" rx="195" ry="112" fill="none" stroke="var(--diagram-accent)" stroke-width="2.4"/>
  <!-- Hlavni a vedlejsi osa -->
  <line x1="80" y1="130" x2="525" y2="130" stroke="var(--diagram-muted)" stroke-width="1.1" stroke-dasharray="5,4"/>
  <line x1="300" y1="8" x2="300" y2="252" stroke="var(--diagram-muted)" stroke-width="1.1" stroke-dasharray="5,4"/>
  <!-- Semilatus rectum l nad ohniskem F1=(460,130): l=b^2/a = 64.3 -->
  <line x1="460" y1="130" x2="460" y2="65.7" stroke="var(--diagram-accent3)" stroke-width="1.8"/>
  <text x="451" y="96" font-size="12" fill="var(--diagram-accent3)" text-anchor="end" font-style="italic">l</text>
  <!-- Pruvodic r a uhel theta -->
  <line x1="460" y1="130" x2="395" y2="32" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
  <circle cx="395" cy="32" r="4.5" fill="var(--diagram-accent)"/>
  <text x="415" y="75" font-size="12" fill="currentColor" font-style="italic">r(θ)</text>
  <path d="M 480 130 A 20 20 0 0 0 449 113" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.1"/>
  <text x="441" y="122" font-size="11.5" fill="currentColor" font-style="italic">θ</text>
  <!-- Ohniska -->
  <circle cx="460" cy="130" r="6" fill="var(--diagram-accent3)"/>
  <text x="460" y="150" font-size="11" fill="var(--diagram-accent3)" text-anchor="middle">Slunce (F₁)</text>
  <circle cx="140" cy="130" r="3.8" fill="var(--diagram-muted)"/>
  <text x="140" y="150" font-size="11" fill="var(--diagram-muted)" text-anchor="middle">F₂</text>
  <!-- Poloosy a, b -->
  <line x1="300" y1="226" x2="495" y2="226" stroke="var(--diagram-stroke)" stroke-width="1.2"/>
  <text x="398" y="220" font-size="12" fill="currentColor" text-anchor="middle" font-style="italic">a</text>
  <text x="289" y="75" font-size="12" fill="currentColor" text-anchor="end" font-style="italic">b</text>
  <!-- Popisky S1, S2, afelium, perihelium -->
  <text x="515" y="114" font-size="11" fill="currentColor">perihelium</text>
  <text x="515" y="127" font-size="10.5" fill="var(--diagram-muted)" font-style="italic">rₘᵢₙ</text>
  <text x="86" y="148" font-size="11" fill="currentColor" text-anchor="end">afelium</text>
  <text x="86" y="161" font-size="10.5" fill="var(--diagram-muted)" text-anchor="end" font-style="italic">rₘₐₓ</text>
  <text x="488" y="96" font-size="11" fill="var(--diagram-accent2)">S₁</text>
  <text x="155" y="108" font-size="11" fill="var(--diagram-accent2)">S₂ (= S₁)</text>
  <text x="300" y="150" font-size="11" fill="var(--diagram-muted)" text-anchor="middle">← e →</text>
</svg>
<figcaption>Eliptická dráha s ohnisky $F_1$ (Slunce) a $F_2$, poloosami $a, b$, parametrem $l = b^2/a$ a úhlem $\theta$ měřeným od perihelia. Stínované výseče $S_1$ a $S_2$ ilustrují 2. Keplerův zákon (stejné plochy opsané za stejný čas $dt$).</figcaption>
</figure>

<span class="page-ref">str. 22</span>

První Keplerův zákon neplatí obecně jen pro elipsy — v gravitačním poli existují i **parabolické** ($\varepsilon = 1$) a **hyperbolické** ($\varepsilon > 1$) trajektorie. V polárních souřadnicích s počátkem v ohnisku (a $\theta = 0$ v periheliu) popisuje všechny tyto **kuželosečky** jediná rovnice:
$$
r(\theta) = \frac{l}{1 + \varepsilon \cos\theta}, \qquad \text{kde pro elipsu } l = \frac{b^2}{a}.
$$
- $\varepsilon = 0 \implies r(\theta) = \text{konst.}$ (**kružnice**),
- $0 < \varepsilon < 1$: **elipsa**,
- $\varepsilon = 1$: **parabola**,
- $\varepsilon > 1$: **hyperbola**.

### Efektivní potenciál a typy drah

Rozdělíme-li kinetickou energii částice v centrálním poli na radiální a úhlovou složku pomocí momentu hybnosti $l = m r^2 \dot{\theta} = \text{konst.}$, lze jednorozměrný radiální pohyb popsat pomocí **efektivního potenciálu**:
$$
V_{\mathrm{eff}}(r) = -\frac{G M m}{r} + \frac{l^2}{2 m r^2}.
$$
Celková energie $E = \frac{1}{2} m \dot{r}^2 + V_{\mathrm{eff}}(r)$ okamžitě určuje typ dráhy:

<figure class="diagram">
<svg viewBox="0 0 600 250" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Efektivní potenciál Veff(r) a typy drah podle energie E">
  <defs>
    <marker id="ch6v-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
  </defs>
  <!-- Osy: E=0 je y=110 -->
  <line x1="60" y1="110" x2="560" y2="110" stroke="var(--diagram-stroke)" stroke-width="1.4" marker-end="url(#ch6v-arrow)"/>
  <line x1="65" y1="235" x2="65" y2="20" stroke="var(--diagram-stroke)" stroke-width="1.4" marker-end="url(#ch6v-arrow)"/>
  <text x="568" y="114" font-size="13" fill="currentColor" font-style="italic">r</text>
  <text x="34" y="25" font-size="13" fill="currentColor" font-style="italic">V<tspan dy="3" font-size="9" font-style="normal">eff</tspan><tspan dy="-3">(r)</tspan></text>
  <!-- Krivka Veff(r) -->
  <path d="M 105 22 C 122 140, 145 205, 195 205 C 265 205, 345 142, 540 124" fill="none" stroke="var(--diagram-accent)" stroke-width="2.6"/>
  <!-- Hyperbola E > 0 -->
  <line x1="65" y1="70" x2="530" y2="70" stroke="var(--diagram-accent3)" stroke-width="1.4" stroke-dasharray="6,4"/>
  <text x="455" y="62" font-size="11.5" fill="var(--diagram-accent3)">E &gt; 0: hyperbola (ε &gt; 1)</text>
  <!-- Parabola E = 0 -->
  <text x="455" y="102" font-size="11.5" fill="var(--diagram-muted)">E = 0: parabola (ε = 1)</text>
  <!-- Elipsa Emin < E < 0 -->
  <line x1="127" y1="162" x2="338" y2="162" stroke="var(--diagram-accent2)" stroke-width="1.8"/>
  <circle cx="127" cy="162" r="3.5" fill="var(--diagram-accent2)"/>
  <circle cx="338" cy="162" r="3.5" fill="var(--diagram-accent2)"/>
  <text x="350" y="166" font-size="11.5" fill="var(--diagram-accent2)">E &lt; 0: elipsa (0 &lt; ε &lt; 1)</text>
  <text x="127" y="152" font-size="10.5" fill="var(--diagram-muted)" text-anchor="middle">rₘᵢₙ</text>
  <text x="338" y="152" font-size="10.5" fill="var(--diagram-muted)" text-anchor="middle">rₘₐₓ</text>
  <!-- Kruznice E = Emin -->
  <circle cx="195" cy="205" r="4.5" fill="var(--diagram-accent)"/>
  <line x1="65" y1="205" x2="195" y2="205" stroke="var(--diagram-muted)" stroke-width="1.1" stroke-dasharray="3,3"/>
  <text x="210" y="218" font-size="11.5" fill="var(--diagram-accent)">E = Eₘᵢₙ: kružnice (ε = 0)</text>
  <text x="58" y="209" font-size="10.5" fill="var(--diagram-muted)" text-anchor="end">Eₘᵢₙ</text>
  <text x="58" y="114" font-size="10.5" fill="currentColor" text-anchor="end">0</text>
</svg>
<figcaption>Efektivní potenciál $V_{\mathrm{eff}}(r) = -\frac{GMm}{r} + \frac{l^2}{2mr^2}$ určuje podle celkové energie $E$ vázané (kruhové a eliptické) i nevázané (parabolické a hyperbolické) trajektorie.</figcaption>
</figure>

### 2. Keplerův zákon (plochy opsané průvodičem)

Plochy opsané průvodičem planety za stejný časový interval $\Delta t$ jsou konstantní ($S_1 = S_2$):
$$
S = \frac{1}{2}\int_{t}^{t+\Delta t} |\vec{r}\times\vec{v}|\,dt = \frac{1}{2m}\int_{t}^{t+\Delta t} |\underbrace{\vec{r}\times\vec{p}}_{=\,\vec{l}\,=\,\text{konst.}}|\,dt.
$$
(V ručně psaném skenu je vynechán faktor $\frac{1}{2}$ pro obsah trojúhelníku $dS = \frac{1}{2}|\vec{r}\times d\vec{r}|$.) Druhý Keplerův zákon je tedy **přímým (triviálním) důsledkem zákona zachování momentu hybnosti**.

### 3. Keplerův zákon (oběžná doba)

Odvoďme závislost oběžné doby $T$ na hmotnosti Slunce $M$, velké poloose $a$ a gravitační konstantě $G$ nejprve pomocí **rozměrové analýzy**:
$$
[T] = \mathrm{s}, \qquad [M] = \mathrm{kg}, \qquad [a] = \mathrm{m}, \qquad [G] = \mathrm{N\cdot kg^{-2}\cdot m^2} = \mathrm{kg^{-1}\cdot m^3\cdot s^{-2}}.
$$
Zkusme $T = C\, M^\alpha a^\beta G^\gamma$. Srovnáním mocnin základních jednotek dostaneme:
$$
\begin{cases}
-2\gamma = 1 \implies \gamma = -\frac{1}{2}, \\
\alpha - \gamma = 0 \implies \alpha = -\frac{1}{2}, \\
\beta + 3\gamma = 0 \implies \beta = \frac{3}{2},
\end{cases}
$$
a tedy $T = C\, M^{-1/2} a^{3/2} G^{-1/2}$, neboli:
$$
\frac{T^2}{a^3} \propto \frac{1}{G M} = \text{konst. pro všechny planety ve Sluneční soustavě}.
$$

Pro **kruhovou trajektorii** o poloměru $a$ můžeme přesnou hodnotu konstanty $C$ snadno určit z rovnosti dostředivé a gravitační síly:
$$
m \omega^2 a = G\frac{M m}{a^2} \implies \frac{4\pi^2}{T^2} = G\frac{M}{a^3} \implies \frac{T^2}{a^3} = \frac{4\pi^2}{G M}.
$$
(Týž vztah platí i pro obecné eliptické dráhy s velkou poloosou $a$.)

## Oběžné dráhy a kosmické rychlosti

<span class="page-ref">str. 23</span>

Pro kruhovou oběžnou dráhu o poloměru $r$ kolem Země platí:
$$
G\frac{M_Z m}{r^2} = m r \left(\frac{2\pi}{T}\right)^2 \implies T = 2\pi\sqrt{\frac{r^3}{G M_Z}},
$$
kde $T$ je oběžná doba (perioda).

::: {.priklad}
**Příklady družic Země** ($M_Z = 6\times 10^{24}\ \mathrm{kg}$, $R_Z = 6378\ \mathrm{km}$):

- **Mezinárodní vesmírná stanice (ISS):** výška nad povrchem $r - R_Z = 410\ \mathrm{km}$ $\implies$ oběžná doba $T \approx 93\ \mathrm{min}$.
- **Geostacionární oběžná dráha:** perioda $T = 1\ \mathrm{den}$ (přesněji hvězdný den). Odtud vychází poloměr dráhy:
  $$
  r_{\mathrm{GS}} = \sqrt[3]{\frac{G M_Z T^2}{4\pi^2}} \approx 42\,300\ \mathrm{km},
  $$
  tedy přibližně **$36\,000\ \mathrm{km}$ nad povrchem Země**.
:::

### 1. kosmická rychlost (kruhová)

Oběžná rychlost tělesa těsně u povrchu Země ($r = R_Z$):
$$
G\frac{M_Z}{R_Z^2} = \frac{v_1^2}{R_Z} \implies v_1 = \sqrt{\frac{G M_Z}{R_Z}} \approx 7{,}9\ \mathrm{km/s}.
$$

### 2. kosmická rychlost (úniková ze Země)

Minimální rychlost potřebná k úniku z gravitačního pole Země do nekonečna ($\varphi \to 0$, celková energie $E \ge 0$):
$$
\frac{1}{2} m v_2^2 - G\frac{M_Z m}{R_Z} = 0 \implies v_2 = \sqrt{\frac{2 G M_Z}{R_Z}} = \sqrt{2}\,v_1 \approx 11{,}2\ \mathrm{km/s}.
$$

### 3. kosmická rychlost (únik ze Sluneční soustavy)

Stejný princip jako u 2. kosmické rychlosti, ale pro únik z gravitačního pole Slunce ze vzdálenosti oběžné dráhy Země:
- Z klidu ($v_0 = 0$) ve vzdálenosti Země od Slunce by byla potřeba rychlost $42{,}1\ \mathrm{km/s}$.
- Oběžná rychlost Země kolem Slunce je přibližně $29{,}8\ \mathrm{km/s}$.
- Při startu ve směru oběhu Země tak v samotném poli Slunce stačí dodat rozdíl rychlostí $v_3 \approx 42{,}1 - 29{,}8 \approx 12{,}4\ \mathrm{km/s}$ (po započtení nutného překonání samotné gravitační jámy Země je třeba u povrchu Země přibližně $16{,}7\ \mathrm{km/s}$).

## Gravitační pole duté koule (slupková věta)

<span class="page-ref">str. 24</span>

Uvažujme tenkou homogenní kulovou slupku o poloměru $R$ a plošné hustotě hmotnosti $\sigma$ (hmotnost na jednotku plochy; celková hmotnost $M = 4\pi R^2 \sigma$). Chceme určit gravitační potenciál $\varphi(\vec{r})$ v bodě vzdáleném $r$ od středu slupky.

<figure class="diagram">
<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Geometrie výpočtu gravitačního potenciálu kulové slupky">
  <!-- Kulova slupka -->
  <circle cx="205" cy="112" r="82" fill="none" stroke="var(--diagram-accent)" stroke-width="2.5"/>
  <!-- Osa spojujici stred a testovaci bod -->
  <line x1="95" y1="112" x2="505" y2="112" stroke="var(--diagram-muted)" stroke-width="1.2" stroke-dasharray="5,4"/>
  <line x1="205" y1="18" x2="205" y2="205" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3,3"/>
  <!-- Stred a element dm -->
  <circle cx="205" cy="112" r="3" fill="var(--diagram-stroke)"/>
  <line x1="205" y1="112" x2="262" y2="53" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
  <circle cx="262" cy="53" r="4.5" fill="var(--diagram-accent3)"/>
  <text x="271" y="47" font-size="11.5" fill="var(--diagram-accent3)" font-style="italic">dm</text>
  <text x="223" y="79" font-size="12" fill="currentColor" font-style="italic">R</text>
  <!-- Spojnice u do testovaciho bodu -->
  <line x1="262" y1="53" x2="455" y2="112" stroke="var(--diagram-accent2)" stroke-width="2"/>
  <text x="366" y="74" font-size="12.5" fill="var(--diagram-accent2)" font-style="italic">u</text>
  <!-- Testovaci bod -->
  <circle cx="455" cy="112" r="4.5" fill="var(--diagram-stroke)"/>
  <text x="455" y="132" font-size="11.5" fill="currentColor" text-anchor="middle">bod r</text>
  <!-- Uhel theta -->
  <path d="M 235 112 A 30 30 0 0 0 226 91" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.2"/>
  <text x="242" y="102" font-size="12" fill="currentColor" font-style="italic">θ</text>
  <!-- Vzdalenost r -->
  <line x1="205" y1="158" x2="455" y2="158" stroke="var(--diagram-stroke)" stroke-width="1.1"/>
  <line x1="205" y1="153" x2="205" y2="163" stroke="var(--diagram-stroke)" stroke-width="1.1"/>
  <line x1="455" y1="153" x2="455" y2="163" stroke="var(--diagram-stroke)" stroke-width="1.1"/>
  <text x="330" y="175" font-size="12" fill="currentColor" text-anchor="middle" font-style="italic">r</text>
  <!-- Kosinova veta -->
  <text x="435" y="45" font-size="12" fill="var(--diagram-muted)" text-anchor="middle">u² = R² + r² − 2Rr cos θ</text>
</svg>
<figcaption>Výpočet gravitačního potenciálu kulové slupky o poloměru $R$ v bodě ve vzdálenosti $r$: vzdálenost $u$ k elementu $dm = \sigma R^2 \sin\theta\,d\varphi\,d\theta$ určuje kosinová věta.</figcaption>
</figure>

Z kosinové věty plyne vzdálenost $u$ mezi elementem plochy $dm = \sigma R^2 \sin\theta\,d\varphi\,d\theta$ a vyšetřovaným bodem:
$$
u^2 = R^2 + r^2 - 2 R r \cos\theta.
$$
Místo přímého integrování vektoru síly je mnohem jednodušší integrovat skalární potenciál $\varphi(\vec{r}) = \int \frac{-G\,dm}{|\vec{r} - \vec{r}'|}$:
$$
\varphi(\vec{r}) = -G \sigma \int_0^\pi R\,d\theta \int_0^{2\pi} R\sin\theta\,d\varphi\, \frac{1}{\sqrt{R^2 + r^2 - 2 R r \cos\theta}}.
$$
Integrace přes azimutální úhel $\varphi$ dá faktor $2\pi$. Rozšířením zlomku výrazem $2r$ dostaneme:
$$
\varphi(r) = -\frac{2\pi G \sigma R}{2r} \int_0^\pi \frac{2 r R \sin\theta\,d\theta}{\sqrt{R^2 + r^2 - 2 R r \cos\theta}}.
$$
Substitucí $z = R^2 + r^2 - 2 R r \cos\theta$, kde $dz = 2 R r \sin\theta\,d\theta$ a $\int z^{-1/2}\,dz = 2 z^{1/2}$, vyjde:
$$
\begin{aligned}
\varphi(r) &= -\pi \frac{G \sigma R}{r}\left[2\sqrt{R^2 + r^2 - 2 R r \cos\theta}\right]_0^\pi \\
&= -2\pi \sigma G \frac{R}{r}\left(\sqrt{R^2 + r^2 + 2 R r} - \sqrt{R^2 + r^2 - 2 R r}\right) \\
&= -2\pi \sigma G \frac{R}{r}\bigl(|R + r| - |R - r|\bigr).
\end{aligned}
$$

::: {.veta}
**Slupková věta.** Gravitační potenciál a síla tenké kulové slupky o hmotnosti $M = 4\pi R^2 \sigma$ jsou dány dvěma případy:

- **Vně slupky ($r \ge R$):** $|R + r| - |R - r| = 2R$, takže
  $$
  \varphi(r) = -4\pi R^2 \sigma G \frac{1}{r} = -G\frac{M}{r}.
  $$
  Slupka působí navenek přesně stejně jako **hmotný bod** o hmotnosti $M$ umístěný v jejím středu.
- **Uvnitř slupky ($r < R$):** $|R + r| - |R - r| = 2r$, takže
  $$
  \varphi(r) = -2\pi \sigma G \frac{R}{r}\cdot 2r = -4\pi \sigma G R = \text{konst.} \implies \vec{F} = -m\nabla\varphi = \vec{0}.
  $$
  Uvnitř duté kulové slupky je gravitační síla **nulová**.
:::

Díky linearitě gravitace (princip superpozice) můžeme libovolné **sféricky symetrické** těleso s hustotou $\rho(R)$ rozdělit na soustředné tenké slupky s $\sigma = \rho(R)\,dR$; vně tělesa se pak opět chová jako hmotný bod o celkové hmotnosti v jeho středu, zatímco uvnitř přispívají k gravitační síle pouze vrstvy ležící blíže ke středu ($R < r$).
