# Vlnění a akustika

<span class="page-ref">str. 61</span>

## Odvození vlnové rovnice

Uvažujme jednorozměrný diskrétní řetízek stejných hmotných bodů o hmotnosti $m$, rozmístěných v rovnovážné vzdálenosti $a$ a spojených sousedními pružinkami o tuhosti $k$ (v rukopise značeno $k$ / $\xi$). Označme výchylku $n$-tého hmotného bodu z rovnovážné polohy jako $x_n(t)$.

Výsledná síla od levé a pravé pružinky působící na $n$-tý bod je:

$$m\,\frac{\mathrm{d}^2 x_n}{\mathrm{d}t^2} = k(x_{n+1} - x_n) - k(x_n - x_{n-1}) = k(x_{n+1} + x_{n-1} - 2x_n)$$

Přejdeme-li ke **kontinuální limitě** ($a \to 0$), nahradíme diskrétní index spojitou polohovou souřadnicí $x = na$ a výchylku zapíšeme jako spojitou funkci $y(x, t)$. Taylorův rozvoj sousedních výchylek dává:

$$y(x \pm a, t) = y(x, t) \pm a\,\frac{\partial y}{\partial x} + \frac{1}{2}a^2\,\frac{\partial^2 y}{\partial x^2} + \dots$$

Po dosazení do pohybové rovnice se nulté i první derivace přesně odečtou:

$$m\,\frac{\partial^2 y}{\partial t^2} = k\left[2y(x) + a\frac{\partial y}{\partial x} - a\frac{\partial y}{\partial x} - 2y(x) + a^2\frac{\partial^2 y}{\partial x^2}\right] = ka^2\,\frac{\partial^2 y}{\partial x^2}$$

::: {.veta}
**Jednorozměrná vlnová rovnice.**
$$\frac{\partial^2 y}{\partial t^2} - \frac{ka^2}{m}\,\frac{\partial^2 y}{\partial x^2} = 0 \qquad \Longleftrightarrow \qquad \frac{\partial^2 y}{\partial x^2} - \frac{1}{c^2}\,\frac{\partial^2 y}{\partial t^2} = 0$$
kde $c$ je **rychlost šíření vlny** (např. rychlost zvuku). Pro náš řetízek platí $c = a\sqrt{\frac{k}{m}}$; pro podélné vlnění v pružné tyči o Youngově modulu $E$ a hustotě $\rho$ je $c = \sqrt{\frac{E}{\rho}}$.
:::

::: {.poznamka}
V rukopise na str. 61 a str. 63 se při přepisu síly pružinky dostal mezi členy znaménkový omyl ($+$ místo $-$ ve vlnové rovnici). Správná hyperbolická vlnová rovnice má vždy opačná znaménka u prostorové a časové druhé derivace.
:::

<figure class="diagram">
<svg viewBox="0 0 640 165" width="640" height="165" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Diskrétní řetízek hmotných bodů a pružinek pro odvození vlnové rovnice">
<defs>
<marker id="arr-w" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/></marker>
</defs>
<!-- Equilibrium grid lines -->
<line x1="120" y1="30" x2="120" y2="115" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="260" y1="30" x2="260" y2="115" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="400" y1="30" x2="400" y2="115" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<line x1="540" y1="30" x2="540" y2="115" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<!-- Distance a bracket -->
<line x1="120" y1="36" x2="260" y2="36" stroke="var(--diagram-accent2)" stroke-width="1.4" marker-start="url(#arr-w)" marker-end="url(#arr-w)"/>
<text x="190" y="30" text-anchor="middle" font-size="12" font-weight="600" fill="var(--diagram-accent2)">a</text>
<!-- Springs (zigzag) -->
<polyline points="25,80 42,80 49,70 59,90 69,70 79,90 89,70 96,80 120,80" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<polyline points="120,80 150,80 159,68 171,92 183,68 195,92 207,68 219,92 231,68 240,80 284,80" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<polyline points="284,80 302,80 309,70 319,90 329,70 339,90 349,70 359,90 366,80 388,80" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<polyline points="388,80 416,80 425,68 437,92 449,68 461,92 473,68 485,92 497,68 506,80 540,80" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<polyline points="540,80 562,80 569,70 579,90 589,70 599,90 606,80 620,80" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
<!-- Masses (slightly displaced) -->
<circle cx="120" cy="80" r="10" fill="var(--diagram-accent)" stroke="var(--diagram-stroke)" stroke-width="1.5"/>
<circle cx="284" cy="80" r="10" fill="var(--diagram-accent)" stroke="var(--diagram-stroke)" stroke-width="1.5"/>
<circle cx="388" cy="80" r="10" fill="var(--diagram-accent)" stroke="var(--diagram-stroke)" stroke-width="1.5"/>
<circle cx="540" cy="80" r="10" fill="var(--diagram-accent)" stroke="var(--diagram-stroke)" stroke-width="1.5"/>
<!-- Spring labels -->
<text x="195" y="109" text-anchor="middle" font-size="11.5" font-style="italic" fill="currentColor">k</text>
<text x="334" y="109" text-anchor="middle" font-size="11.5" font-style="italic" fill="currentColor">k</text>
<text x="461" y="109" text-anchor="middle" font-size="11.5" font-style="italic" fill="currentColor">k</text>
<!-- Mass labels -->
<text x="120" y="132" text-anchor="middle" font-size="11" fill="currentColor">xₙ₋₁</text>
<text x="260" y="132" text-anchor="middle" font-size="11" fill="var(--diagram-muted)">na</text>
<text x="284" y="148" text-anchor="middle" font-size="11" font-weight="600" fill="var(--diagram-accent)">xₙ</text>
<text x="400" y="132" text-anchor="middle" font-size="11" fill="var(--diagram-muted)">(n+1)a</text>
<text x="540" y="132" text-anchor="middle" font-size="11" fill="currentColor">xₙ₊₂</text>
<text x="284" y="61" text-anchor="middle" font-size="11.5" font-style="italic" fill="currentColor">m</text>
<!-- Displacement arrow -->
<line x1="260" y1="98" x2="282" y2="98" stroke="var(--diagram-accent)" stroke-width="1.6" marker-end="url(#arr-w)"/>
</svg>
<figcaption>Diskrétní model pružného prostředí: řetízek hmotných bodů o hmotnosti $m$ spojených pružinkami tuhosti $k$ s rovnovážnou roztečí $a$.</figcaption>
</figure>

### Řešení pro postupující vlnu

Harmonická vlna postupující ve směru kladné osy $x$ má tvar:

$$y(x, t) = A\sin(kx - \omega t) \qquad \text{nebo} \qquad y(x, t) = A\cos(kx - \omega t)$$

Dosazením do vlnové rovnice získáme **disperzní vztah**:

$$\omega = c k$$

kde:

- $k = \dfrac{2\pi}{\lambda}$ je **vlnové číslo** ($\lambda$ je vlnová délka),
- $\omega = \dfrac{2\pi}{T}$ je **úhlová frekvence** ($T$ je perioda).

### Vlnová rovnice ve 3D a polarizace

V obecném trojrozměrném prostředí má vlnová rovnice tvar:

- nehomogenní prostředí: $\nabla\cdot(c^2\nabla y) - \dfrac{\partial^2 y}{\partial t^2} = 0$,
- homogenní prostředí: $c^2\nabla^2 y - \dfrac{\partial^2 y}{\partial t^2} = 0$.

Rovinná postupující vlna se zapisuje v reálném nebo komplexním tvaru:

$$\vec{y}(\vec{r}, t) = \vec{A}\sin(\vec{k}\cdot\vec{r} - \omega t) \qquad \text{resp.} \qquad \vec{y}(\vec{r}, t) = \vec{A}\,\mathrm{e}^{\mathrm{i}(\vec{k}\cdot\vec{r} - \omega t)}$$

- $\vec{k}$ je **vlnový vektor** o velikosti $|\vec{k}| = \frac{2\pi}{\lambda}$, mířící ve směru šíření vlny.
- $\vec{A}$ určuje amplitudu a **polarizaci** vlny:
  - $\vec{A} \parallel \vec{k}$ — **podélné (longitudinální) vlnění**,
  - $\vec{A} \perp \vec{k}$ — **příčné (transverzální) vlnění** *(vyžaduje nenulový modul pružnosti ve smyku $G \ne 0$, v jednoduchých tekutinách se tedy nešíří)*.

Vlnění existuje i v nemechanickém kontextu — příkladem je světlo (**elektromagnetické vlnění**), kde kmitající veličinou je intenzita elektrického pole $\vec{E}$ (a magnetického pole $\vec{B}$).

---

<span class="page-ref">str. 62</span>

*Princip superpozice:* protože je vlnová rovnice lineární, je součet libovolných dvou jejích řešení $u_1 + u_2$ opět řešením.

## Klasifikace vlnění

### Podle periodicity

- **Harmonické vlnění** — čistá sinusovka/kosinusovka s jedinou frekvencí.
- **Periodické vlnění** — obecný opakující se profil (např. zaoblená obdélníková vlna), který lze rozložit na součet harmonických složek.
- **Aperiodické vlnění** — např. prostorově tlumený kmitavý impuls nebo nepravidelné fluktuace, jaké se vyskytují například v **turbulenci**.

### Podle geometrie vlnoploch

- **Rovinná vlna** — vlnový vektor je všude stejný: $\vec{k} = \mathrm{konst.}$
- **Sférická (kulová) vlna** — pro sféricky symetrickou vlnu $y(r, t)$ má Laplacián tvar $\nabla^2 y = \frac{1}{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial y}{\partial r}\right)$, takže vlnová rovnice zní:
  $$\frac{1}{r^2}\frac{\partial}{\partial r}\!\left(r^2\frac{\partial y}{\partial r}\right) - \frac{1}{c^2}\,\frac{\partial^2 y}{\partial t^2} = 0$$
  Řešením pro odcházející kulovou vlnu je:
  $$y(r, t) = \frac{a}{r}\,\mathrm{e}^{\mathrm{i}(kr - \omega t)}$$
  Amplituda klesá nepřímo úměrně vzdálenosti $r$ od zdroje (intenzita tedy klesá jako $1/r^2$).

*(Pozn.: v rukopise na str. 62 je časový člen sférické vlnové rovnice zapsán zkráceně bez koeficientu $-1/c^2$ a druhé derivace.)*

## Zvuk

Zvuk v tekutinách je **podélné vlnění**, kde kmitající veličinou $y(x, t)$ je tlak (přesněji odchylka tlaku od rovnovážné hodnoty). Rychlost zvuku je dána vztahem:

$$c = \sqrt{\left(\frac{\partial p}{\partial \rho}\right)_S}$$

kde derivace probíhá při **konstantní entropii** (adiabatický proces). Pro vzduch za běžných podmínek vychází $c \approx 340\ \mathrm{m/s}$.

Hladina akustického tlaku se měří v decibelech na logaritmické škále:

$$I\ [\mathrm{dB(A)}] = 20\log_{10}\!\left(\frac{p_e}{p_{\text{ref}}}\right)$$

kde $p_e$ je amplituda (efektivní hodnota) tlakové vlny a $p_{\text{ref}} = 2 \times 10^{-5}\ \mathrm{Pa}$ je referenční práh slyšení. *(Pozn.: v rukopise je uvedeno $2 \times 10^{-6}\ \mathrm{Pa}$; standardní hodnota prahu slyšení pro vzduch je $20\ \mu\mathrm{Pa} = 2 \times 10^{-5}\ \mathrm{Pa}$.)*

---

<span class="page-ref">str. 63</span>

## Dopplerův jev

Uvažujme zdroj vlnění, který se pohybuje rychlostí $v_s$ vůči prostředí. Rychlost šíření vlny $c$ je vlastností prostředí a na pohybu zdroje nezávisí ($c_\pm = c_0 = c$). V klidu platí $\frac{\lambda_0}{T_0} = c$ a $f_0 = \frac{c}{\lambda_0}$.

Během jedné periody $T_0$ se zdroj posune o vzdálenost $v_s T_0$, takže vlnoplochy se před zdrojem zhušťují ($\lambda_-$) a za zdrojem rozvolňují ($\lambda_+$):

$$\lambda_\pm = \lambda_0 \pm v_s T_0 = \lambda_0 \pm v_s\,\frac{\lambda_0}{c} = \lambda_0\left(1 \pm \frac{v_s}{c}\right)$$

Pozorovaná frekvence je pak:

$$f_\pm = \frac{c}{\lambda_\pm} = \frac{c}{\lambda_0\left(1 \pm \dfrac{v_s}{c}\right)} = f_0\,\frac{c}{c \pm v_s}$$

kde znaménko $+$ platí pro vzdalující se zdroj (pokles frekvence) a $-$ pro přibližující se zdroj (zvýšení frekvence).

<figure class="diagram">
<svg viewBox="0 0 640 165" width="640" height="165" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Dopplerův jev pro pohybující se zdroj vlnění">
<defs>
<marker id="arr-dopp" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/></marker>
<marker id="arr-dl" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/></marker>
</defs>
<!-- Center line -->
<line x1="25" y1="88" x2="615" y2="88" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4 3"/>
<!-- Wave: stretched behind source (left), compressed ahead (right) -->
<path d="M 35,88 Q 75,38 115,88 Q 155,138 195,88 Q 235,38 275,88 Q 315,138 355,88 Q 375,38 395,88 Q 415,138 435,88 Q 455,38 475,88 Q 495,138 515,88 Q 535,38 555,88 Q 575,138 595,88" fill="none" stroke="var(--diagram-accent)" stroke-width="2.4"/>
<!-- Moving source dot -->
<circle cx="355" cy="88" r="8" fill="var(--diagram-accent2)" stroke="var(--diagram-stroke)" stroke-width="1.5"/>
<line x1="365" y1="88" x2="412" y2="88" stroke="var(--diagram-accent2)" stroke-width="2" marker-end="url(#arr-dopp)"/>
<text x="355" y="114" text-anchor="middle" font-size="11.5" font-weight="600" fill="var(--diagram-accent2)">zdroj (vₛ)</text>
<!-- Stretched wavelength lambda+ -->
<line x1="115" y1="36" x2="275" y2="36" stroke="var(--diagram-accent)" stroke-width="1.4" marker-start="url(#arr-dl)" marker-end="url(#arr-dl)"/>
<text x="195" y="28" text-anchor="middle" font-size="12" font-weight="600" fill="var(--diagram-accent)">λ₊ = λ₀ + vₛT₀</text>
<text x="195" y="150" text-anchor="middle" font-size="11" fill="var(--diagram-muted)">nižší frekvence (červený posuv)</text>
<!-- Compressed wavelength lambda- -->
<line x1="435" y1="36" x2="515" y2="36" stroke="var(--diagram-accent)" stroke-width="1.4" marker-start="url(#arr-dl)" marker-end="url(#arr-dl)"/>
<text x="475" y="28" text-anchor="middle" font-size="12" font-weight="600" fill="var(--diagram-accent)">λ₋ = λ₀ − vₛT₀</text>
<text x="505" y="150" text-anchor="middle" font-size="11" fill="var(--diagram-muted)">vyšší frekvence (modrý posuv)</text>
</svg>
<figcaption>Dopplerův jev: před pohybujícím se zdrojem (rychlost $v_s$) se vlna stlačuje na kratší vlnovou délku $\lambda_-$, za zdrojem se natahuje na $\lambda_+$.</figcaption>
</figure>

**Příklad v astronomii:** U vzdalující se hvězdy se spektrální emisní čára (např. vodíku H) posouvá k delším vlnovým délkám (**červený posuv**, *redshift*); u přibližující se hvězdy naopak ke kratším vlnovým délkám (**modrý posuv**, *blueshift*).

## Odraz od stěny a stojaté vlnění

### Odraz od pevné stěny

Při odrazu vlnění od pevné stěny v $x = 0$ musí výchylka struny splňovat okrajovou podmínku:

$$y(0, t) = 0$$

*(Pozn.: toto platí pro výchylku struny nebo rychlost tekutiny kolmou ke stěně — **neplatí** to však pro akustický tlak, u něhož je na pevné stěně nulová derivace $\frac{\partial p}{\partial x}(0, t) = 0$, tedy kmitna tlaku.)*

Okrajovou podmínku elegantně splníme metodou zrcadlení: k dopadající vlně $u_1(x, t)$ přičteme „imaginární“ vlnu $u_2(x, t)$ opačné fáze šířící se zpoza zrcadla opačným směrem:

$$u(x, t) = u_1(x, t) + u_2(x, t)$$

### Stojaté vlnění — půlvlnný rezonátor

Uvažujme strunu délky $L$ pevně uchycenou na obou koncích: $y(0, t) = 0$ a $y(L, t) = 0$. Řešení 1D vlnové rovnice $\frac{\partial^2 y}{\partial x^2} - \frac{1}{c^2}\frac{\partial^2 y}{\partial t^2} = 0$ ve tvaru stojaté vlny je:

$$y(x, t) = A\sin(kx)\sin(\omega t), \qquad \omega = c k$$

Podmínka $y(0, t) = 0$ je splněna automaticky a z podmínky $y(L, t) = 0$ plyne kvantování vlnových čísel a vlnových délek:

$$k_n = n\,\frac{\pi}{L}, \qquad \lambda_n = \frac{2L}{n}, \qquad n = 1, 2, 3, \dots$$

Taková soustava (např. kytarová struna) se nazývá **půlvlnný rezonátor**.

---

<span class="page-ref">str. 64</span>

### Čtvrtvlnný ($1/4$-vlnný) rezonátor

Je-li rezonátor v jednom konci pevný/uzavřený ($x = 0$) a v druhém konci volný/otevřený ($x = L$), platí okrajové podmínky:

$$y(0, t) = 0, \qquad y(L, t) = \text{max} \quad \Longleftrightarrow \quad \frac{\partial y}{\partial x}(L, t) = 0$$

To vyžaduje, aby se do délky $L$ vešel lichý počet čtvrtvln:

$$k_n = \frac{2\pi}{\lambda_n} = (2n - 1)\,\frac{\pi}{2L}, \qquad \lambda_n = \frac{4L}{2n - 1}, \qquad n = 1, 2, 3, \dots$$

<figure class="diagram">
<svg viewBox="0 0 640 225" width="640" height="225" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Stojaté vlnění v půlvlnném a čtvrtvlnném rezonátoru">
<!-- Left: Half-wave resonator -->
<g transform="translate(20,16)">
<text x="140" y="14" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Půlvlnný rezonátor (struna)</text>
<!-- Mode n=1 -->
<line x1="30" y1="62" x2="250" y2="62" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M 30,62 Q 140,26 250,62" fill="none" stroke="var(--diagram-accent)" stroke-width="2"/>
<path d="M 30,62 Q 140,98 250,62" fill="none" stroke="var(--diagram-accent)" stroke-width="1.4" stroke-dasharray="4 3"/>
<text x="262" y="66" font-size="10.5" fill="var(--diagram-accent)">n=1</text>
<!-- Mode n=2 -->
<line x1="30" y1="118" x2="250" y2="118" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M 30,118 Q 85,84 140,118 Q 195,152 250,118" fill="none" stroke="var(--diagram-accent2)" stroke-width="2"/>
<path d="M 30,118 Q 85,152 140,118 Q 195,84 250,118" fill="none" stroke="var(--diagram-accent2)" stroke-width="1.4" stroke-dasharray="4 3"/>
<text x="262" y="122" font-size="10.5" fill="var(--diagram-accent2)">n=2</text>
<!-- Mode n=3 -->
<line x1="30" y1="174" x2="250" y2="174" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M 30,174 Q 66.7,142 103.3,174 Q 140,206 176.7,174 Q 213.3,142 250,174" fill="none" stroke="var(--diagram-accent3)" stroke-width="2"/>
<path d="M 30,174 Q 66.7,206 103.3,174 Q 140,142 176.7,174 Q 213.3,206 250,174" fill="none" stroke="var(--diagram-accent3)" stroke-width="1.4" stroke-dasharray="4 3"/>
<text x="262" y="178" font-size="10.5" fill="var(--diagram-accent3)">n=3</text>
<!-- Fixed walls -->
<line x1="30" y1="36" x2="30" y2="196" stroke="var(--diagram-stroke)" stroke-width="2.6"/>
<line x1="250" y1="36" x2="250" y2="196" stroke="var(--diagram-stroke)" stroke-width="2.6"/>
<text x="140" y="206" text-anchor="middle" font-size="10.5" fill="currentColor">y(0) = 0, y(L) = 0  |  λₙ = 2L / n</text>
</g>
<!-- Right: Quarter-wave resonator -->
<g transform="translate(340,16)">
<text x="140" y="14" text-anchor="middle" font-size="13" font-weight="600" fill="currentColor">Čtvrtvlnný rezonátor</text>
<!-- Mode n=1 -->
<line x1="30" y1="74" x2="250" y2="74" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M 30,74 Q 140,34 250,34" fill="none" stroke="var(--diagram-accent)" stroke-width="2"/>
<path d="M 30,74 Q 140,114 250,114" fill="none" stroke="var(--diagram-accent)" stroke-width="1.4" stroke-dasharray="4 3"/>
<text x="262" y="78" font-size="10.5" fill="var(--diagram-accent)">n=1</text>
<!-- Mode n=2 -->
<line x1="30" y1="154" x2="250" y2="154" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="3 3"/>
<path d="M 30,154 Q 66.7,118 103.3,118 Q 140,118 176.7,154 Q 213.3,190 250,190" fill="none" stroke="var(--diagram-accent2)" stroke-width="2"/>
<path d="M 30,154 Q 66.7,190 103.3,190 Q 140,190 176.7,154 Q 213.3,118 250,118" fill="none" stroke="var(--diagram-accent2)" stroke-width="1.4" stroke-dasharray="4 3"/>
<text x="262" y="158" font-size="10.5" fill="var(--diagram-accent2)">n=2</text>
<!-- Fixed left wall only -->
<line x1="30" y1="36" x2="30" y2="196" stroke="var(--diagram-stroke)" stroke-width="2.6"/>
<!-- Open end dashed -->
<line x1="250" y1="36" x2="250" y2="196" stroke="var(--diagram-muted)" stroke-width="1.2" stroke-dasharray="3 4"/>
<text x="140" y="206" text-anchor="middle" font-size="10.5" fill="currentColor">y(0) = 0, ∂ₓy(L) = 0  |  λₙ = 4L / (2n−1)</text>
</g>
</svg>
<figcaption>Základní a vyšší harmonické módy stojatého vlnění v půlvlnném rezonátoru s pevnými konci (vlevo) a v čtvrtvlnném rezonátoru s jedním pevným a jedním volným koncem (vpravo).</figcaption>
</figure>

### Rychlost šíření vlnění na struně

Pro příčné vlnění na napjaté struně platí:

$$c = \sqrt{\frac{F_t}{\mu}}$$

kde $F_t$ je tahová síla (pnutí) ve struně a $\mu$ je délková hustota struny (hmotnost připadající na jednotku délky).
