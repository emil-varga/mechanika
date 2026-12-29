# Kmitání a spřažené oscilátory

## Problém dvou těles a omezený problém tří těles <span class="page-ref">str. 25</span>

Než se začneme věnovat samotnému kmitání (například vibracím dvouatomových molekul), ukažme si ještě obecné zjednodušení problému dvou těles vzájemně působících centrální silou.

Mějme dvě hmotná tělesa o hmotnostech $m_1, m_2$ s polohovými vektory $\vec{r}_1, \vec{r}_2$, která na sebe působí prostřednictvím potenciální energie závislé pouze na jejich vzájemné vzdálenosti:

$$V(|\vec{r}_1 - \vec{r}_2|) = V(r), \qquad \vec{r} = \vec{r}_1 - \vec{r}_2.$$

Pohybové rovnice obou těles znějí:

$$\begin{aligned}
m_1 \frac{\mathrm{d}^2 \vec{r}_1}{\mathrm{d}t^2} &= -\nabla_{\vec{r}_1} V = -\nabla V, \\
m_2 \frac{\mathrm{d}^2 \vec{r}_2}{\mathrm{d}t^2} &= -\nabla_{\vec{r}_2} V = +\nabla V,
\end{aligned}$$

kde $\nabla \equiv \nabla_{\vec{r}}$ označuje gradient podle relativního vektoru $\vec{r} = \vec{r}_1 - \vec{r}_2$ (proto $\nabla_{\vec{r}_2} V = -\nabla_{\vec{r}} V$).

Sečtením obou rovnic dostaneme:

$$\frac{\mathrm{d}^2}{\mathrm{d}t^2}\left(m_1 \vec{r}_1 + m_2 \vec{r}_2\right) = \vec{0}.$$

Odtud plyne, že polohový vektor těžiště

$$\vec{R} = \frac{m_1 \vec{r}_1 + m_2 \vec{r}_2}{m_1 + m_2}$$

se pohybuje rovnoměrně přímočaře (nejsou-li přítomny vnější síly). Soustavu spojenou s těžištěm lze proto zvolit jako inerciální vztažnou soustavu.

Vydělíme-li nyní první rovnici hmotností $m_1$, druhou hmotností $m_2$ a odečteme druhou od první, získáme rovnici pro relativní polohu $\vec{r}$:

$$\frac{\mathrm{d}^2 \vec{r}}{\mathrm{d}t^2} = -\left(\frac{1}{m_1} + \frac{1}{m_2}\right)\nabla V.$$

::: {.veta}
**Věta (Redukce problému dvou těles):** Relativní pohyb dvou těles v izolované soustavě s centrální interakcí $V(|\vec{r}_1 - \vec{r}_2|)$ je ekvivalentní pohybu jediného tělesa s **redukovanou hmotností** $\mu$ v centrálním potenciálu $V(r)$:
$$\mu \frac{\mathrm{d}^2 \vec{r}}{\mathrm{d}t^2} = -\nabla V, \qquad \mu = \frac{m_1 m_2}{m_1 + m_2}.$$
:::

### Omezený problém tří těles – Lagrangeovy body

Uvažujme dvě hmotná tělesa $m_1, m_2$ ve vzájemné vzdálenosti $r$, která kolem společného těžiště obíhají po kruhových drahách, a třetí zkušební těleso se zanedbatelnou hmotností $m_3 \ll m_1, m_2$. Pro kruhovou dráhu dvojice $m_1, m_2$ platí rovnost odstředivé a gravitační síly:

$$\mu r \omega^2 = G\frac{m_1 m_2}{r^2} \implies \omega^2 = G\frac{m_1 + m_2}{r^3},$$

kde vektor úhlové rychlosti $\vec{\omega}$ prochází středem rotace (těžištěm soustavy).

::: {.poznamka}
**Poznámka k rukopisu:** V originálních poznámkách je u výrazu pro $\omega$ omylem vynechána druhá mocnina (správně je $\omega^2 = G(m_1 + m_2)/r^3$). Obdobně je v Coriolisově členu obrácené pořadí vektorového součinu; správné znaménko Coriolisovy síly v rotující soustavě je $-2m_3 \vec{\omega} \times \dot{\vec{r}}_3$.
:::

Pohybovou rovnici tělesa $m_3$ v rotující vztažné soustavě (za předpokladu, že $\vec{r}_3$ leží v rovině oběhu kolmo na $\vec{\omega}$) zapíšeme jako:

$$m_3 \ddot{\vec{r}}_3 = -2m_3 \vec{\omega} \times \dot{\vec{r}}_3 + m_3 \omega^2 \vec{r}_3 - m_3 \nabla V(\vec{r}_3),$$

kde gravitační potenciál na jednotku hmotnosti vyvolaný tělesy $m_1, m_2$ je

$$V(\vec{r}_3) = -G\left(\frac{m_1}{r_{13}} + \frac{m_2}{r_{23}}\right), \qquad \vec{r}_{13} = \vec{r}_1 - \vec{r}_3, \quad \vec{r}_{23} = \vec{r}_2 - \vec{r}_3.$$

Hledáme rovnovážná řešení, při nichž těleso $m_3$ v rotující soustavě zůstává v klidu, tj. $\dot{\vec{r}}_3 = \vec{0}$ a $\ddot{\vec{r}}_3 = \vec{0}$. Coriolisova síla vymizí a dostaneme podmínku:

$$\omega^2 \vec{r}_3 = \nabla V(\vec{r}_3).$$

V rovině oběhu představuje tato vektorová rovnost soustavu **2 nelineárních rovnic o 2 neznámých**. Tato soustava má přesně **5 řešení**, tzv. **Lagrangeových bodů**:

- $L_1, L_2, L_3$: leží na spojnici těles $m_1$ a $m_2$ ($L_1$ mezi tělesy, $L_2$ za $m_2$, $L_3$ za $m_1$);
- $L_4, L_5$: tvoří s tělesy $m_1$ a $m_2$ **rovnostranný trojúhelník** (na každé straně spojnice jeden bod; v rukopisu je drobným přepsáním uvedeno „rovnoramenný trojúhelník“).

## Malé kmity <span class="page-ref">str. 26</span>

Velmi široká třída fyzikálních soustav koná v blízkosti rovnovážné polohy malé kmity:

- **Kyvadlo:** při malých výchylkách platí přibližně $\alpha(t) \approx \alpha_0 \sin(\omega t)$.
- **Závaží na pružině:** pružina působí vratnou silou $F = -k\,\Delta x$, kde $k$ je *pružinová konstanta* (tuhost pružiny) a $\Delta x$ je prodloužení z nezatíženého stavu. V okolí rovnovážné polohy $x_0$ závaží kmitá harmonicky: $x(t) - x_0 = A\sin(\omega t)$.
- **Dvouatomová molekula (např. $\mathrm{N}_2$):** vazba mezi oběma atomy se při malých výchylkách chová jako pružinka. Jde o problém dvou těles obdobný gravitační interakci, který se rozpadne na rovnoměrný pohyb těžiště a kmity relativního vektoru $\vec{r}$.

### Obecný potenciál a harmonická aproximace

Uvažujme částici v obecném jednorozměrném potenciálu $U(x)$, který má v bodě $x_0$ lokální minimum (a například v bodě $x_1$ lokální maximum). Zavedeme malou výchylku z rovnovážné polohy:

$$\eta = x - x_0.$$

Rozvineme potenciál $U(x)$ do Taylorovy řady v okolí bodu $x_0$:

$$U(x) = U(x_0 + \eta) \approx U(x_0) + \underbrace{\frac{\mathrm{d}U(x_0)}{\mathrm{d}x}}_{=\,0\text{ (v extrému)}}\eta + \frac{1}{2}\frac{\mathrm{d}^2 U(x_0)}{\mathrm{d}x^2}\eta^2 + \mathcal{O}(\eta^3).$$

Konstantu $U(x_0)$ můžeme bez újmy na obecnosti posunout do nuly (vliv na sílu má pouze derivace potenciálu). Zůstává tak kvadratický potenciál (**oskulační parabola** přiléhající ke křivce $U(x)$ v bodě $x_0$):

$$U(\eta) \approx \frac{1}{2} k_{\mathrm{eff}}\,\eta^2, \qquad k_{\mathrm{eff}} = \frac{\mathrm{d}^2 U(x_0)}{\mathrm{d}x^2}.$$

Pokud je $\left|\frac{\mathrm{d}^2 U(x_0)}{\mathrm{d}x^2}\right| > 0$, lze vždy zvolit natolik malou výchylku $\eta$, aby byly členy řádu $\eta^3$ a vyšší zanedbatelné. Kubický člen přestává být zanedbatelný, jakmile se vyrovná kvadratickému:

$$\frac{1}{2}\left|\frac{\mathrm{d}^2 U(x_0)}{\mathrm{d}x^2}\right|\eta^2 \approx \frac{1}{6}\left|\frac{\mathrm{d}^3 U(x_0)}{\mathrm{d}x^3}\right||\eta|^3 \implies |\eta| \gtrsim 3\,\frac{\left|\dfrac{\mathrm{d}^2 U(x_0)}{\mathrm{d}x^2}\right|}{\left|\dfrac{\mathrm{d}^3 U(x_0)}{\mathrm{d}x^3}\right|}$$

(případně analogicky pro nejnižší nenulový vyšší člen rozvoje). V takovém režimu se dostáváme k tzv. **anharmonickým kmitům**.

### Pohybová rovnice harmonického oscilátoru

Pohybovou rovnici můžeme odvodit dvěma ekvivalentními způsoby:

1. **Z Newtonova zákona:**
   $$m\ddot{\eta} = -\frac{\mathrm{d}U}{\mathrm{d}\eta} = -k_{\mathrm{eff}}\,\eta \implies m\ddot{\eta} + k_{\mathrm{eff}}\,\eta = 0.$$
   Po vydělení hmotností $m$ dostaneme základní rovnici harmonického oscilátoru:
   $$\ddot{\eta} + \omega_0^2 \eta = 0, \qquad \omega_0 = \sqrt{\frac{k_{\mathrm{eff}}}{m}}.$$

2. **Ze zákona zachování mechanické energie (ZZE):**
   Celková energie je konstantní:
   $$E = \frac{1}{2}m\dot{\eta}^2 + \frac{1}{2}k_{\mathrm{eff}}\,\eta^2 = \text{konst.}$$
   Derivováním podle času dostaneme:
   $$\frac{\mathrm{d}E}{\mathrm{d}t} = 0 = m\dot{\eta}\ddot{\eta} + k_{\mathrm{eff}}\,\eta\dot{\eta} = \dot{\eta}\left(m\ddot{\eta} + k_{\mathrm{eff}}\,\eta\right).$$

<span class="page-ref">str. 27</span> Rovnice musí platit po celou dobu pohybu, tedy i tehdy, když $\dot{\eta} \neq 0$, což opět vede k pohybové rovnici $m\ddot{\eta} + k_{\mathrm{eff}}\,\eta = 0$.

### Stabilní a nestabilní rovnováha

::: {.definice}
**Stabilní rovnováha** nastává v bodě lokálního minima $x_0$, kde platí
$$\frac{\mathrm{d}^2 U(x_0)}{\mathrm{d}x^2} > 0 \iff k_{\mathrm{eff}} > 0.$$
Řešením pohybové rovnice jsou harmonické kmity:
$$\eta(t) = A\sin(\omega_0 t + \varphi_0) \iff C_1\sin(\omega_0 t) + C_2\cos(\omega_0 t),$$
kde $A$ je **amplituda**, $\varphi_0$ je počáteční **fáze** a koeficienty $C_1, C_2$ se nazývají **kvadratury**. Dosazením $\ddot{\eta} = -\omega_0^2 A\sin(\omega_0 t + \varphi_0)$ dostaneme $-m\omega_0^2 + k_{\mathrm{eff}} = 0$, tedy vlastní úhlovou frekvenci $\omega_0 = \sqrt{k_{\mathrm{eff}}/m}$.
:::

::: {.definice}
**Nestabilní rovnováha** nastává v bodě lokálního maxima $x_1$, kde platí $k_{\mathrm{eff}} < 0$. Zkusíme řešení ve tvaru $\eta(t) = A e^{\alpha t}$, pro které $\ddot{\eta} = \alpha^2 A e^{\alpha t}$. Dosazením získáme:
$$m\alpha^2 - |k_{\mathrm{eff}}| = 0 \implies \alpha = \pm\sqrt{\frac{|k_{\mathrm{eff}}|}{m}}.$$
Obecné řešení má tvar:
$$\eta(t) = A_1 e^{+\sqrt{|k_{\mathrm{eff}}|/m}\,t} + A_2 e^{-\sqrt{|k_{\mathrm{eff}}|/m}\,t},$$
kde konstanty $A_1, A_2$ určujeme z počátečních podmínek $\eta(0)$ a $\dot{\eta}(0)$. Pro „typické“ počáteční podmínky je $A_1 \neq 0$, takže výchylka $|\eta(t)|$ roste exponenciálně do nekonečna, až nakonec přestane platit aproximace malých výchylek $\eta$.
:::

::: {.priklad}
**Příklad (Matematické kyvadlo):** Hmotný bod o hmotnosti $m$ je zavěšen na nehmotné tyči (závěsu) délky $l$ a vychyluje se o úhel $\theta$. Výška nad nejnižším bodem je $h = l - l\cos\theta$. Potenciální energie pro malé úhly $\theta$ (kde $\cos\theta \approx 1 - \frac{1}{2}\theta^2$) činí:
$$U(\theta) = mgh = mgl(1 - \cos\theta) \approx \frac{1}{2}mgl\,\theta^2.$$
Moment síly je $\tau = -\frac{\partial U}{\partial\theta} \approx -mgl\,\theta$, zatímco $z$-ová složka momentu hybnosti je $(\vec{r}\times\vec{p})_z = ml^2\dot{\theta}$ (kde $ml^2$ je moment setrvačnosti). Z věty o momentu hybnosti plyne:
$$\frac{\mathrm{d}}{\mathrm{d}t}(\vec{r}\times\vec{p})_z = ml^2\ddot{\theta} = -mgl\,\theta \implies \ddot{\theta} = -\frac{g}{l}\theta \implies \omega_0 = \sqrt{\frac{g}{l}}.$$
:::

### Morseův potenciál a anharmonické případy <span class="page-ref">str. 28</span>

::: {.priklad}
**Příklad (Morseův potenciál dvouatomových molekul):** Vazbu dvou atomů ve vzájemné vzdálenosti $r$ dobře modeluje Morseův potenciál:
$$U(r) = D_e\left[1 - e^{-a(r - r_0)}\right]^2,$$
kde $D_e$ je **disociační energie** (hloubka potenciálové jámy), $r_0$ je **rovnovážná vzdálenost** a parametr $a > 0$ určuje šířku jámy (rozměr $[a] = \mathrm{m}^{-1}$). Pro energie $E < D_e$ je molekula ve **vázaném stavu** a atomy vykonávají oscilace kolem $r_0$.

Zaveďme výchylku $\eta = r - r_0$ s podmínkou $|\eta| \ll 1/a$, tedy bezrozměrnou proměnnou $z = a\eta \ll 1$. Rozvojem exponenciály dostaneme:
$$e^{-z} \approx 1 - z + \frac{1}{2}z^2 + \dots,$$
$$\left[1 - e^{-z}\right]^2 \approx \left[1 - \left(1 - z + \mathcal{O}(z^2)\right)\right]^2 = z^2 + \mathcal{O}(z^3).$$
Po zanedbání členů $\mathcal{O}(z^3)$ přechází Morseův potenciál v okolí minima v harmonickou oskulační parabolu:
$$U(\eta) \approx D_e z^2 = a^2 D_e \eta^2 \implies k_{\mathrm{eff}} = 2a^2 D_e.$$
Pohybová rovnice pro relativní pohyb (kde $m$ představuje redukovanou hmotnost $\mu$ dvouatomové molekuly) pak zní:
$$m\ddot{\eta} = -2a^2 D_e \eta \implies \omega_0^2 = \frac{2a^2 D_e}{m}.$$
:::

::: {.poznamka}
**Poznámka k rukopisu:** V původním záznamu na str. 28 vypadla u parametru $a$ druhá mocnina (je zapsáno $U(\eta) = aD_e\eta^2$ a $\omega^2 = 2aD_e/m$). Rozměrová kontrola jednoznačně potvrzuje $z^2 = (a\eta)^2 = a^2\eta^2$, tedy správně $U(\eta) \approx a^2 D_e \eta^2$ a $\omega_0^2 = 2a^2 D_e / m$.
:::

<figure class="diagram">
<svg viewBox="0 0 560 280" width="100%" role="img" aria-label="Morseův potenciál a jeho parabolická aproximace v okolí minima">
  <defs>
    <marker id="arrow-morse" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
  </defs>
  <line x1="65" y1="230" x2="520" y2="230" stroke="var(--diagram-stroke)" stroke-width="1.6" marker-end="url(#arrow-morse)"/>
  <line x1="65" y1="245" x2="65" y2="24" stroke="var(--diagram-stroke)" stroke-width="1.6" marker-end="url(#arrow-morse)"/>
  <text x="524" y="234" font-size="14" font-style="italic" fill="currentColor">r</text>
  <text x="26" y="34" font-size="14" font-style="italic" fill="currentColor">U(r)</text>
  <line x1="65" y1="90" x2="495" y2="90" stroke="var(--diagram-muted)" stroke-width="1.2" stroke-dasharray="5,5"/>
  <text x="40" y="95" font-size="13" font-style="italic" fill="currentColor">D&#x2091;</text>
  <line x1="65" y1="170" x2="295" y2="170" stroke="var(--diagram-accent3)" stroke-width="1.4" stroke-dasharray="6,4"/>
  <text x="46" y="175" font-size="13" font-style="italic" fill="var(--diagram-accent3)">E</text>
  <line x1="129.0" y1="170" x2="240.9" y2="170" stroke="var(--diagram-accent3)" stroke-width="2.2"/>
  <circle cx="129.0" cy="170" r="3.5" fill="var(--diagram-accent3)"/>
  <circle cx="240.9" cy="170" r="3.5" fill="var(--diagram-accent3)"/>
  <text x="299" y="174" font-size="12" fill="var(--diagram-accent3)">vázaný stav (E &lt; D&#x2091;)</text>
  <path d="M 114 78.0 L 120 122.2 L 126 156.1 L 132 181.7 L 138 200.5 L 144 213.6 L 150 222.4 L 156 227.5 L 162 229.7 L 165 230.0 L 168 229.8 L 174 228.0 L 182 223.7 L 192 216.1 L 204 205.2 L 218 191.6 L 234 176.3 L 252 160.6 L 274 144.3 L 300 129.1 L 330 116.4 L 365 106.5 L 405 99.6 L 450 95.1 L 500 92.6" fill="none" stroke="var(--diagram-accent)" stroke-width="2.4"/>
  <path d="M 80.7 35 Q 165.0 425.0 249.3 35" fill="none" stroke="var(--diagram-accent2)" stroke-width="1.9" stroke-dasharray="6,4"/>
  <line x1="165" y1="230" x2="165" y2="236" stroke="var(--diagram-stroke)" stroke-width="1.5"/>
  <circle cx="165" cy="230" r="3.5" fill="var(--diagram-accent)"/>
  <text x="159" y="253" font-size="13" font-style="italic" fill="currentColor">r&#x2080;</text>
  <text x="255" y="48" font-size="12" fill="var(--diagram-accent2)">oskulační parabola (a&#xB2;D&#x2091;&#x3B7;&#xB2;)</text>
  <text x="355" y="122" font-size="12" fill="var(--diagram-accent)">Morseův potenciál</text>
</svg>
<figcaption>Morseův potenciál dvouatomové molekuly (plná křivka) s minimem v rovnovážné vzdálenosti $r_0$, disociační energií $D_e$ a oskulační parabolou (čárkovaně) pro malé výchylky $\eta = r - r_0 \ll 1/a$. Asymetrie potenciálu způsobuje anharmonické chování při vyšších energiích $E$.</figcaption>
</figure>

### Co když je $\frac{\mathrm{d}^2 U}{\mathrm{d}x^2} = 0$?

Pokud v extrému či stacionárním bodě vymizí druhá derivace potenciálu, nelze použít harmonickou aproximaci a pohyb vykazuje **nelineární (anharmonické) kmity**. Stabilitu bodu však snadno posoudíme ze samotného tvaru grafu potenciálu $U(x)$ a příslušné síly $F = -\frac{\mathrm{d}U}{\mathrm{d}x}$ (pro $a > 0$):

- **$U(x) = a x^3$ v bodě $x = 0$:** síla je $F(x) = -3ax^2 \le 0$. Pro $x < 0$ i pro $x > 0$ působí síla stále **doleva** (směrem k záporným $x$). Bod $x = 0$ je inflexním bodem a poloha je **nestabilní**.
- **$U(x) = a x^4$ v bodě $x = 0$:** síla je $F(x) = -4ax^3$. Pro $x > 0$ je částice tlačena **doleva**, pro $x < 0$ **doprava**. Poloha $x = 0$ je tedy **stabilní** rovnováhou (perioda oscilací však již závisí na amplitudě).

Další názornou ukázkou stability potenciálových minim a anharmonických efektů (dvojitá potenciálová jáma molekuly $\mathrm{NH}_3$) je doprovodný notebook [12_amoniak.ipynb](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/12_amoniak.ipynb).

## Komplexní popis oscilací a tlumené kmity <span class="page-ref">str. 29</span>

### Komplexní popis harmonických kmitů

Libovolný harmonický kmit lze výhodně zapsat jako reálnou část komplexní exponenciály:

$$\begin{aligned}
x(t) &= A\cos(\omega t - \varphi) = A\bigl[\cos(\omega t)\cos\varphi + \sin(\omega t)\sin\varphi\bigr] \\
&= \operatorname{Re}\Bigl\{A(\cos\varphi + i\sin\varphi)(\cos\omega t - i\sin\omega t)\Bigr\} \\
&= \operatorname{Re}\Bigl\{\underbrace{A e^{i\varphi}}_{\text{komplexní amplituda}} e^{-i\omega t}\Bigr\}.
\end{aligned}$$

Komplexní amplituda $\tilde{A} = A e^{i\varphi}$ v sobě přehledně sdružuje jak reálnou amplitudu $A = |\tilde{A}|$, tak fázový posun $\varphi = \arg(\tilde{A})$ harmonického kmitání. (Poznámka: v rovnici je také ekvivalentní zápis $A\cos[\omega(t - t_0)]$ s $\varphi = \omega t_0$.)

### Tlumené kmity

V reálných soustavách působí disipativní síly. Nejjednodušeji lze modelovat **viskózní („mokré“) tření**, které je lineární v rychlosti:

$$F_{\text{tření}} = -m\gamma v = -m\gamma\dot{x},$$

kde $\gamma > 0$ je koeficient útlumu (rozměr $[\gamma] = \mathrm{s}^{-1}$). Naproti tomu *suché tření* je silně nelineární a analyticky je řešitelné jen ve speciálních případech.

Pohybová rovnice lineárního tlumeného oscilátoru má tvar:

$$m\ddot{x} = -kx - m\gamma\dot{x} \implies \ddot{x} + \gamma\dot{x} + \omega_0^2 x = 0,$$

kde $\omega_0 = \sqrt{k/m}$ je vlastní úhlová frekvence netlumeného oscilátoru. Dosadíme komplexní ansatz $x(t) = a e^{-i\omega t}$:

$$-\omega^2 + \omega_0^2 - i\omega\gamma = 0 \implies \omega^2 + i\omega\gamma - \omega_0^2 = 0.$$

Řešením kvadratické rovnice dostaneme dvě komplexní vlastní frekvence:

$$\omega_{1,2} = \frac{1}{2}\left(-i\gamma \pm \sqrt{4\omega_0^2 - \gamma^2}\right) = \pm\sqrt{\omega_0^2 - \frac{\gamma^2}{4}} - i\frac{\gamma}{2}.$$

(Ekvivalentně lze použít reálný ansatz $x(t) = c e^{\alpha t}$, který vede na charakteristickou rovnici $\alpha^2 + \gamma\alpha + \omega_0^2 = 0$; souvislost je dána vztahem $\alpha = -i\omega$.)

Obecné řešení (při $\omega_1 \neq \omega_2$) je lineární kombinací:

$$x(t) = c_1 e^{-i\omega_1 t} + c_2 e^{-i\omega_2 t},$$

kde integrační konstanty $c_1, c_2$ určíme z počátečních podmínek:

$$x(0) = c_1 + c_2 = x_0, \qquad \dot{x}(0) = -i\omega_1 c_1 - i\omega_2 c_2 = \dot{x}_0.$$

Podle vzájemného poměru $\gamma$ a $2\omega_0$ rozlišujeme tři režimy pohybu:

1. **Slabě tlumené kmity (podkritické tlumení), $\gamma < 2\omega_0$:**
   Odmocnina je reálná a řešení má podobu oscilací se sníženou frekvencí $\tilde{\omega}_0 = \sqrt{\omega_0^2 - \gamma^2/4}$, jejichž obálka exponenciálně klesá jako $e^{-\frac{\gamma}{2} t}$.
   - **Relaxační doba** (čas, za který amplituda klesne na $1/e$): $\tau = \left(\frac{\gamma}{2}\right)^{-1} = \frac{2}{\gamma}$.
   - **Frekvence a perioda:** $f = T^{-1} = \frac{\sqrt{\omega_0^2 - \gamma^2/4}}{2\pi}$, tj. $T = \frac{2\pi}{\tilde{\omega}_0}$.
   - **Útlum za jednu periodu:** $e^{-\frac{\gamma}{2} T}$.

2. **Mezní aperiodický pohyb (kritické tlumení), $\omega_0^2 = \frac{\gamma^2}{4}$ (tj. $\gamma = 2\omega_0$):**
   Oba kořeny splývají ($\omega_1 = \omega_2 = -i\gamma/2$). Druhé lineárně nezávislé řešení získáme vynásobením časem $t$:
   $$x(t) = (c_1 + c_2 t)e^{-\frac{\gamma}{2} t}.$$

3. **Aperiodický pohyb (nadkritické tlumení), $\frac{\gamma^2}{4} > \omega_0^2$ (tj. $\gamma > 2\omega_0$):**
   Obě frekvence jsou čistě imaginární:
   $$\omega_{1,2} = -i\frac{\gamma}{2} \pm i\sqrt{\frac{\gamma^2}{4} - \omega_0^2}.$$
   Řešení je součtem dvou exponenciálně vyhasínajících členů bez oscilací (při nulové počáteční rychlosti $\dot{x}_0 = 0$ oscilátor nikdy nepřekmitne přes rovnovážnou polohu; rovnováha je přiblížena nejrychleji v kritickém režimu).

::: {.poznamka}
**Poznámka k rukopisu:** Na str. 29 je u slabě tlumených kmitů zapsáno $\gamma < \omega_0$ namísto přesné hranice $\gamma < 2\omega_0$ (správně uvedené v bodě 2 jako $\omega_0^2 = \gamma^2/4$). Podobně je v bodě 3 pod odmocninou přepsáno $\gamma^2/2$ místo $\gamma^2/4$. Interaktivní srovnání všech tří režimů nabízí doprovodný notebook [13_tlumene_kmity.ipynb](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/13_tlumene_kmity.ipynb).
:::

### Energie ztracená třením za 1 cyklus a faktor kvality <span class="page-ref">str. 30</span>

Pro slabě tlumené kmity ($\gamma \ll \omega_0$) uvažujme řešení s vhodně zvoleným počátkem času $t = 0$ tak, aby v něm figuroval pouze jeden komplexní člen:

$$x(t) = A e^{-\frac{1}{2}\gamma t} e^{-i\omega t}, \qquad \dot{x}(t) = A\left(-\frac{1}{2}\gamma - i\omega\right)e^{-\frac{1}{2}\gamma t} e^{-i\omega t},$$

kde $\omega = \tilde{\omega}_0 = \sqrt{\omega_0^2 - \gamma^2/4}$.

Změna energie za jednu periodu $T$ působením třecí síly je:

$$\Delta E = \int_{t_0}^{t_0 + T} F_{\text{tření}}\,\dot{x}\,\mathrm{d}t = \int_{t_0}^{t_0 + T} (-\gamma m \dot{x})\,\dot{x}\,\mathrm{d}t.$$

Protože výraz obsahuje kvadrát rychlosti $\dot{x}^2$ (je **nelineární**), musíme nejprve vzít reálnou část rychlosti a teprve potom ji umocnit:

$$\operatorname{Re}\dot{x} = A e^{-\frac{1}{2}\gamma t}\left(-\frac{1}{2}\gamma\cos\omega t - \omega\sin\omega t\right),$$

$$(\operatorname{Re}\dot{x})^2 = A^2 e^{-\gamma t}\left[\frac{\gamma^2}{4}\cos^2(\omega t) + \frac{1}{2}\omega\gamma\sin(2\omega t) + \omega^2\sin^2(\omega t)\right].$$

Pomocí goniometrických identit $\cos^2(\omega t) = \frac{1}{2}[1 + \cos(2\omega t)]$ a $\sin^2(\omega t) = \frac{1}{2}[1 - \cos(2\omega t)]$ a vztahu $\omega^2 + \frac{\gamma^2}{4} = \omega_0^2$ dostaneme:

$$(\operatorname{Re}\dot{x})^2 = \frac{1}{2}A^2\omega_0^2 e^{-\gamma t} + \bigl(\text{členy oscilující na frekvenci } 2\omega\bigr).$$

Zanedbáme-li při slabém tlumení ($\gamma T \ll 1$) příspěvek členů oscilujících na frekvenci $2\omega$ (přes celou periodu se téměř vyruší), získáme:

$$\begin{aligned}
\Delta E &\approx -\frac{1}{2}mA^2\omega_0^2\gamma \int_{t_0}^{t_0 + T} e^{-\gamma t}\,\mathrm{d}t = -\frac{1}{2}mA^2\omega_0^2\gamma\left[-\frac{1}{\gamma}e^{-\gamma t}\right]_{t_0}^{t_0 + T} \\
&= \frac{1}{2}mA^2\omega_0^2\left[e^{-\gamma(t_0 + T)} - e^{-\gamma t_0}\right] = \frac{1}{2}mA^2\omega_0^2 e^{-\gamma t_0}\left(e^{-\gamma T} - 1\right).
\end{aligned}$$

Vzhledem k podmínce $\gamma \ll \omega \iff \gamma T \ll 1$ můžeme použít lineární přiblížení $e^{-\gamma T} - 1 \approx -\gamma T$, čímž dostáváme:

$$\Delta E \approx -\gamma T\,\underbrace{\frac{1}{2}mA^2\omega_0^2 e^{-\gamma t_0}}_{E(t_0)} = -\gamma T\,E(t_0).$$

Pro průměrnou rychlost úbytku energie pak platí:

$$\frac{\Delta E}{T} = -\gamma E \implies \dot{E} = -\gamma E \implies E(t) = E_0 e^{-\gamma t}.$$

Energie tedy klesá exponenciálně **dvakrát rychleji** než amplituda kmitů (která klesá jako $e^{-\gamma t/2}$).

::: {.definice}
**Faktor kvality ($Q$-faktor)** oscilátoru vyjadřuje poměr uložené energie ke ztrátě energie $|\Delta E|$ za jednu periodu:
$$\frac{Q}{2\pi} = \frac{E}{|\Delta E|} = \frac{1}{\gamma T} = \frac{f_0}{\gamma} = \frac{\omega_0}{2\pi\gamma} \implies Q = \frac{\omega_0}{\gamma}.$$
Čím vyšší je $Q$, tím méně energie oscilátor ztrácí během jednoho cyklu a tím ostřejší je jeho rezonance.
:::

## Nucené (buzené) kmity a rezonance

Nechť na tlumený oscilátor působí harmonická budicí síla $F\cos(\omega t) = \operatorname{Re}\bigl(F e^{-i\omega t}\bigr)$. Pohybová rovnice v komplexním zápisu zní (na konci výpočtu vždy vezmeme reálnou část):

$$m\ddot{x} + kx + m\gamma\dot{x} = F e^{-i\omega t}.$$

Úhlová frekvence budicí síly $\omega$ je vnějším parametrem a nemusí se rovnat vlastní frekvenci $\omega_0 = \sqrt{k/m}$. Obecné řešení nehomogenní rovnice je součtem obecného řešení homogenní rovnice $x_0(t)$ (pro $F = 0$) a libovolného partikulárního řešení $x_p(t)$:

$$x(t) = x_0(t) + x_p(t).$$

Homogenní část $x_0(t) = c_1 e^{-\frac{\gamma}{2}t - i\tilde{\omega}_0 t} + c_2 e^{-\frac{\gamma}{2}t + i\tilde{\omega}_0 t}$ (případně $(c_1 + c_2 t)e^{-\frac{\gamma}{2}t}$ při kritickém tlumení) pro časy $t \gg 1/\gamma$ exponenciálně vyhasne.

### Stacionární řešení, amplituda a fáze <span class="page-ref">str. 31</span>

Partikulární řešení hledáme ve tvaru harmonického pohybu s frekvencí budicí síly:

$$x_p(t) = A e^{-i\omega t}.$$

Po dosazení do pohybové rovnice a vykrácení faktoru $e^{-i\omega t}$ obdržíme:

$$-mA\omega^2 + kA - i\omega m\gamma A = F.$$

Využitím $k/m = \omega_0^2$ vyjádříme komplexní amplitudu $A$:

$$A = \frac{F}{m(\omega_0^2 - \omega^2 - i\omega\gamma)} = \frac{F}{m}\,\frac{\omega_0^2 - \omega^2 + i\omega\gamma}{(\omega_0^2 - \omega^2)^2 + \omega^2\gamma^2}.$$

(Pro $\gamma = 0$ a $\omega = \omega_0$ amplituda diverguje k nekonečnu.) Vezmeme-li reálnou část, získáme **stacionární řešení** ustálené po doznění přechodového děje ($t \gg 1/\gamma$):

$$x_p(t) = \operatorname{Re}\bigl(A e^{-i\omega t}\bigr) = \frac{F}{m}\,\frac{1}{(\omega_0^2 - \omega^2)^2 + \omega^2\gamma^2}\Bigl[(\omega_0^2 - \omega^2)\cos(\omega t) + \omega\gamma\sin(\omega t)\Bigr].$$

**Amplituda** ustálených kmitů činí:

$$|A(\omega)| = \frac{F}{m}\,\frac{1}{\sqrt{(\omega_0^2 - \omega^2)^2 + \omega^2\gamma^2}},$$

přičemž výraz pod odmocninou lze rozvinout jako $\omega_0^4 + \omega^4 + \omega^2(\gamma^2 - 2\omega_0^2)$. Při nízkých frekvencích $\omega \to 0$ se amplituda blíží statickému prodloužení $|A(0)| = \frac{F}{m\omega_0^2} = \frac{F}{k}$, při $\omega \to \infty$ klesá k nule a v okolí $\omega_0$ dosahuje maxima (**rezonance**; přesné maximum amplitudy leží na $\omega_{\text{rez}} = \sqrt{\omega_0^2 - \gamma^2/2}$).

**Fázový posun** $\varphi$ zavedeme zápisem $A = |A|e^{-i\varphi}$, takže $x_p(t) = \operatorname{Re}\bigl(|A|e^{-i(\omega t + \varphi)}\bigr) = |A|\cos(\omega t + \varphi)$, kde

$$\tan\varphi = \frac{-\omega\gamma}{\omega_0^2 - \omega^2}.$$

Fyzikálně se však kmitání oscilátoru za budicí silou **zpožďuje**, tj. $x_p(t) = |A|\cos(\omega t - \delta)$ s fázovým zpožděním $\delta = -\varphi \in (0, \pi)$ splňujícím $\tan\delta = \frac{\omega\gamma}{\omega_0^2 - \omega^2}$. Při vyhodnocování pomocí funkce $\arctan$ je třeba zvolit správnou větev (kvadrant), aby fáze spojitě přecházela z hodnoty $\delta \to 0$ pro $\omega \ll \omega_0$ přes $\delta = \pi/2$ na rezonanci $\omega = \omega_0$ až k $\delta \to \pi$ (protifáze) pro $\omega \gg \omega_0$.

<figure class="diagram">
<svg viewBox="0 0 600 250" width="100%" role="img" aria-label="Rezonanční křivky amplitudy a fázového zpoždění nuceného oscilátoru">
  <defs>
    <marker id="arrow-res" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-stroke)"/>
    </marker>
  </defs>
  <!-- Left panel: Amplitude -->
  <line x1="48" y1="205" x2="282" y2="205" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#arrow-res)"/>
  <line x1="48" y1="208" x2="48" y2="22" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#arrow-res)"/>
  <text x="275" y="224" font-size="12" font-style="italic" fill="currentColor">&#x3C9;/&#x3C9;&#x2080;</text>
  <text x="12" y="34" font-size="12" font-style="italic" fill="currentColor">|A|/A&#x2080;</text>
  <text x="22" y="169" font-size="11" fill="var(--diagram-muted)">1</text>
  <text x="22" y="129" font-size="11" fill="var(--diagram-muted)">2</text>
  <text x="22" y="89" font-size="11" fill="var(--diagram-muted)">3</text>
  <text x="22" y="49" font-size="11" fill="var(--diagram-muted)">4</text>
  <line x1="161.5" y1="205" x2="161.5" y2="28" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4,4"/>
  <text x="157" y="222" font-size="12" fill="currentColor">1</text>
  <!-- gamma/w0 = 1.0 -->
  <path d="M 48.0 165.0 L 65.0 164.6 L 82.0 163.3 L 99.1 161.3 L 116.1 159.4 L 129.7 158.8 L 138.8 159.4 L 145.6 160.5 L 151.3 161.8 L 154.7 162.8 L 158.1 163.8 L 161.5 165.0 L 164.9 166.2 L 168.3 167.5 L 171.7 168.8 L 177.4 171.1 L 184.2 173.7 L 193.3 177.0 L 206.9 181.4 L 223.9 185.9 L 246.6 190.2 L 275.0 193.9" fill="none" stroke="var(--diagram-muted)" stroke-width="1.8"/>
  <!-- gamma/w0 = 0.5 -->
  <path d="M 48.0 165.0 L 65.0 164.2 L 82.0 161.6 L 99.1 156.7 L 116.1 148.4 L 129.7 138.5 L 138.8 130.7 L 145.6 125.4 L 151.3 122.8 L 154.7 122.4 L 158.1 123.1 L 161.5 125.0 L 164.9 127.9 L 168.3 131.5 L 171.7 135.6 L 177.4 142.9 L 184.2 151.2 L 193.3 160.8 L 206.9 171.3 L 223.9 180.0 L 246.6 187.1 L 275.0 192.4" fill="none" stroke="var(--diagram-accent2)" stroke-width="2"/>
  <!-- gamma/w0 = 0.25 (sharp resonance) -->
  <path d="M 48.0 165.0 L 65.0 164.1 L 82.0 161.2 L 99.1 155.3 L 116.1 144.1 L 129.7 127.2 L 138.8 107.9 L 145.6 86.5 L 151.3 64.7 L 154.7 52.5 L 158.1 44.7 L 161.5 45.0 L 164.9 53.8 L 168.3 68.2 L 171.7 84.2 L 177.4 108.3 L 184.2 129.9 L 193.3 149.0 L 206.9 165.9 L 223.9 177.5 L 246.6 186.0 L 275.0 191.8" fill="none" stroke="var(--diagram-accent)" stroke-width="2.3"/>
  <text x="174" y="54" font-size="11" fill="var(--diagram-accent)">&#x3B3;/&#x3C9;&#x2080; = 0,25</text>
  <text x="180" y="128" font-size="11" fill="var(--diagram-accent2)">0,5</text>
  <text x="200" y="176" font-size="11" fill="var(--diagram-muted)">1,0</text>
  <!-- Right panel: Phase lag delta -->
  <line x1="340" y1="205" x2="575" y2="205" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#arrow-res)"/>
  <line x1="340" y1="208" x2="340" y2="22" stroke="var(--diagram-stroke)" stroke-width="1.5" marker-end="url(#arrow-res)"/>
  <text x="568" y="224" font-size="12" font-style="italic" fill="currentColor">&#x3C9;/&#x3C9;&#x2080;</text>
  <text x="322" y="34" font-size="12" font-style="italic" fill="currentColor">&#x3B4;</text>
  <line x1="340" y1="45" x2="567" y2="45" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4,4"/>
  <line x1="340" y1="125" x2="567" y2="125" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4,4"/>
  <line x1="453.5" y1="205" x2="453.5" y2="38" stroke="var(--diagram-muted)" stroke-width="1" stroke-dasharray="4,4"/>
  <text x="322" y="49" font-size="12" fill="currentColor">&#x3C0;</text>
  <text x="313" y="129" font-size="12" fill="currentColor">&#x3C0;/2</text>
  <text x="324" y="209" font-size="12" fill="currentColor">0</text>
  <text x="449" y="222" font-size="12" fill="currentColor">1</text>
  <!-- phase gamma/w0 = 1.0 -->
  <path d="M 340.0 205.0 L 357.0 197.2 L 374.1 188.8 L 391.1 178.8 L 408.1 166.6 L 421.7 155.0 L 430.8 146.5 L 437.6 140.0 L 443.3 134.5 L 446.7 131.3 L 450.1 128.1 L 453.5 125.0 L 456.9 122.0 L 460.3 119.1 L 463.7 116.3 L 469.4 111.9 L 476.2 107.1 L 485.3 101.4 L 498.9 94.4 L 515.9 87.5 L 538.6 80.8 L 567.0 74.9" fill="none" stroke="var(--diagram-muted)" stroke-width="1.8"/>
  <!-- phase gamma/w0 = 0.5 -->
  <path d="M 340.0 205.0 L 357.0 201.1 L 374.1 196.7 L 391.1 191.0 L 408.1 182.7 L 421.7 172.3 L 430.8 162.3 L 437.6 152.7 L 443.3 143.4 L 446.7 137.4 L 450.1 131.2 L 453.5 125.0 L 456.9 119.0 L 460.3 113.3 L 463.7 108.1 L 469.4 100.4 L 476.2 92.8 L 485.3 85.1 L 498.9 77.1 L 515.9 70.7 L 538.6 65.4 L 567.0 61.4" fill="none" stroke="var(--diagram-accent2)" stroke-width="2"/>
  <!-- phase gamma/w0 = 0.25 -->
  <path d="M 340.0 205.0 L 357.0 203.0 L 374.1 200.8 L 391.1 197.9 L 408.1 193.3 L 421.7 186.8 L 430.8 179.2 L 437.6 169.8 L 443.3 158.0 L 446.7 148.4 L 450.1 137.2 L 453.5 125.0 L 456.9 113.2 L 460.3 102.8 L 463.7 94.2 L 469.4 83.7 L 476.2 75.5 L 485.3 68.7 L 498.9 62.8 L 515.9 58.7 L 538.6 55.6 L 567.0 53.4" fill="none" stroke="var(--diagram-accent)" stroke-width="2.3"/>
  <circle cx="453.5" cy="125" r="3.5" fill="var(--diagram-accent)"/>
  <text x="485" y="128" font-size="11" fill="var(--diagram-accent)">ostřejší přechod</text>
  <text x="485" y="142" font-size="11" fill="var(--diagram-accent)">při menším &#x3B3;</text>
</svg>
<figcaption>Rezonanční charakteristika nuceného tlumeného oscilátoru pro tři hodnoty relativního útlumu $\gamma/\omega_0 = 0{,}25,\, 0{,}5$ a $1{,}0$. Vlevo: normovaná amplituda $|A(\omega)|/A_0$ (kde $A_0 = F/k$). Vpravo: fázové zpoždění $\delta(\omega)$ přecházející spojitě z $0$ přes $\pi/2$ na rezonanci k $\pi$.</figcaption>
</figure>

### Lorentzova křivka (Lorentzián) pro slabě tlumené kmity

V režimu slabého tlumení ($\gamma \ll \omega_0$) a v bezprostředním okolí rezonance ($\omega \approx \omega_0$) lze aproximovat $\omega_0^2 - \omega^2 = (\omega_0 - \omega)(\omega_0 + \omega) \approx 2\omega_0(\omega_0 - \omega)$ a $\omega\gamma \approx \omega_0\gamma$. Amplituda se zjednoduší na:

$$|A(\omega)| \approx \frac{F}{2m\omega_0}\,\frac{1}{\sqrt{(\omega_0 - \omega)^2 + \frac{1}{4}\gamma^2}}.$$

Kvadrát amplitudy (úměrný celkové energii kmitání) má tvar **Lorentzovy křivky (Lorentziánu)**:

$$|A(\omega)|^2 \approx \frac{F^2}{4m^2\omega_0^2}\,\frac{1}{(\omega_0 - \omega)^2 + \frac{1}{4}\gamma^2}.$$

::: {.poznamka}
**Poznámka k rukopisu:** V posledním řádku str. 31 byla při rychlém přepisu vynechána odmocnina a místo $\frac{1}{4}\gamma^2$ uvedeno $\frac{1}{2}\gamma^2$. Správná hodnota $\frac{1}{4}\gamma^2$ přesně souhlasí i s následujícím odvozením šířky v polovině maxima na str. 32.
:::

### Šířka rezonance v poloviční energii a průměrný výkon <span class="page-ref">str. 32</span>

Celková mechanická energie stacionárních kmitů je $E(\omega) = \frac{1}{2}k|A(\omega)|^2 = \frac{1}{2}m\omega_0^2|A(\omega)|^2$. Na rezonanci $\omega = \omega_0$ dosahuje (při $\gamma \ll \omega_0$) maxima $E_0 = \frac{F_0^2}{2m\gamma^2}$. Ptáme se, pro jaké úhlové frekvence $\omega$ klesne energie na polovinu maxima, $E = \frac{1}{2}E_0$:

$$(\omega_0^2 - \omega^2)^2 + \omega^2\gamma^2 = 2\omega_0^2\gamma^2.$$

Položme $\omega = \omega_0 + \delta$, kde $|\delta| \ll \omega_0$. Pak $\omega^2 \approx \omega_0^2 + 2\omega_0\delta$ a $(\omega_0^2 - \omega^2)^2 \approx 4\omega_0^2\delta^2$. Dosazením:

$$4\omega_0^2\delta^2 + \omega_0^2\gamma^2 \approx 2\omega_0^2\gamma^2 \implies \delta^2 = \frac{1}{4}\gamma^2 \implies \delta = \pm\frac{1}{2}\gamma.$$

Plná šířka rezonanční křivky energie v polovině maxima (FWHM) je tedy $\Delta\omega = 2|\delta| = \gamma$, takže faktor kvality vyjadřuje také ostrost rezonance:

$$Q = \frac{\omega_0}{\gamma} = \frac{\text{rezonanční frekvence}}{\text{šířka rezonanční křivky}}.$$

Ve stacionárním stavu je energie dodaná budicí silou přesně vykompenzována ztrátami způsobenými třením. Průměrný výkon za cyklus je:

$$P = \frac{|\Delta E|}{T} = \frac{1}{T}\left(\frac{2\pi E}{Q}\right) = \gamma E = \frac{1}{2}\gamma k\frac{F_0^2/m^2}{(\omega_0^2 - \omega^2)^2 + \omega^2\gamma^2} = \frac{1}{2}\frac{F_0^2\omega_0^2\gamma}{m\bigl[(\omega_0^2 - \omega^2)^2 + \omega^2\gamma^2\bigr]}$$

(přesný střední disipovaný výkon $\langle m\gamma\dot{x}^2\rangle$ obsahuje v čitateli faktor $\omega^2$ namísto $\omega_0^2$; v okolí rezonance $\omega \approx \omega_0$ oba výrazy splývají).

## Princip superpozice a interference

::: {.veta}
**Věta (Princip superpozice pro lineární kmity):** Je-li $x_1(t)$ odezvou lineárního oscilátoru na budicí sílu $F_1(t)$ a $x_2(t)$ odezvou na sílu $F_2(t)$, pak je odezvou na součet sil $F_1(t) + F_2(t)$ součet $x_1(t) + x_2(t)$.
:::

Zaveďme komplexní **susceptibilitu** (odezvovou funkci) oscilátoru:

$$\chi(\omega) = \frac{1}{m}\,\frac{1}{\omega_0^2 - \omega^2 - i\omega\gamma}.$$

Pro součet dvou harmonických sil $F(t) = F_{01}e^{-i(\omega_1 t + \varphi_1)} + F_{02}e^{-i(\omega_2 t + \varphi_2)}$ je ustálená odezva dána vztahem:

$$x(t) = \chi(\omega_1)F_{01}e^{-i(\omega_1 t + \varphi_1)} + \chi(\omega_2)F_{02}e^{-i(\omega_2 t + \varphi_2)}.$$

Rozlišujeme dva významné případy:

1. **Stejné frekvence ($\omega_1 = \omega_2 = \omega$):**
   $$x(t) = \chi(\omega)\underbrace{\left(F_{01}e^{-i\varphi_1} + F_{02}e^{-i\varphi_2}\right)}_{\text{výsledná komplexní síla } F_0} e^{-i\omega t}.$$
   Fázový rozdíl $\varphi_1 - \varphi_2$ určuje typ interference:
   - **Konstruktivní interference:** $\varphi_1 - \varphi_2 = 2n\pi$ ($n \in \mathbb{Z}$), výsledná amplituda je maximální ($F_{01} + F_{02}$).
   - **Destruktivní interference:** $\varphi_1 - \varphi_2 = (2n + 1)\pi$ ($n \in \mathbb{Z}$), výsledná amplituda je minimální ($|F_{01} - F_{02}|$).

   Obecně se změní amplituda a fáze výsledného kmitání, nikoli však frekvence.

2. **Různé frekvence ($\omega_1 \neq \omega_2$):**
   Pro přehlednost položme $\varphi_1 = \varphi_2 = 0$ a označme $A_1 = \chi(\omega_1)F_{01}$, $A_2 = \chi(\omega_2)F_{02}$. Vytknutím průměrné frekvence získáme:
   $$x(t) = e^{-i\frac{\omega_1 + \omega_2}{2}t}\left[A_1 e^{-i\frac{\omega_1 - \omega_2}{2}t} + A_2 e^{+i\frac{\omega_1 - \omega_2}{2}t}\right].$$
   Pro blízké frekvence a stejné amplitudy vznikají tzv. **rázy** popsané součinem:
   $$\cos\left(\frac{\omega_1 + \omega_2}{2}t\right)\cos\left(\frac{\omega_1 - \omega_2}{2}t\right).$$
   Rychlé kmity probíhají na průměrné frekvenci $\frac{\omega_1 + \omega_2}{2}$, zatímco jejich amplituda (obálka) periodicky kolísá na rozdílové frekvenci $|\omega_1 - \omega_2|$.

Skládání dvou vzájemně kolmých harmonických kmitů o různých frekvencích a fázovém posunu ilustruje doprovodný notebook [14_Lissajousove_obrazce.ipynb](https://github.com/emil-varga/mechanika/blob/main/python/notebooks/14_Lissajousove_obrazce.ipynb).

## Spřažené oscilátory: podélné kmity molekuly $\mathrm{CO}_2$ <span class="page-ref">str. 33</span>

::: {.priklad}
**Příklad (Podélné kmity lineární molekuly $\mathrm{O}=\mathrm{C}=\mathrm{O}$):** Uvažujme pouze kmity v přímce (podél osy molekuly). Nechť $x_1$ a $x_2$ značí výchylky krajních atomů kyslíku (hmotnost $m_{\mathrm{O}}$) a $y$ výchylku prostředního atomu uhlíku (hmotnost $m_{\mathrm{C}}$) z rovnovážných poloh. Obě chemické vazby modelujeme pružinami o tuhosti $k$. Předpokládáme, že celková hybnost soustavy je nulová.

Celková mechanická energie soustavy činí:
$$E = \frac{1}{2}m_{\mathrm{O}}\bigl(\dot{x}_1^2 + \dot{x}_2^2\bigr) + \frac{1}{2}m_{\mathrm{C}}\dot{y}^2 + \underbrace{\frac{1}{2}k\bigl[(y - x_1)^2 + (x_2 - y)^2\bigr]}_{V(x_1, x_2, y)}.$$

Ze zákona zachování energie $\frac{\mathrm{d}E}{\mathrm{d}t} = 0$:
$$m_{\mathrm{O}}\dot{x}_1\ddot{x}_1 + m_{\mathrm{O}}\dot{x}_2\ddot{x}_2 + m_{\mathrm{C}}\dot{y}\ddot{y} + k(y - x_1)(\dot{y} - \dot{x}_1) + k(x_2 - y)(\dot{x}_2 - \dot{y}) = 0.$$

Shrnutím členů u $\dot{x}_1, \dot{x}_2, \dot{y}$ (nebo přímo z $F_i = -\partial V / \partial q_i$) dostaneme soustavu tří spřažených pohybových rovnic:
$$\begin{aligned}
m_{\mathrm{O}}\ddot{x}_1 &= -k(x_1 - y), \\
m_{\mathrm{O}}\ddot{x}_2 &= -k(x_2 - y), \\
m_{\mathrm{C}}\ddot{y} &= -k\bigl[(y - x_1) + (y - x_2)\bigr] = -k(2y - x_1 - x_2).
\end{aligned}$$
Tato soustava připouští triviální řešení $x_1 = y = x_2 = v\,t$ (rovnoměrný posuv celé molekuly, $\omega = 0$), které však nepředstavuje kmitání.

Hledáme harmonické normální módy ve tvaru:
$$x_{1,2}(t) = A_{1,2}e^{i\omega t}, \qquad y(t) = Be^{i\omega t}.$$
Zavedeme zkrácené označení $\omega_1^2 = \frac{k}{m_{\mathrm{O}}}$ a $\omega_2^2 = \frac{k}{m_{\mathrm{C}}}$. Dosazením do pohybových rovnic obdržíme:
$$\begin{aligned}
-\omega^2 A_1 &= -\omega_1^2(A_1 - B) &&\implies& (\omega_1^2 - \omega^2)A_1 - \omega_1^2 B &= 0, \\
-\omega^2 A_2 &= -\omega_1^2(A_2 - B) &&\implies& (\omega_1^2 - \omega^2)A_2 - \omega_1^2 B &= 0, \\
-\omega^2 B &= -\omega_2^2(2B - A_1 - A_2) &&\implies& \omega_2^2 A_1 + \omega_2^2 A_2 + (\omega^2 - 2\omega_2^2)B &= 0.
\end{aligned}$$

V maticovém zápisu má tato homogenní lineární soustava tvar $M\vec{v} = \vec{0}$:
$$\underbrace{\begin{pmatrix}
\omega_1^2 - \omega^2 & 0 & -\omega_1^2 \\
0 & \omega_1^2 - \omega^2 & -\omega_1^2 \\
\omega_2^2 & \omega_2^2 & \omega^2 - 2\omega_2^2
\end{pmatrix}}_{M}
\begin{pmatrix} A_1 \\ A_2 \\ B \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}.$$

Netriviální řešení $(A_1, A_2, B) \neq \vec{0}$ existuje tehdy a jen tehdy, když je determinant matice nulový, tj. $\det M = 0$:
$$\begin{aligned}
\det M &= (\omega_1^2 - \omega^2)^2(\omega^2 - 2\omega_2^2) + (\omega_1^2 - \omega^2)\omega_1^2\omega_2^2 + \omega_1^2\omega_2^2(\omega_1^2 - \omega^2) \\
&= (\omega_1^2 - \omega^2)\bigl[(\omega_1^2 - \omega^2)(\omega^2 - 2\omega_2^2) + 2\omega_1^2\omega_2^2\bigr] \\
&= (\omega_1^2 - \omega^2)\bigl[-\omega^4 + \omega^2(\omega_1^2 + 2\omega_2^2)\bigr] = 0.
\end{aligned}$$
:::

### Vlastní frekvence a normální módy <span class="page-ref">str. 34</span>

Z charakteristické rovnice $\det M = 0$ plyne kromě translačního módu $\Omega_0 = 0$ dvojice netriviálních vlastních frekvencí:

$$\Omega_1 = \omega_1 = \sqrt{\frac{k}{m_{\mathrm{O}}}}, \qquad \Omega_2 = \sqrt{\omega_1^2 + 2\omega_2^2} = \sqrt{k\left(\frac{1}{m_{\mathrm{O}}} + \frac{2}{m_{\mathrm{C}}}\right)}.$$

::: {.poznamka}
**Poznámka k rukopisu:** V původních poznámkách na str. 33 byla ve třetí rovnici chybně vytknuta dvojka jako $2(\omega^2 - \omega_2^2)B$ namísto $(\omega^2 - 2\omega_2^2)B$, což vedlo k $\Omega_2 = \sqrt{\omega_1^2 + \omega_2^2}$. Správná frekvence je $\Omega_2 = \sqrt{\omega_1^2 + 2\omega_2^2}$, pro niž platí přesné zachování polohy těžiště $2m_{\mathrm{O}}A + m_{\mathrm{C}}B = 0$.
:::

Příslušné vlastní vektory určují dva podélné normální módy molekuly $\mathrm{CO}_2$:

1. **Symetrické natahování ($\Omega_1 = \omega_1$):**
   Z prvních dvou rovnic plyne $B = 0$ a ze třetí $A_1 = -A_2$. Prostřední atom uhlíku zůstává v klidu a oba atomy kyslíku kmitají synchronně proti sobě (oba od uhlíku nebo oba k němu).
2. **Antisymetrické natahování ($\Omega_2 = \sqrt{\omega_1^2 + 2\omega_2^2}$):**
   Z prvních dvou rovnic plyne $A_1 = A_2 = -\frac{\omega_1^2}{2\omega_2^2}B = -\frac{m_{\mathrm{C}}}{2m_{\mathrm{O}}}B \neq 0$. Oba atomy kyslíku se pohybují stejným směrem, zatímco atom uhlíku kmitá proti nim tak, že těžiště molekuly zůstává na místě ($2m_{\mathrm{O}}A_1 + m_{\mathrm{C}}B = 0$). **Tento mód je klíčový pro infračervenou (IR) absorpci atmosféry**, neboť při něm dochází ke změně elektrického dipólového momentu molekuly.

<figure class="diagram">
<svg viewBox="0 0 580 230" width="100%" role="img" aria-label="Podélné normální módy molekuly CO2">
  <defs>
    <marker id="arrow-co2-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent)"/>
    </marker>
    <marker id="arrow-co2-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="var(--diagram-accent2)"/>
    </marker>
  </defs>
  <!-- Row 1: Equilibrium -->
  <text x="16" y="47" font-size="12" font-weight="600" fill="currentColor">Rovnovážný stav</text>
  <path d="M 218 42 L 228 42 L 234 32 L 244 52 L 254 32 L 264 52 L 274 32 L 280 42 L 290 42" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
  <path d="M 326 42 L 336 42 L 342 32 L 352 52 L 362 32 L 372 52 L 382 32 L 388 42 L 398 42" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
  <circle cx="200" cy="42" r="17" fill="var(--diagram-muted)" opacity="0.25" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
  <circle cx="308" cy="42" r="17" fill="var(--diagram-accent)" opacity="0.2" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
  <circle cx="416" cy="42" r="17" fill="var(--diagram-muted)" opacity="0.25" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
  <text x="194" y="47" font-size="13" font-weight="600" fill="currentColor">O</text>
  <text x="303" y="47" font-size="13" font-weight="600" fill="currentColor">C</text>
  <text x="410" y="47" font-size="13" font-weight="600" fill="currentColor">O</text>
  <text x="193" y="72" font-size="11" font-style="italic" fill="var(--diagram-muted)">x&#x2081;</text>
  <text x="304" y="72" font-size="11" font-style="italic" fill="var(--diagram-muted)">y</text>
  <text x="409" y="72" font-size="11" font-style="italic" fill="var(--diagram-muted)">x&#x2082;</text>
  <!-- Row 2: Symmetric mode -->
  <text x="16" y="119" font-size="12" font-weight="600" fill="var(--diagram-accent)">Symetrický mód &#x3A9;&#x2081;</text>
  <text x="16" y="135" font-size="11" fill="var(--diagram-muted)">B = 0,  A&#x2081; = &#x2212;A&#x2082;</text>
  <line x1="178" y1="120" x2="146" y2="120" stroke="var(--diagram-accent)" stroke-width="2.4" marker-end="url(#arrow-co2-a)"/>
  <line x1="438" y1="120" x2="470" y2="120" stroke="var(--diagram-accent)" stroke-width="2.4" marker-end="url(#arrow-co2-a)"/>
  <path d="M 218 120 L 228 120 L 234 110 L 244 130 L 254 110 L 264 130 L 274 110 L 280 120 L 290 120" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
  <path d="M 326 120 L 336 120 L 342 110 L 352 130 L 362 110 L 372 130 L 382 110 L 388 120 L 398 120" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
  <circle cx="200" cy="120" r="17" fill="var(--diagram-accent)" opacity="0.18" stroke="var(--diagram-accent)" stroke-width="1.9"/>
  <circle cx="308" cy="120" r="17" fill="var(--diagram-muted)" opacity="0.22" stroke="var(--diagram-stroke)" stroke-width="1.8"/>
  <circle cx="416" cy="120" r="17" fill="var(--diagram-accent)" opacity="0.18" stroke="var(--diagram-accent)" stroke-width="1.9"/>
  <text x="194" y="125" font-size="13" font-weight="600" fill="currentColor">O</text>
  <text x="303" y="125" font-size="13" font-weight="600" fill="currentColor">C</text>
  <text x="410" y="125" font-size="13" font-weight="600" fill="currentColor">O</text>
  <text x="296" y="151" font-size="11" fill="var(--diagram-muted)">v klidu</text>
  <!-- Row 3: Antisymmetric mode -->
  <text x="16" y="191" font-size="12" font-weight="600" fill="var(--diagram-accent2)">Antisymetrický mód &#x3A9;&#x2082;</text>
  <text x="16" y="207" font-size="11" fill="var(--diagram-muted)">IR aktivní (změna dipólu)</text>
  <line x1="200" y1="168" x2="174" y2="168" stroke="var(--diagram-accent2)" stroke-width="2.3" marker-end="url(#arrow-co2-b)"/>
  <line x1="308" y1="168" x2="352" y2="168" stroke="var(--diagram-accent2)" stroke-width="2.3" marker-end="url(#arrow-co2-b)"/>
  <line x1="416" y1="168" x2="390" y2="168" stroke="var(--diagram-accent2)" stroke-width="2.3" marker-end="url(#arrow-co2-b)"/>
  <path d="M 218 194 L 228 194 L 234 184 L 244 204 L 254 184 L 264 204 L 274 184 L 280 194 L 290 194" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
  <path d="M 326 194 L 336 194 L 342 184 L 352 204 L 362 184 L 372 204 L 382 184 L 388 194 L 398 194" fill="none" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
  <circle cx="200" cy="194" r="17" fill="var(--diagram-accent2)" opacity="0.18" stroke="var(--diagram-accent2)" stroke-width="1.9"/>
  <circle cx="308" cy="194" r="17" fill="var(--diagram-accent2)" opacity="0.3" stroke="var(--diagram-accent2)" stroke-width="1.9"/>
  <circle cx="416" cy="194" r="17" fill="var(--diagram-accent2)" opacity="0.18" stroke="var(--diagram-accent2)" stroke-width="1.9"/>
  <text x="194" y="199" font-size="13" font-weight="600" fill="currentColor">O</text>
  <text x="303" y="199" font-size="13" font-weight="600" fill="currentColor">C</text>
  <text x="410" y="199" font-size="13" font-weight="600" fill="currentColor">O</text>
  <text x="488" y="199" font-size="11" fill="var(--diagram-muted)">&#x200B;2m&#x2092;A + m&#x1D9C;B = 0</text>
</svg>
<figcaption>Model spřažených podélných kmitů lineární molekuly $\mathrm{CO}_2$. V rovnovážném stavu jsou oba atomy kyslíku vázány k atomu uhlíku pružinami o tuhosti $k$. V symetrickém módu $\Omega_1 = \omega_1$ zůstává uhlík v klidu; v antisymetrickém módu $\Omega_2 = \sqrt{\omega_1^2 + 2\omega_2^2}$ se uhlík pohybuje proti oběma kyslíkům, aby těžiště zůstalo zachováno.</figcaption>
</figure>

Pro typické počáteční podmínky je obecný pohyb lineární kombinací (superpozicí) obou normálních módů:

$$\begin{aligned}
x_1(t) &= A_{11}\cos(\Omega_1 t + \varphi_1) + A_{12}\cos(\Omega_2 t + \varphi_2), \\
x_2(t) &= -A_{11}\cos(\Omega_1 t + \varphi_1) + A_{12}\cos(\Omega_2 t + \varphi_2), \\
y(t) &= -\frac{2m_{\mathrm{O}}}{m_{\mathrm{C}}}A_{12}\cos(\Omega_2 t + \varphi_2).
\end{aligned}$$

### Spektrum pohybu

Vyneseme-li amplitudu odezvy v závislosti na frekvenci, obdržíme **spektrum pohybu** se dvěma ostrými píky na vlastních frekvencích $\Omega_1$ a $\Omega_2$. V reálném prostředí nejsou tyto spektrální čáry nekonečně úzké, nýbrž vykazují konečné **rozšíření způsobené interakcí s okolním prostředím** (efektivním „třením“ neboli tlumením, jak jsme viděli u Lorentzovy křivky).
