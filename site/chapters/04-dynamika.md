# Dynamika a neinerciální soustavy

<span class="page-ref">str. 10</span>

Dynamika zkoumá příčiny pohybu — tedy vztah mezi působícími silami a změnou pohybového stavu tělesa — a zabývá se také tím, jak se pohybové zákony mění při přechodu mezi různými vztažnými soustavami.

## Galileův princip relativity a inerciální soustavy

Uvažujme dvě kartézské vztažné soustavy $S$ (osy $x, y, z$, počátek $O$) a $S'$ (osy $x', y', z'$, počátek $O'$), které se vůči sobě posuvně pohybují. Poloha počátku $O'$ vůči $O$ je dána vektorem $\vec{R}(t)$. V klasické (nerelativistické) mechanice je **čas absolutní**: $t' = t$.

<figure class="diagram">
<svg viewBox="0 0 500 220" width="500" height="220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Inerciální soustava S a pohybující se soustava S', polohové vektory r = R + r'">
  <defs>
    <marker id="arr4a-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
    <marker id="arr4a-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/>
    </marker>
    <marker id="arr4a-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/>
    </marker>
    <marker id="arr4a-a3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent3)"/>
    </marker>
  </defs>
  <line x1="85" y1="165" x2="185" y2="165" stroke="var(--diagram-stroke)" stroke-width="1.6" marker-end="url(#arr4a-s)"/>
  <line x1="85" y1="165" x2="85" y2="68" stroke="var(--diagram-stroke)" stroke-width="1.6" marker-end="url(#arr4a-s)"/>
  <line x1="85" y1="165" x2="40" y2="205" stroke="var(--diagram-stroke)" stroke-width="1.6" marker-end="url(#arr4a-s)"/>
  <text x="68" y="182" fill="currentColor" font-size="13" font-style="italic">O</text>
  <text x="190" y="170" fill="currentColor" font-size="13" font-style="italic">x</text>
  <text x="72" y="64" fill="currentColor" font-size="13" font-style="italic">y</text>
  <text x="27" y="210" fill="currentColor" font-size="13" font-style="italic">z</text>
  <text x="48" y="50" fill="var(--diagram-muted)" font-size="13" font-weight="600">S</text>
  <line x1="255" y1="115" x2="365" y2="115" stroke="var(--diagram-accent)" stroke-width="1.6" marker-end="url(#arr4a-a)"/>
  <line x1="255" y1="115" x2="255" y2="28" stroke="var(--diagram-accent)" stroke-width="1.6" marker-end="url(#arr4a-a)"/>
  <line x1="255" y1="115" x2="215" y2="152" stroke="var(--diagram-accent)" stroke-width="1.6" marker-end="url(#arr4a-a)"/>
  <text x="237" y="131" fill="var(--diagram-accent)" font-size="13" font-style="italic">O′</text>
  <text x="370" y="120" fill="var(--diagram-accent)" font-size="13" font-style="italic">x′</text>
  <text x="240" y="25" fill="var(--diagram-accent)" font-size="13" font-style="italic">y′</text>
  <text x="202" y="156" fill="var(--diagram-accent)" font-size="13" font-style="italic">z′</text>
  <text x="218" y="26" fill="var(--diagram-accent)" font-size="13" font-weight="600">S′</text>
  <line x1="85" y1="165" x2="251" y2="116" stroke="var(--diagram-accent3)" stroke-width="2" marker-end="url(#arr4a-a3)"/>
  <line x1="85" y1="165" x2="334" y2="48" stroke="var(--diagram-accent2)" stroke-width="2.2" marker-end="url(#arr4a-a2)"/>
  <line x1="255" y1="115" x2="334" y2="50" stroke="var(--diagram-accent2)" stroke-width="2" stroke-dasharray="5,3" marker-end="url(#arr4a-a2)"/>
  <circle cx="338" cy="46" r="4" fill="var(--diagram-accent2)"/>
  <text x="348" y="47" fill="currentColor" font-size="13" font-style="italic">M</text>
  <text x="158" y="155" fill="var(--diagram-accent3)" font-size="14" font-style="italic">R⃗</text>
  <text x="188" y="96" fill="var(--diagram-accent2)" font-size="14" font-style="italic">r⃗</text>
  <text x="303" y="92" fill="var(--diagram-accent2)" font-size="14" font-style="italic">r⃗′</text>
  <text x="372" y="55" fill="var(--diagram-muted)" font-size="12">t′ = t</text>
  <text x="372" y="73" fill="var(--diagram-muted)" font-size="12">r⃗ = R⃗ + r⃗′</text>
</svg>
<figcaption>Obr. 4.1: Vztažné soustavy $S$ a $S'$ v relativním posuvném pohybu. Poloha bodu $M$ splňuje $\vec{r} = \vec{R} + \vec{r}'$.</figcaption>
</figure>

Pro polohu, rychlost a zrychlení bodu $M$ v obou soustavách platí:

$$\begin{aligned}
\vec{r} &= \vec{R} + \vec{r}', \\
\vec{v} &= \vec{u} + \vec{v}', & \text{kde } \vec{u} &= \frac{\mathrm{d}\vec{R}}{\mathrm{d}t} \text{ je \textbf{unášivá rychlost}}, \\
\vec{a} &= \vec{a}_u + \vec{a}', & \text{kde } \vec{a}_u &= \frac{\mathrm{d}^2\vec{R}}{\mathrm{d}t^2} \text{ je \textbf{unášivé zrychlení}}.
\end{aligned}$$

Zde $\vec{v}'$ a $\vec{a}'$ označují relativní rychlost a relativní zrychlení bodu $M$ vůči soustavě $S'$.

::: {.definice}
**Inerciální soustava.** Vztažná soustava, ve které se těleso (hmotný bod), jež s ničím neinteraguje, pohybuje rovnoměrně a přímočaře (nebo zůstává v klidu), se nazývá **inerciální soustava**.
:::

## Newtonovy pohybové zákony

::: {.veta}
**Newtonův 1. zákon (zákon setrvačnosti).** Inerciální vztažné soustavy existují.
:::

::: {.veta}
**Galileův princip relativity.** Zákony mechaniky jsou stejné ve všech inerciálních vztažných soustavách.
:::

Všechny soustavy $S$ spojené s inerciální soustavou $S'$ **Galileovou transformací** ($\vec{u} = \mathrm{d}\vec{R}/\mathrm{d}t = \text{konst.}$) jsou tedy rovněž inerciální:

$$\begin{aligned}
\vec{r} &= \vec{r}' + \vec{u} t, \\
\vec{v} &= \vec{v}' + \vec{u}, \\
\vec{a} &= \vec{a}'.
\end{aligned}$$

(Čas přitom volíme tak, aby v $t = 0$ bylo $\vec{r} = \vec{r}'$, i když to obecně není nutné.)

Pohybový stav hmotného bodu charakterizujeme **hybností** $\vec{p} = m\vec{v}$.

::: {.veta}
**Newtonův 2. zákon (zákon síly).** Časová změna pohybového stavu je dána působící silou:
$$\frac{\mathrm{d}\vec{p}}{\mathrm{d}t} = \vec{F}.$$
Pro těleso s **konstantní hmotností** $m$ přechází tento zákon na tvar
$$m\frac{\mathrm{d}\vec{v}}{\mathrm{d}t} = m\vec{a} = \vec{F}.$$
:::

> **Poznámka:** Rozdíl mezi obecným tvarem $\mathrm{d}\vec{p}/\mathrm{d}t = \vec{F}$ a zjednodušeným $m\vec{a} = \vec{F}$ je zásadní u systémů s proměnnou hmotností — například pro **reaktivní (raketové) pohony**.

### Aditivnost hybnosti a sil, Newtonův 3. zákon

<span class="page-ref">str. 11</span>

Jak hybnost $\vec{p}$, tak síla $\vec{F}$ jsou **vektorové, aditivní veličiny** — mají velikost, směr a působiště (polohu hmotného bodu).

Pro soustavu $N$ hmotných bodů je **celková hybnost** součtem hybností jednotlivých částic:

$$\vec{P} = \sum_{i=1}^{N} \vec{p}_i, \qquad \frac{\mathrm{d}\vec{P}}{\mathrm{d}t} = \sum_{i=1}^{N} \frac{\mathrm{d}\vec{p}_i}{\mathrm{d}t} = \sum_{i=1}^{N} \vec{F}_i.$$

Síly $\vec{F}_i$ působící na $i$-tou částici se skládají z:

- **vnějších (externích) sil** $\vec{F}_i^{\mathrm{EXT}}$ (např. vnější gravitační nebo elektrické pole),
- **vnitřních (vzájemných) sil** $\vec{F}_{ij}$, kterými částice $j$ působí na částici $i$.

Díky aditivnosti sil platí (běžné vektorové sčítání):

$$\vec{F}_i = \vec{F}_i^{\mathrm{EXT}} + \sum_{j \neq i} \vec{F}_{ij}.$$

Dosazením do rovnice pro celkovou hybnost a seskupením vzájemných sil do dvojic dostaneme:

$$\frac{\mathrm{d}\vec{P}}{\mathrm{d}t} = \sum_{i=1}^{N} \vec{F}_i^{\mathrm{EXT}} + \sum_{i < j} \bigl(\vec{F}_{ij} + \vec{F}_{ji}\bigr)$$

(ekvivalentně s $\frac{1}{2}\sum_{i \neq j}(\vec{F}_{ij} + \vec{F}_{ji})$, sčítáme přes všechny dvojice $i, j = 1, \dots, N$ s vynecháním $i = j$).

Pro **izolovaný systém** ($\vec{F}_i^{\mathrm{EXT}} = \vec{0}$ pro všechna $i$) dostáváme z druhého Newtonova zákona:

$$\frac{\mathrm{d}\vec{P}}{\mathrm{d}t} = \sum_{i < j} \bigl(\vec{F}_{ij} + \vec{F}_{ji}\bigr).$$

::: {.veta}
**Zákon zachování hybnosti a Newtonův 3. zákon (akce a reakce).** Celková hybnost izolovaného systému se zachovává právě tehdy, když se vzájemné síly mezi každými dvěma částicemi ruší:
$$\text{Zákon zachování hybnosti } (\vec{P} = \text{konst.}) \;\Longleftrightarrow\; \vec{F}_{ij} = -\vec{F}_{ji}.$$
Například u dvou dotýkajících se kvádrů $m_1$ a $m_2$ na podložce působí kvádr $1$ na kvádr $2$ silou $\vec{F}_{21}$ a kvádr $2$ na kvádr $1$ stejně velkou opačně orientovanou silou $\vec{F}_{12} = -\vec{F}_{21}$.
:::

::: {.poznamka}
**Dodatek — Integrální působení síly (impulz síly).** Integrací druhého Newtonova zákona od času $t_1$ do času $t_2$ dostáváme **impulz síly**:
$$\vec{I} = \Delta\vec{p} = \int_{t_1}^{t_2} \vec{F}\,\mathrm{d}t.$$
:::

## Neinerciální (rotující) soustavy

<span class="page-ref">str. 12</span>

::: {.priklad}
**Rotující vztažná soustava — výpočet po složkách.**
Uvažujme inerciální soustavu $S = (x, y, z)$ a soustavu $S' = (x', y', z')$, která se vůči $S$ rovnoměrně otáčí kolem společné osy $z = z'$ úhlovou rychlostí $\vec{\Omega} = (0, 0, \omega)$, kde $|\vec{\Omega}| = \omega = \text{konst.}$

Transformace souřadnic z $S$ do $S'$ je dána rotací o úhel $\omega t$:
$$\begin{aligned}
x' &= x\cos\omega t + y\sin\omega t, \\
y' &= -x\sin\omega t + y\cos\omega t, \\
z' &= z.
\end{aligned}$$

První časovou derivací získáme složky rychlosti v rotující soustavě:
$$\begin{aligned}
v_x' &= v_x\cos\omega t + v_y\sin\omega t \;\underbrace{-\omega x\sin\omega t + \omega y\cos\omega t}_{+\omega y'}, \\
v_y' &= -v_x\sin\omega t + v_y\cos\omega t \;\underbrace{-\omega x\cos\omega t - \omega y\sin\omega t}_{-\omega x'}, \\
v_z' &= v_z.
\end{aligned}$$

Druhou časovou derivací dostáváme složky zrychlení:
$$\begin{aligned}
a_x' &= a_x\cos\omega t + a_y\sin\omega t \;\underbrace{-2\omega v_x\sin\omega t + 2\omega v_y\cos\omega t}_{+2\omega(v_y' + \omega x')} \;\underbrace{-\omega^2 x\cos\omega t - \omega^2 y\sin\omega t}_{-\omega^2 x'}, \\
a_y' &= -a_x\sin\omega t + a_y\cos\omega t \;\underbrace{-2\omega v_x\cos\omega t - 2\omega v_y\sin\omega t}_{-2\omega(v_x' - \omega y')} \;\underbrace{+\omega^2 x\sin\omega t - \omega^2 y\cos\omega t}_{-\omega^2 y'}, \\
a_z' &= a_z.
\end{aligned}$$

Po sloučení členů s $\omega^2 x'$ a $\omega^2 y'$ vyjde přehledný výsledek:
$$\begin{aligned}
a_x' &= (a_x\cos\omega t + a_y\sin\omega t) + 2\omega v_y' + \omega^2 x', \\
a_y' &= (-a_x\sin\omega t + a_y\cos\omega t) - 2\omega v_x' + \omega^2 y', \\
a_z' &= a_z.
\end{aligned}$$

Výraz v závorce je inerciální zrychlení $\vec{a}$ vyjádřené v bázových vektorech rotující soustavy $S'$. K němu přibývají dva dodatečné členy:

- **Coriolisovo zrychlení:** $\vec{a}_C = -2\vec{\Omega}\times\vec{v}' = (2\omega v_y',\; -2\omega v_x',\; 0)$,
- **Odstředivé zrychlení:** $\vec{a}_o = -\vec{\Omega}\times(\vec{\Omega}\times\vec{r}') = (\omega^2 x',\; \omega^2 y',\; 0)$.

V neinerciálních soustavách se tyto členy (vynásobené hmotností $m$) projevují jako **fiktivní (setrvačné) síly** — Coriolisova a odstředivá síla.
:::

### Vektorové odvození pomocí rotující báze

<span class="page-ref">str. 13</span>

Totéž odvození lze provést elegantně vektorově. Jednotkové bázové vektory rotující soustavy $S'$ vyjádřené v inerciální soustavě $S$ jsou:

$$\begin{aligned}
\vec{e}_x' &= \bigl(\cos(\omega t),\; \sin(\omega t),\; 0\bigr), \\
\vec{e}_y' &= \bigl(-\sin(\omega t),\; \cos(\omega t),\; 0\bigr), \\
\vec{e}_z' &= (0,\; 0,\; 1),
\end{aligned}$$

přičemž $\vec{\Omega} = \omega\vec{e}_z' = \omega\vec{e}_z$. Jejich časové derivace splňují:

$$\begin{aligned}
\frac{\mathrm{d}\vec{e}_x'}{\mathrm{d}t} &= \omega\bigl(-\sin(\omega t),\; \cos(\omega t),\; 0\bigr) = \omega\vec{e}_y' = \vec{\Omega}\times\vec{e}_x', \\
\frac{\mathrm{d}\vec{e}_y'}{\mathrm{d}t} &= -\omega\bigl(\cos(\omega t),\; \sin(\omega t),\; 0\bigr) = -\omega\vec{e}_x' = \vec{\Omega}\times\vec{e}_y', \\
\frac{\mathrm{d}\vec{e}_z'}{\mathrm{d}t} &= \vec{0} = \vec{\Omega}\times\vec{e}_z'.
\end{aligned}$$

Pro libovolný vektor $\vec{u}$, který je **konstantní v rotující soustavě $S'$**, tedy platí

$$\frac{\mathrm{d}\vec{u}}{\mathrm{d}t} = \vec{\Omega}\times\vec{u}.$$

::: {.veta}
**Vztah mezi časovou derivací v inerciální a rotující soustavě.** Pro libovolný vektor $\vec{f} = f_x\vec{e}_x' + f_y\vec{e}_y' + f_z\vec{e}_z'$ vyjádřený v $S'$ platí:
$$\frac{\mathrm{d}\vec{f}}{\mathrm{d}t} = \left(\frac{\mathrm{d}\vec{f}}{\mathrm{d}t}\right)_R + \vec{\Omega}\times\vec{f},$$
kde index $R$ označuje časovou derivaci v **rotující soustavě** (tj. derivujeme pouze složky $f_x, f_y, f_z$, zatímco bázové vektory $\vec{e}_i'$ považujeme za stálé).
:::

Aplikujeme tento vztah dvakrát na polohový vektor $\vec{r}$ (pro konstantní $\vec{\Omega}$):

1. **Inerciální rychlost:**
   $$\vec{v}_I = \frac{\mathrm{d}\vec{r}}{\mathrm{d}t} = \left(\frac{\mathrm{d}\vec{r}}{\mathrm{d}t}\right)_R + \vec{\Omega}\times\vec{r} = \vec{v}_R + \vec{\Omega}\times\vec{r}.$$
2. **Inerciální zrychlení:**
   $$\begin{aligned}
   \vec{a}_I = \frac{\mathrm{d}\vec{v}_I}{\mathrm{d}t} &= \left(\frac{\mathrm{d}\vec{v}_I}{\mathrm{d}t}\right)_R + \vec{\Omega}\times\vec{v}_I \\
   &= \left(\frac{\mathrm{d}}{\mathrm{d}t}\bigl(\vec{v}_R + \vec{\Omega}\times\vec{r}\bigr)\right)_R + \vec{\Omega}\times\bigl(\vec{v}_R + \vec{\Omega}\times\vec{r}\bigr) \\
   &= \vec{a}_R + \vec{\Omega}\times\vec{v}_R + \vec{\Omega}\times\vec{v}_R + \vec{\Omega}\times(\vec{\Omega}\times\vec{r}).
   \end{aligned}$$

Vyjádřením zrychlení v rotující soustavě $\vec{a}_R$ získáme základní vztah pro neinerciální rotující soustavu:

$$\vec{a}_R = \vec{a}_I \;\underbrace{- 2\vec{\Omega}\times\vec{v}_R}_{\text{Coriolisovo zr.}} \;\underbrace{- \vec{\Omega}\times(\vec{\Omega}\times\vec{r})}_{\text{odstředivé zr.}}.$$

(Pokud by se v čase měnila i samotná úhlová rychlost $\vec{\Omega}(t)$, přibyl by navíc člen Eulerova zrychlení $-\dot{\vec{\Omega}}\times\vec{r}$.)

<figure class="diagram">
<svg viewBox="0 0 470 215" width="470" height="215" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Pohled shora na rotující soustavu: odstředivá a Coriolisova síla při pohybu rychlostí v_R">
  <defs>
    <marker id="arr4b-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
    <marker id="arr4b-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/>
    </marker>
    <marker id="arr4b-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/>
    </marker>
    <marker id="arr4b-a3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent3)"/>
    </marker>
  </defs>
  <circle cx="170" cy="112" r="88" fill="none" stroke="var(--diagram-muted)" stroke-width="1.3" stroke-dasharray="5,4"/>
  <path d="M 103 48 A 94 94 0 0 0 82 78" fill="none" stroke="var(--diagram-accent)" stroke-width="1.8" marker-end="url(#arr4b-a)"/>
  <circle cx="170" cy="112" r="9" fill="none" stroke="var(--diagram-accent)" stroke-width="1.6"/>
  <circle cx="170" cy="112" r="2.6" fill="var(--diagram-accent)"/>
  <text x="148" y="138" fill="var(--diagram-accent)" font-size="13" font-style="italic">Ω⃗ (ven)</text>
  <line x1="170" y1="112" x2="233" y2="62" stroke="var(--diagram-stroke)" stroke-width="1.8" marker-end="url(#arr4b-s)"/>
  <circle cx="236" cy="59" r="4.2" fill="var(--diagram-stroke)"/>
  <line x1="236" y1="59" x2="288" y2="18" stroke="var(--diagram-accent3)" stroke-width="2.4" marker-end="url(#arr4b-a3)"/>
  <line x1="236" y1="59" x2="279" y2="112" stroke="var(--diagram-accent2)" stroke-width="2.4" marker-end="url(#arr4b-a2)"/>
  <line x1="236" y1="59" x2="294" y2="64" stroke="var(--diagram-accent)" stroke-width="2.2" marker-end="url(#arr4b-a)"/>
  <text x="197" y="81" fill="currentColor" font-size="13" font-style="italic">r⃗</text>
  <text x="294" y="22" fill="var(--diagram-accent3)" font-size="13" font-style="italic">F⃗ₒ (odstředivá)</text>
  <text x="285" y="121" fill="var(--diagram-accent2)" font-size="13" font-style="italic">F⃗_C (Coriolisova)</text>
  <text x="299" y="69" fill="var(--diagram-accent)" font-size="13" font-style="italic">v⃗_R</text>
  <text x="58" y="47" fill="var(--diagram-accent)" font-size="12">rotace Ω</text>
  <text x="260" y="176" fill="var(--diagram-muted)" font-size="11">při pohledu ze strany +Ω⃗</text>
  <text x="260" y="191" fill="var(--diagram-muted)" font-size="11">stáčí F⃗_C pohyb vpravo od v⃗_R</text>
</svg>
<figcaption>Obr. 4.2: Setrvačné síly v rotující soustavě (pohled shora, $\vec{\Omega}$ míří k pozorovateli). Odstředivá síla $\vec{F}_o = -m\vec{\Omega}\times(\vec{\Omega}\times\vec{r})$ míří ven od osy, Coriolisova síla $\vec{F}_C = -2m\vec{\Omega}\times\vec{v}_R$ je kolmá na $\vec{v}_R$ a stáčí pohyb vpravo.</figcaption>
</figure>

## Šikmý vrh

<span class="page-ref">str. 14</span>

Klasickým příkladem aplikace Newtonových pohybových zákonů je **šikmý vrh** v homogenním tíhovém poli — jak jeho analytické řešení, tak numerická integrace pohybových rovnic (např. s odporem vzduchu) v přiložených Jupyter notebookech uvedených na konci kapitoly.

## Otáčivý ekvivalent Newtonových zákonů

Pro popis otáčivého pohybu hmotného bodu (nebo tuhého tělesa) kolem pevného bodu nebo osy zavádíme rotační analogie síly, hybnosti a hmotnosti:

- **Moment síly:**
  $$\vec{M} = \vec{r} \times \vec{F}.$$
- **Moment hybnosti:**
  $$\vec{b} = \vec{r} \times \vec{p}.$$
  Pro hmotný bod obíhající po kružnici v rovině kolmé k ose rotace ($\vec{r} \perp \vec{\Omega}$, tedy $\vec{r}\cdot\vec{\Omega} = 0$) platí s využitím $\vec{v} = \vec{\Omega}\times\vec{r}$:
  $$\vec{b} = m\,\vec{r}\times(\vec{\Omega}\times\vec{r}) = m(\vec{r}\cdot\vec{r})\vec{\Omega} = m r^2 \vec{\Omega} = I\vec{\Omega},$$
  kde $I = m r^2$ je **moment setrvačnosti** hmotného bodu vůči ose otáčení (obecně pro spojité těleso s hustotou $\rho(\vec{r})$ platí $I = \int_V \rho(\vec{r})\,r_\perp^2\,\mathrm{d}V$, kde $r_\perp$ je kolmá vzdálenost od osy rotace).
- **Druhá impulsová věta (otáčivý ekvivalent 2. Newtonova zákona):**
  $$\frac{\mathrm{d}\vec{b}}{\mathrm{d}t} = \vec{M}.$$

<figure class="diagram">
<svg viewBox="0 0 440 215" width="440" height="215" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Moment síly M = r x F a moment hybnosti b = r x p při otáčivém pohybu">
  <defs>
    <marker id="arr4c-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
    <marker id="arr4c-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/>
    </marker>
    <marker id="arr4c-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/>
    </marker>
    <marker id="arr4c-a3" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent3)"/>
    </marker>
  </defs>
  <ellipse cx="195" cy="142" rx="108" ry="30" fill="none" stroke="var(--diagram-muted)" stroke-width="1.5"/>
  <line x1="195" y1="142" x2="195" y2="28" stroke="var(--diagram-accent)" stroke-width="2.5" marker-end="url(#arr4c-a)"/>
  <line x1="195" y1="142" x2="195" y2="188" stroke="var(--diagram-muted)" stroke-width="1.2" stroke-dasharray="4,3"/>
  <path d="M 176 62 A 20 7 0 1 0 214 62" fill="none" stroke="var(--diagram-accent)" stroke-width="1.5" marker-end="url(#arr4c-a)"/>
  <line x1="195" y1="142" x2="298" y2="142" stroke="var(--diagram-stroke)" stroke-width="2" marker-end="url(#arr4c-s)"/>
  <circle cx="303" cy="142" r="4.5" fill="var(--diagram-stroke)"/>
  <line x1="303" y1="142" x2="275" y2="92" stroke="var(--diagram-accent2)" stroke-width="2.3" marker-end="url(#arr4c-a2)"/>
  <line x1="303" y1="142" x2="345" y2="105" stroke="var(--diagram-accent3)" stroke-width="2.1" marker-end="url(#arr4c-a3)"/>
  <circle cx="195" cy="142" r="3" fill="var(--diagram-stroke)"/>
  <text x="208" y="34" fill="var(--diagram-accent)" font-size="14" font-style="italic">Ω⃗, b⃗</text>
  <text x="208" y="51" fill="var(--diagram-accent)" font-size="12" font-style="italic">(b⃗ = r⃗ × p⃗)</text>
  <text x="242" y="135" fill="currentColor" font-size="14" font-style="italic">r⃗</text>
  <text x="178" y="156" fill="currentColor" font-size="12" font-style="italic">O</text>
  <text x="262" y="88" fill="var(--diagram-accent2)" font-size="14" font-style="italic">p⃗ = mv⃗</text>
  <text x="350" y="106" fill="var(--diagram-accent3)" font-size="14" font-style="italic">F⃗</text>
  <text x="32" y="114" fill="var(--diagram-muted)" font-size="12">M⃗ = r⃗ × F⃗</text>
  <text x="32" y="132" fill="var(--diagram-muted)" font-size="12">db⃗/dt = M⃗</text>
</svg>
<figcaption>Obr. 4.3: Moment hybnosti $\vec{b} = \vec{r}\times\vec{p}$ a moment síly $\vec{M} = \vec{r}\times\vec{F}$ při otáčivém pohybu hmotného bodu.</figcaption>
</figure>

## Úvod do energie: volný pád

::: {.priklad}
**Volný pád a zákon zachování mechanické energie.**
Hmotný bod o hmotnosti $m$ pustíme v čase $t_0 = 0$ z výšky $h$ bez počáteční rychlosti v homogenním tíhovém poli ($\vec{g}$ míří svisle dolů). Počáteční podmínky jsou $z(0) = h$ a $\dot{z}(0) = 0$.

Pohybová rovnice a její integrace:
$$\begin{aligned}
\ddot{z} &= -g, \\
\dot{z} &= v_0 - gt = -gt, \\
z &= -\frac{1}{2}gt^2 + h.
\end{aligned}$$

Z posledního vztahu vyjádříme časový člen a postupně rovnici upravíme:
$$\begin{aligned}
\frac{1}{2}gt^2 + z &= h \qquad &&/\cdot g, \\
\frac{1}{2}g^2 t^2 + gz &= gh \qquad &&/\cdot m, \\
\frac{1}{2}mg^2 t^2 + mgz &= mgh.
\end{aligned}$$
Protože $v = |\dot{z}| = gt$, dostáváme **zákon zachování mechanické energie (ZZME)**:
$$\frac{1}{2}mv^2 + mgz = mgh = \text{konst.}$$
:::

Zavádíme zde základní pojmy energetického popisu pohybu:

- **Kinetická energie:** $E_k = \frac{1}{2}mv^2$.
- **Potenciální energie:** $V(z)$ (pro homogenní tíhové pole $V(z) = mgz$).
- **Celková mechanická energie:** $E = E_k + V(z)$.
- **Souvislost se silou** (konzervativní pole):
  $$F = -mg = -\frac{\partial V}{\partial z}.$$

## Doprovodné Jupyter notebooky

- [`05_numericka_integrace.ipynb`](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/05_numericka_integrace.ipynb) — úvod do numerické integrace pohybových rovnic
- [`06_sikmy_vrh_analyticky.ipynb`](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/06_sikmy_vrh_analyticky.ipynb) — analytické řešení šikmého vrhu
- [`07_sikmy_vrh_numericky.ipynb`](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/07_sikmy_vrh_numericky.ipynb) — numerická simulace šikmého vrhu s odporem vzduchu
