# Práce, energie, srážky a disipace

*Doprovodné notebooky:* [08_gradient.ipynb](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/08_gradient.ipynb) (gradient, konzervativní pole a ekvipotenciální plochy), [09_pruzna_zrazka.ipynb](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/09_pruzna_zrazka.ipynb) (simulace pružných a nepružných srážek).

## Konzervativní síly, gradient a potenciál

<span class="page-ref">str. 15</span>

Uvažujme nejprve obecně jednorozměrný pohyb částice o hmotnosti $m$ s celkovou mechanickou energií
$$
E = \frac{1}{2} m v^2 + V(x).
$$
Časovou derivací dostaneme
$$
\frac{dE}{dt} = m v \frac{dv}{dt} + \frac{dV}{dx}\frac{dx}{dt} = v\left[m \frac{dv}{dt} + \frac{dV}{dx}\right].
$$
Pokud na částici působí síla tvaru
$$
F(x) = -\frac{dV}{dx},
$$
pak podle 2. Newtonova zákona platí $m \frac{dv}{dt} = F = -\frac{dV}{dx}$, takže $\frac{dE}{dt} = 0$ — **mechanická energie se zachovává**. V jedné dimenzi (1D) můžeme k libovolné síle $F(x)$ závislé jen na poloze vždy sestrojit potenciální energii:
$$
V(x) = -\int_{x_0}^{x} F(x')\,dx' + C,
$$
kde $C$ je libovolná aditivní konstanta (volba nulové hladiny potenciální energie).

::: {.poznamka}
**Poznámka k zápisu v poznámkách.** V ručně psaném skenu je u jednorozměrného vztahu pro $V(x)$ omylem vynecháno znaménko mínus; vzhledem k definici $F = -dV/dx$ musí být správně $V(x) = -\int_{x_0}^{x} F(x')\,dx' + C$.
:::

### Zobecnění do tří dimenzí

Ve 3D zůstává mechanická energie zachována pro **konzervativní síly**, které lze vyjádřit jako záporný gradient skalární potenciální energie $V(x,y,z)$:
$$
\vec{F} = -\nabla V = \left(-\frac{\partial V}{\partial x},\ -\frac{\partial V}{\partial y},\ -\frac{\partial V}{\partial z}\right).
$$
Operátor $\nabla$ (*nabla*) vytváří ze skalární funkce vektorové pole zvané **gradient**. Jednotlivé složky tvoří **parciální derivace**, definované například pro souřadnici $x$ jako
$$
\frac{\partial V(x,y,z)}{\partial x} = \lim_{h \to 0} \frac{V(x+h,y,z) - V(x,y,z)}{h}.
$$

Užitečné identity pro radiální vzdálenost $r = |\vec{r}| = \sqrt{x^2 + y^2 + z^2}$:
$$
\nabla r = \frac{\vec{r}}{r}, \qquad \nabla \left(\frac{1}{r}\right) = -\frac{\vec{r}}{r^3}.
$$

::: {.veta}
**Podmínka konzervativnosti silového pole.** Aby k silovému poli $\vec{F}(\vec{r})$ existovala skalární potenciální energie $V(\vec{r})$ taková, že $\vec{F} = -\nabla V$, musí platit rovnost křížových parciálních derivací:
$$
\frac{\partial F_i}{\partial x_j} = \frac{\partial F_j}{\partial x_i} \qquad \left(= -\frac{\partial^2 V}{\partial x_i \partial x_j} = -\frac{\partial^2 V}{\partial x_j \partial x_i}\right).
$$
Ekvivalentně (na jednoduše souvislé oblasti) musí mít silové pole nulovou rotaci:
$$
\nabla \times \vec{F} = \vec{0}, \qquad \text{kde}\quad
\nabla \times \vec{F} =
\begin{vmatrix}
\vec{i} & \vec{j} & \vec{k} \\
\partial_x & \partial_y & \partial_z \\
F_x & F_y & F_z
\end{vmatrix}.
$$
:::

Typické příklady konzervativních sil:

- **Pružina (Hookův zákon):** $V(x) = \frac{1}{2} k x^2$,
- **Gravitační a elektrostatické pole:** $V(r) \propto \frac{1}{r}$,
- **Homogenní tíhové pole:** $V(\vec{r}) = m g z$.

## Práce a okamžitý výkon

Pro obecné síly (i nekonzervativní) dostáváme časovou derivací kinetické energie $E_k = \frac{1}{2} m \vec{v}\cdot\vec{v}$:
$$
\frac{dE_k}{dt} = \vec{v}\cdot\left(m\frac{d\vec{v}}{dt}\right) = \vec{F}\cdot\vec{v} = P,
$$
což je **okamžitý výkon** síly $\vec{F}$. Integrací přes časový interval $[t_1, t_2]$ získáme **práci** (jednotkou je joule, $\mathrm{J}$):
$$
W = \Delta E_k = \int_{t_1}^{t_2} \vec{F}\cdot\vec{v}\,dt = \int_{A}^{B} \vec{F}\cdot d\vec{s} \quad [\mathrm{J}].
$$

Platí-li $\nabla \times \vec{F} = \vec{0}$, pak vykonaná práce **nezávisí na tvaru trajektorie** (například mezi body $A$ a $B$ po křivkách $s_1$ a $s_2$), ale pouze na koncových bodech:
$$
W_{AB}^{(1)} = W_{AB}^{(2)} = V(A) - V(B) = -\bigl(V(B) - V(A)\bigr).
$$
Jde o trojrozměrnou obdobu základní věty integrálního počtu $\int_a^b \frac{df}{dx}\,dx = f(b) - f(a)$. (V ručně psaném skenu je u $W_{AB}$ opět vynecháno záporné znaménko před $V(B)-V(A)$.)

## Kvalitativní vlastnosti jednorozměrného pohybu

<span class="page-ref">str. 16</span>

Znalost průběhu potenciální energie $V(x)$ umožňuje okamžitě popsat pohyb částice bez přímého řešení pohybové rovnice. Představme si například kuličku valící se po zvlněném profilu $z(x)$ bez opuštění povrchu („nemůže vyletět“), kde $V(x) = mgz(x)$ a
$$
E = \frac{1}{2} m v^2 + mgz(x) = \text{konst.}
$$
V místech, kde celková energie protíná křivku $V(x)$, je kinetická energie nulová ($v = 0$) — jde o **body obratu**. Pohyb je možný pouze tam, kde $V(x) \le E$.

<figure class="diagram">
<svg viewBox="0 0 600 265" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Jednorozměrná potenciální energie V(x) s body obratu, stabilní a nestabilní rovnováhou">
  <defs>
    <marker id="ch5-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
    <marker id="ch5-arrow-acc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/>
    </marker>
  </defs>
  <!-- Osy -->
  <line x1="55" y1="230" x2="565" y2="230" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#ch5-arrow)"/>
  <line x1="65" y1="240" x2="65" y2="25" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#ch5-arrow)"/>
  <text x="572" y="234" font-size="13" fill="currentColor" font-style="italic">x</text>
  <text x="36" y="30" font-size="13" fill="currentColor" font-style="italic">V(x)</text>
  <!-- Potencialni krivka -->
  <path d="M 75 215 C 125 140, 155 72, 200 72 C 250 72, 285 190, 355 190 C 425 190, 465 110, 515 35" fill="none" stroke="var(--diagram-accent)" stroke-width="2.6"/>
  <!-- Hladina energie E -->
  <line x1="65" y1="115" x2="520" y2="115" stroke="var(--diagram-stroke)" stroke-width="1.4" stroke-dasharray="6,4"/>
  <text x="48" y="119" font-size="13" fill="currentColor" font-style="italic">E</text>
  <!-- Oscilacni oblast -->
  <path d="M 275 130 C 310 205, 405 205, 435 130" fill="none" stroke="var(--diagram-accent2)" stroke-width="1.6" stroke-dasharray="3,3" marker-start="url(#ch5-arrow-acc)" marker-end="url(#ch5-arrow-acc)"/>
  <text x="355" y="140" font-size="12" fill="var(--diagram-accent2)" text-anchor="middle">oscilace</text>
  <!-- Unik do -inf -->
  <path d="M 140 120 Q 112 152 88 188" fill="none" stroke="var(--diagram-accent3)" stroke-width="1.6" stroke-dasharray="4,3" marker-end="url(#ch5-arrow)"/>
  <text x="115" y="218" font-size="11.5" fill="var(--diagram-accent3)" text-anchor="middle">únik do −∞</text>
  <!-- Body obratu -->
  <circle cx="145" cy="115" r="3.8" fill="var(--diagram-stroke)"/>
  <circle cx="261" cy="115" r="3.8" fill="var(--diagram-stroke)"/>
  <circle cx="457" cy="115" r="3.8" fill="var(--diagram-stroke)"/>
  <text x="261" y="103" font-size="11" fill="var(--diagram-muted)" text-anchor="middle">bod obratu</text>
  <text x="457" y="103" font-size="11" fill="var(--diagram-muted)" text-anchor="middle">bod obratu</text>
  <!-- Rovnovazne body -->
  <circle cx="200" cy="72" r="4.5" fill="var(--diagram-accent3)"/>
  <line x1="200" y1="77" x2="200" y2="230" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="2,3"/>
  <text x="200" y="50" font-size="11.5" fill="var(--diagram-accent3)" text-anchor="middle">nestabilní</text>
  <text x="200" y="63" font-size="11.5" fill="var(--diagram-accent3)" text-anchor="middle">rovnováha</text>
  <circle cx="355" cy="190" r="4.5" fill="var(--diagram-accent2)"/>
  <line x1="355" y1="195" x2="355" y2="230" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="2,3"/>
  <text x="355" y="248" font-size="11.5" fill="var(--diagram-accent2)" text-anchor="middle">stabilní rovnováha</text>
  <text x="200" y="248" font-size="11.5" fill="var(--diagram-muted)" text-anchor="middle">dV/dx = 0</text>
  <!-- Kulicka -->
  <circle cx="385" cy="183" r="6" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
</svg>
<figcaption>Kvalitativní rozbor 1D pohybu v potenciálu $V(x)$: při dané energii $E$ koná částice v potenciálové jámě oscilace mezi body obratu; vlevo od bariéry uniká do $-\infty$.</figcaption>
</figure>

**Rovnovážný bod** nastává tam, kde je částice v klidu ($v = 0$) a výsledná síla je nulová:
$$
F = 0 \iff \frac{dV}{dx} = 0.
$$
- **Lokální minimum** ($d^2V/dx^2 > 0$): **stabilní** rovnovážný bod — malá výchylka vede k oscilacím kolem rovnováhy.
- **Lokální maximum** ($d^2V/dx^2 < 0$): **nestabilní** rovnovážný bod — nepatrná výchylka způsobí vzdalování částice od rovnováhy.

## Srážky těles a zpětný ráz

::: {.priklad}
**Příklad: Pružná srážka.** Označme veličiny po srážce čárkou ($'$). Při dokonale pružné srážce dvou izolovaných těles o hmotnostech $m_1$ a $m_2$ platí jak **zákon zachování hybnosti (ZZH)**, tak **zákon zachování mechanické energie (ZZE)**:
$$
\begin{aligned}
m_1 \vec{v}_1 + m_2 \vec{v}_2 &= m_1 \vec{v}_1' + m_2 \vec{v}_2', \\
\frac{1}{2} m_1 v_1^2 + \frac{1}{2} m_2 v_2^2 &= \frac{1}{2} m_1 v_1'^2 + \frac{1}{2} m_2 v_2'^2.
\end{aligned}
$$
V rovině (2D) máme **4 neznámé** složky rychlostí ($\vec{v}_1', \vec{v}_2'$), ale jen **3 skalární rovnice**; v prostoru (3D) máme **6 neznámých** a jen **4 rovnice**. Pro obecné řešení potřebujeme ještě **zákon zachování momentu hybnosti** — jsou-li známé polohy $\vec{r}_1, \vec{r}_2$ v okamžiku kontaktu, platí:
$$
\vec{r}_1 \times \vec{p}_1 + \vec{r}_2 \times \vec{p}_2 = \vec{r}_1 \times \vec{p}_1' + \vec{r}_2 \times \vec{p}_2'.
$$
(U hladkých koulí navíc směr předaného impulzu určuje spojnice jejich středů.)
:::

### Pružná srážka v 1D

V jednorozměrném případě se rovnice zjednoduší na soustavu pro hybnosti $p_i = m_i v_i$:
$$
\begin{aligned}
p_1 + p_2 &= p_1' + p_2', \\
\frac{p_1^2}{m_1} + \frac{p_2^2}{m_2} &= \frac{p_1'^2}{m_1} + \frac{p_2'^2}{m_2}.
\end{aligned}
$$
Přímé dosazení $p_2' = p_1 + p_2 - p_1'$ do energetické rovnice vede na
$$
\frac{p_1^2}{m_1} + \frac{p_2^2}{m_2} = \frac{p_1'^2}{m_1} + \frac{1}{m_2}\left(p_1^2 + p_2^2 + p_1'^2 + 2p_1 p_2 - 2p_1 p_1' - 2p_2 p_1'\right),
$$
tedy na kvadratickou rovnici pro $p_1'$:
$$
\left(\frac{1}{m_1} + \frac{1}{m_2}\right) p_1'^2 - \frac{2}{m_2}(p_1 + p_2)\,p_1' - \frac{p_1^2}{m_1} + \frac{2 p_1 p_2}{m_2} + \frac{p_1^2}{m_2} = 0.
$$
Tato cesta pomocí kvadratického vzorce „jde, ale je to ošklivé“.

<span class="page-ref">str. 17</span>

Mnohem elegantnější je rozložit rozdíl čtverců v energetické rovnici:
$$
\begin{aligned}
\frac{1}{m_1}\left(p_1^2 - p_1'^2\right) &= \frac{1}{m_2}\left(p_2'^2 - p_2^2\right), \\
\frac{1}{m_1}(p_1 - p_1')(p_1 + p_1') &= \frac{1}{m_2}(p_2' - p_2)(p_2' + p_2).
\end{aligned}
$$
Ze zákona zachování hybnosti víme, že $p_1 - p_1' = p_2' - p_2$ a $p_2' = p_1 + p_2 - p_1'$. Pro netriviální srážku ($p_1' \neq p_1$) můžeme tento faktor vykrátit:
$$
\begin{aligned}
\frac{1}{m_1}(p_1 + p_1') &= \frac{1}{m_2}(p_2' + p_2), \\
\frac{m_2}{m_1}(p_1 + p_1') &= 2p_2 + p_1 - p_1', \\
p_1'\left(1 + \frac{m_2}{m_1}\right) &= 2p_2 + p_1\left(1 - \frac{m_2}{m_1}\right).
\end{aligned}
$$
Odtud získáme výsledné hybnosti po pružné srážce v 1D:
$$
p_1' = \frac{p_1(m_1 - m_2) + 2 m_1 p_2}{m_1 + m_2},
$$
a dosazením do $p_2' = p_1 + p_2 - p_1'$:
$$
p_2' = \frac{p_1(m_1+m_2) + p_2(m_1+m_2) - p_1(m_1-m_2) - 2m_1 p_2}{m_1 + m_2} = \frac{2 m_2 p_1 + (m_2 - m_1) p_2}{m_1 + m_2}.
$$

### Speciální případy

- **Stejné hmotnosti, druhý terč v klidu** ($m_1 = m_2$, $p_2 = 0$):
  $$
  p_1' = 0, \qquad p_2' = p_1.
  $$
  První těleso se zastaví a předá veškerou hybnost i energii druhému (princip Newtonovy kolébky).
- **Odraz od mnohem těžšího tělesa v klidu** ($p_2 = 0$, $m_2 \gg m_1$):
  $$
  p_1' = \frac{-p_1\left(1 - \frac{m_1}{m_2}\right)}{1 + \frac{m_1}{m_2}} \xrightarrow{\;m_1/m_2 \ll 1\;} -p_1.
  $$
  Lehké těleso se odrazí zpět téměř se stejnou velikostí hybnosti a obráceným směrem (jako míček od zdi).

::: {.poznamka}
**Pozor: nepružná srážka.** Při nepružné srážce **neplatí zákon zachování mechanické energie** — část kinetické energie se přemění na vnitřní energii (teplo, deformaci, vazební energii). Například u „lepkavých koulí“ (dokonale nepružná srážka), které se po srážce spojí, zůstává však **zákon zachování hybnosti** nadále v platnosti (nejsou-li přítomny vnější síly):
$$
m_1 \vec{v}_1 + m_2 \vec{v}_2 = (m_1 + m_2)\vec{v}.
$$
:::

::: {.priklad}
**Příklad: Zpětný ráz.** Dělo (nebo puška) o hmotnosti $M$ vystřelí projektil o hmotnosti $m$, přičemž se uvolní mechanická energie $E$. Soustava je zpočátku v klidu. Najděme rychlost projektilu $v$ a rychlost zpětného rázu $V$ ($v > 0$, $V < 0$).

Ze zákona zachování hybnosti a energie platí:
$$
M V + m v = 0 \implies M^2 V^2 = m^2 v^2, \qquad \frac{1}{2} M V^2 + \frac{1}{2} m v^2 = E.
$$
Dosazením $V^2 = \frac{m^2}{M^2} v^2$ do energetické rovnice dostaneme
$$
\frac{1}{2}\frac{m^2 v^2}{M} + \frac{1}{2} m v^2 = E \implies \frac{1}{2} v^2 \left(m + \frac{m^2}{M}\right) = E,
$$
a tedy
$$
v^2 = \frac{2 M E}{m(M + m)} \implies v = \sqrt{\frac{2 M E}{m(M + m)}}.
$$
(Vidíme, že $E = \frac{1}{2}mv^2\left(1 + \frac{m}{M}\right)$; pro $M \gg m$ získá téměř veškerou energii lehký projektil.)
:::

## Nekonzervativní síly: tření a odpor prostředí

<span class="page-ref">Dodatek 17</span>

Nekonzervativní (disipativní) síly **nezachovávají mechanickou energii** — převádějí ji například na teplo.

### „Suché tření“ (Coulombův model)

Uvažujme kvádr tažený po vodorovné podložce silou $\vec{F}$. Velikost přítlačné (normálové) síly podložky označme $N$ (na vodorovné podložce $N = F_p = Mg$). Rozlišujeme:

- **Statické (klidové) tření:** dokud je těleso v klidu ($v = 0$), brání rozjezdu síla až do maximální hodnoty
  $$
  F_{ts,\max} = \mu_s N \qquad (\text{pro } F < \mu_s N \text{ zůstává } v = 0,\ f_t = F).
  $$
- **Dynamické (kinetické) tření:** při pohybu ($v > 0$) působí proti směru rychlosti síla
  $$
  F_{td} = \mu_k N,
  $$
  která v základním modelu **nezávisí na rychlosti**.

Součinitele tření jsou bezrozměrné ($[\mu] = 1$) a experimentálně platí $\mu_k < \mu_s$.

<figure class="diagram">
<svg viewBox="0 0 600 205" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Grafy suchého tření: zrychlení a(F) a třecí síla ft(v)">
  <defs>
    <marker id="ch5f-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
  </defs>
  <!-- Levy graf: a(F) -->
  <line x1="45" y1="165" x2="275" y2="165" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#ch5f-arrow)"/>
  <line x1="55" y1="175" x2="55" y2="25" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#ch5f-arrow)"/>
  <text x="280" y="169" font-size="13" fill="currentColor" font-style="italic">F</text>
  <text x="36" y="30" font-size="13" fill="currentColor" font-style="italic">a</text>
  <!-- nulove zrychleni do mu_s N -->
  <line x1="55" y1="165" x2="155" y2="165" stroke="var(--diagram-accent)" stroke-width="2.6"/>
  <!-- extrapolace od mu_k N -->
  <line x1="115" y1="165" x2="155" y2="132" stroke="var(--diagram-muted)" stroke-width="1.3" stroke-dasharray="4,3"/>
  <line x1="155" y1="165" x2="155" y2="132" stroke="var(--diagram-muted)" stroke-width="1.1" stroke-dasharray="2,3"/>
  <!-- linearni rust pro F > mu_s N -->
  <line x1="155" y1="132" x2="258" y2="48" stroke="var(--diagram-accent)" stroke-width="2.6"/>
  <circle cx="155" cy="132" r="3.5" fill="var(--diagram-accent)"/>
  <text x="115" y="185" font-size="11.5" fill="currentColor" text-anchor="middle">μₖN</text>
  <text x="155" y="185" font-size="11.5" fill="currentColor" text-anchor="middle">μₛN</text>
  <text x="205" y="72" font-size="11.5" fill="var(--diagram-accent)" text-anchor="middle">(F − Fₖ) / m</text>
  <!-- Pravy graf: f_t(v) -->
  <line x1="345" y1="165" x2="565" y2="165" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#ch5f-arrow)"/>
  <line x1="355" y1="175" x2="355" y2="25" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#ch5f-arrow)"/>
  <text x="571" y="169" font-size="13" fill="currentColor" font-style="italic">v</text>
  <text x="333" y="30" font-size="13" fill="currentColor" font-style="italic">fₜ</text>
  <!-- staticky bod s -->
  <circle cx="355" cy="65" r="4.2" fill="var(--diagram-accent3)"/>
  <text x="370" y="69" font-size="11.5" fill="var(--diagram-accent3)">s (μₛN)</text>
  <!-- kineticka konstantni krivka k -->
  <line x1="355" y1="102" x2="545" y2="102" stroke="var(--diagram-accent2)" stroke-width="2.6"/>
  <circle cx="355" cy="102" r="3.5" fill="none" stroke="var(--diagram-accent2)" stroke-width="1.8"/>
  <text x="530" y="92" font-size="11.5" fill="var(--diagram-accent2)">k (μₖN)</text>
  <text x="450" y="140" font-size="11" fill="var(--diagram-muted)" text-anchor="middle">nezávisí na rychlosti</text>
</svg>
<figcaption>Model suchého tření: vlevo závislost zrychlení $a$ na tažné síle $F$, vpravo závislost třecí síly $f_t$ na rychlosti $v$ (skok ze statické hodnoty $\mu_s N$ na nižší kinetickou hodnotu $\mu_k N$).</figcaption>
</figure>

::: {.priklad}
**Příklad: Nakloněná rovina s třením.** Těleso o hmotnosti $M$ spočívá na nakloněné rovině se sklonem $\alpha$. Tíhová síla $F_g = Mg$ se rozkládá na normálovou složku $N = F_g \cos\alpha$ a tečnou složku $F = F_g \sin\alpha$. Jaký je **kritický úhel**, při kterém těleso začne klouzat?

Podmínka rozjezdu zní:
$$
F > \mu_s N \implies F_g \sin\alpha > \mu_s F_g \cos\alpha \implies \tan\alpha > \mu_s \implies \alpha > \arctan \mu_s.
$$
(Pro úhly $\alpha \in [0, \pi/2)$ funkce $\tan\alpha$ monotónně roste od $0$ do $+\infty$, takže průsečík s vodorovnou přímkou $\mu_s$ určuje jediný kritický úhel $\alpha_{\mathrm{krit}} = \arctan\mu_s$.)
:::

### „Mokré tření“ (viskózní odpor)

Při **malých rychlostech** (přesněji při malém Reynoldsově čísle $\mathrm{Re}$) v kapalině nebo plynu je odporová síla úměrná rychlosti:
$$
\vec{F} = -\gamma \vec{v},
$$
kde $\gamma > 0$ je koeficient viskózního odporu. Pohybová rovnice tělesa o hmotnosti $m$ s počáteční podmínkou $v(0) = v_0$ (bez dalších sil) zní:
$$
\dot{v} = -\frac{\gamma}{m} v \iff \frac{dv}{dt} = -\frac{\gamma}{m} v.
$$
Jde o **lineární, obyčejnou, homogenní diferenciální rovnici s konstantními koeficienty**. Zkusíme řešení ve tvaru $v(t) = a e^{bt}$ a dosadíme:
$$
a b e^{bt} = -\frac{\gamma}{m} a e^{bt} \implies b = -\frac{\gamma}{m}.
$$
Z počáteční podmínky $v(0) = a = v_0$ plyne exponenciální útlum rychlosti:
$$
v(t) = v_0 e^{-\frac{\gamma}{m} t}.
$$

## Síla zachovávající energii bez potenciálu: Lorentzova síla

<span class="page-ref">Dodatek 17-2</span>

V přednáškových poznámkách je tato část nadepsána jako *„konzervativní síla, která nemá potenciál“*. Přesněji řečeno: magnetická část Lorentzovy síly závisí na rychlosti, nelze ji tedy zapsat jako $-\nabla V(\vec{r})$, přesto však **zachovává kinetickou energii částice**.

Na částici s nábojem $q$ pohybující se rychlostí $\vec{v}$ v magnetickém poli $\vec{B}$ (bez elektrického pole) působí **Lorentzova síla**:
$$
\vec{F}_L = q\,\vec{v} \times \vec{B}.
$$
Její okamžitý výkon je nulový, protože vektorový součin $\vec{v} \times \vec{B}$ je vždy kolmý na $\vec{v}$:
$$
P = \vec{F}_L \cdot \vec{v} = q(\vec{v} \times \vec{B})\cdot\vec{v} = 0.
$$
Magnetické pole tedy **nemění kinetickou energii** (ani velikost rychlosti $v$), mění pouze směr pohybu. (Oproti tomu elektrické pole působí silou $\vec{F} = q\vec{E}$, která práci konat může.)

::: {.priklad}
**Příklad: Hmotnostní spektrometr.** Ionty vzniklé žhavením a ionizací jsou nejprve urychleny homogenním elektrickým polem $\vec{E}$ na dráze $d$ (urychlovací napětí $U = Ed$). Poté vstoupí kolmo do homogenního magnetického pole $\vec{B}$ (směřujícího z nákresny), kde opíší půlkružnici o poloměru $R$ a dopadnou na detektor (měření proudu) ve vzdálenosti $2R$ od vstupního otvoru.

<figure class="diagram">
<svg viewBox="0 0 600 220" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schéma hmotnostního spektrometru">
  <defs>
    <marker id="ch5m-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/>
    </marker>
    <marker id="ch5m-arrow-s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
  </defs>
  <!-- Urychlovaci prostor -->
  <line x1="90" y1="138" x2="210" y2="138" stroke="var(--diagram-stroke)" stroke-width="2.2"/>
  <line x1="90" y1="178" x2="210" y2="178" stroke="var(--diagram-stroke)" stroke-width="2.2"/>
  <!-- sterbina -->
  <line x1="142" y1="138" x2="158" y2="138" stroke="var(--diagram-bg, white)" stroke-width="4"/>
  <line x1="150" y1="174" x2="150" y2="142" stroke="var(--diagram-accent2)" stroke-width="1.8" marker-end="url(#ch5m-arrow-s)"/>
  <text x="115" y="162" font-size="12" fill="var(--diagram-accent2)" font-style="italic">E</text>
  <!-- vzdalenost d -->
  <line x1="196" y1="138" x2="196" y2="178" stroke="var(--diagram-muted)" stroke-width="1.2" marker-start="url(#ch5m-arrow-s)" marker-end="url(#ch5m-arrow-s)"/>
  <text x="206" y="162" font-size="12" fill="currentColor" font-style="italic">d</text>
  <text x="150" y="198" font-size="11.5" fill="var(--diagram-muted)" text-anchor="middle">žhavení a ionizace</text>
  <!-- Magneticke pole B ven z nakresny -->
  <circle cx="80" cy="60" r="10" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.5"/>
  <circle cx="80" cy="60" r="2.2" fill="var(--diagram-stroke)"/>
  <text x="54" y="65" font-size="14" fill="currentColor" font-style="italic">B</text>
  <!-- Pulkruznice iontu -->
  <path d="M 150 138 A 115 115 0 0 1 380 138" fill="none" stroke="var(--diagram-accent)" stroke-width="2.5" stroke-dasharray="6,4" marker-end="url(#ch5m-arrow)"/>
  <!-- Vektor rychlosti -->
  <line x1="150" y1="138" x2="150" y2="96" stroke="var(--diagram-accent)" stroke-width="2" marker-end="url(#ch5m-arrow)"/>
  <text x="160" y="108" font-size="12.5" fill="var(--diagram-accent)" font-style="italic">v</text>
  <!-- Detektor -->
  <line x1="250" y1="138" x2="495" y2="138" stroke="var(--diagram-stroke)" stroke-width="2.4"/>
  <path d="M 280 138 q -5 10 0 20 t 0 20" fill="none" stroke="var(--diagram-muted)" stroke-width="1.3"/>
  <path d="M 315 138 q -5 10 0 20 t 0 20" fill="none" stroke="var(--diagram-muted)" stroke-width="1.3"/>
  <path d="M 350 138 q -5 10 0 20 t 0 20" fill="none" stroke="var(--diagram-muted)" stroke-width="1.3"/>
  <path d="M 380 138 q -5 10 0 20 t 0 20" fill="none" stroke="var(--diagram-muted)" stroke-width="1.3"/>
  <path d="M 415 138 q -5 10 0 20 t 0 20" fill="none" stroke="var(--diagram-muted)" stroke-width="1.3"/>
  <path d="M 450 138 q -5 10 0 20 t 0 20" fill="none" stroke="var(--diagram-muted)" stroke-width="1.3"/>
  <text x="380" y="198" font-size="11.5" fill="var(--diagram-muted)" text-anchor="middle">detektor (měření proudu)</text>
  <!-- Stred a polomer R -->
  <circle cx="265" cy="138" r="3" fill="var(--diagram-stroke)"/>
  <line x1="150" y1="138" x2="265" y2="138" stroke="var(--diagram-muted)" stroke-width="1.1" stroke-dasharray="3,2"/>
  <text x="208" y="130" font-size="12" fill="currentColor" text-anchor="middle" font-style="italic">R</text>
  <text x="322" y="130" font-size="12" fill="currentColor" text-anchor="middle" font-style="italic">R</text>
</svg>
<figcaption>Princip hmotnostního spektrometru: ionty urychlené polem $\vec{E}$ na dráze $d$ opisují v kolmém magnetickém poli $\vec{B}$ půlkružnici o poloměru $R$ úměrném $\sqrt{m/q}$.</figcaption>
</figure>

Protože $\vec{F}_L$ vyvolává pouze normálové zrychlení (je stále kolmá na $\vec{v}$), je velikost rychlosti konstantní a iont se pohybuje rovnoměrně po kružnici o poloměru $R$:
$$
m\frac{d\vec{v}}{dt} = q\,\vec{v}\times\vec{B} \implies m\frac{v^2}{R} = q v B.
$$
Rychlost při vstupu do magnetického pole určíme z práce elektrického pole:
$$
\frac{1}{2} m v^2 = q E d \implies v = \sqrt{\frac{2 q E d}{m}}.
$$
Dosazením do rovnice kruhového pohybu a umocněním na druhou dostaneme:
$$
\frac{m}{R}\sqrt{\frac{2 q E d}{m}} = q B \implies 2\frac{m}{R^2} q E d = q^2 B^2,
$$
a odtud měrný poměr hmotnosti a náboje:
$$
\frac{m}{q} = \frac{1}{2}\frac{R^2 B^2}{E d}.
$$
Zde $R$ je **změřený** poloměr dráhy, zatímco magnetická indukce $B$ a urychlovací napětí $U = Ed$ jsou **známé a nastavené** na přístroji.
:::
