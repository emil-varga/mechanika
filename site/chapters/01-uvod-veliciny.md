# Úvod a fyzikální veličiny

## Fyzika a mechanika <span class="page-ref">str. 1</span>

Fyzika studuje obecné vlastnosti látek a polí. Protože jde o **empirickou vědu**, všechna její tvrzení musejí být alespoň v principu přímo nebo nepřímo ověřitelná či vyvratitelná experimentem (falzifikovatelná).

Při tvorbě fyzikálních teorií se řídíme tzv. **Occamovou břitvou**: modely a tvrzení by měly být co nejjednodušší, avšak v souladu se všemi dostupnými pozorováními. Není-li nějaká část teorie nezbytná pro vysvětlení pozorovaných jevů, z teorie se odstraní.

**Mechanika** je odvětví fyziky zabývající se pohybem těles a jejich vzájemným silovým působením. Tradičně ji dělíme na:

- **kinematiku** — popis pohybu bez ohledu na jeho příčiny,
- **dynamiku** — studium příčin pohybu (jak síly pohyb vyvolávají a mění v čase),
- **statiku** — podmínky rovnováhy těles v klidu.

Podle měřítek a rychlostí rozlišujeme mechaniku **klasickou (newtonovskou)**, **relativistickou** (rychlosti blízké rychlosti světla nebo silná gravitační pole) a **kvantovou** (mikroskopické vzdálenosti a malé hmotnosti, kde pojmy přesné polohy a trajektorie ztrácejí původní smysl). Každý model má své **meze platnosti**.

Podle druhu studovaného objektu se mechanika dále větví na mechaniku **tuhých těles**, **elastické a plastické deformace** a **hydrodynamiku / aerodynamiku** (mechaniku kapalin a plynů). V přednášce postupujeme podle posloupnosti (hierarchie) aproximací:

1. **hmotný bod**,
2. **soustava hmotných bodů**,
3. **mechanika spojitého prostředí (reologie)**.

### Prostor a čas v klasické mechanice

- **Prostor** uvažujeme jako **homogenní a izotropní trojrozměrné (3D) kontinuum** — fyzikální zákony nezávisejí na tom, kde v prostoru se nacházíme (homogenita), ani kterým směrem se díváme (izotropie).
- **Čas** je v klasické mechanice **absolutní jednorozměrné (1D) kontinuum**, které plyne rovnoměrně a nezávisle na stavu pozorovatele. Nezávisí na tom, kde si zvolíme počátek měření $t = 0$.

## Fyzikální veličiny a soustava SI <span class="page-ref">str. 1</span>

Vlastnosti fyzikálních systémů charakterizujeme kvantitativně pomocí fyzikálních veličin. Každá fyzikální veličina $X$ má svou **číselnou hodnotu** $\{X\}$ a **jednotku** $[X]$:

$$X = \{X\}\,[X].$$

Podle závislosti na velikosti systému (množství látky) rozlišujeme veličiny:

- **extenzivní** — závisejí na velikosti systému, pro celý systém se sčítají (např. délka, hmotnost, objem, energie),
- **intenzivní** — nezávisejí na velikosti systému, jednotlivé části mají stejnou hodnotu jako celek (např. teplota, hustota, tlak, koncentrace).

Podle matematického charakteru (tedy kolik čísel je nutných k určení veličiny a jak se mění při transformaci souřadnic) dělíme veličiny na:

- **skaláry** — jediné číslo s jednotkou (např. hmotnost, čas, teplota),
- **vektory** — mají velikost a směr; ve 3D jsou určeny třemi složkami (např. poloha, rychlost, zrychlení, síla),
- **tenzory** — obecnější objekty často reprezentované maticemi, popisující např. směrově závislou odezvu materiálu (tenzor deformace, napětí, setrvačnosti),
- **fyzikální pole** — přiřazení hodnoty (skalární, vektorové či tenzorové) každému bodu v prostoru a čase; vyžadují spojitě nekonečně mnoho hodnot.

### Základní jednotky SI a předpony

Mezinárodní soustava jednotek **SI** definuje sedm základních jednotek (redefinice SI z roku 2019), z nichž se všechny ostatní jednotky odvozují (např. $[f] = \mathrm{Hz} = \mathrm{s}^{-1}$, $[F] = \mathrm{N} = \mathrm{kg\cdot m\cdot s^{-2}}$, $[E] = \mathrm{J} = \mathrm{kg\cdot m^2\cdot s^{-2}}$):

| Veličina | Základní jednotka | Značka | Princip definice (SI 2019) |
| :--- | :--- | :---: | :--- |
| délka | metr | $\mathrm{m}$ | fixace rychlosti světla $c$ a definice sekundy |
| hmotnost | kilogram | $\mathrm{kg}$ | fixace Planckovy konstanty $h$ a definic $\mathrm{s}$ a $\mathrm{m}$ |
| čas | sekunda | $\mathrm{s}$ | fixace frekvence cesiového přechodu $\Delta\nu_{\mathrm{Cs}}$ |
| elektrický proud | ampér | $\mathrm{A}$ | fixace elementárního náboje $e$ a definice sekundy |
| termodynamická teplota | kelvin | $\mathrm{K}$ | fixace Boltzmannovy konstanty $k_\mathrm{B}$ |
| látkové množství | mol | $\mathrm{mol}$ | fixace Avogadrovy konstanty $N_\mathrm{A}$ |
| svítivost | kandela | $\mathrm{cd}$ | fixace světelné účinnosti monochromatického záření |

::: {.poznamka}
**Poznámka.** Kilogram ($\mathrm{kg}$) je jediná základní jednotka SI, která již ve svém základním názvu obsahuje dekadickou předponu.
:::

K vyjadřování dekadických násobků a dílů slouží standardní **předpony SI**:

| Předpona | Značka | Faktor | Předpona | Značka | Faktor |
| :--- | :---: | :---: | :--- | :---: | :---: |
| quetta | Q | $10^{30}$ | deci | d | $10^{-1}$ |
| ronna | R | $10^{27}$ | centi | c | $10^{-2}$ |
| yotta | Y | $10^{24}$ | mili | m | $10^{-3}$ |
| zetta | Z | $10^{21}$ | mikro | $\mu$ | $10^{-6}$ |
| exa | E | $10^{18}$ | nano | n | $10^{-9}$ |
| peta | P | $10^{15}$ | piko | p | $10^{-12}$ |
| tera | T | $10^{12}$ | femto | f | $10^{-15}$ |
| giga | G | $10^{9}$ | atto | a | $10^{-18}$ |
| mega | M | $10^{6}$ | zepto | z | $10^{-21}$ |
| kilo | k | $10^{3}$ | jokto | y | $10^{-24}$ |
| hekto | h | $10^{2}$ | ronto | r | $10^{-27}$ |
| deka | da | $10^{1}$ | kvekto | q | $10^{-30}$ |

### Přesné a fundamentální konstanty

Následující definující konstanty mají v soustavě SI **přesné** (definované) hodnoty:

$$\begin{aligned}
c &= 299\,792\,458\,\mathrm{m/s} && \text{(rychlost světla ve vakuu)}, \\
h &= 6{,}626\,070\,15 \times 10^{-34}\,\mathrm{J\cdot s} && \text{(Planckova konstanta)}, \\
\hbar &= \frac{h}{2\pi} \approx 1{,}054\,57 \times 10^{-34}\,\mathrm{J\cdot s} && \text{(redukovaná Planckova konstanta)}, \\
k_\mathrm{B} &= 1{,}380\,649 \times 10^{-23}\,\mathrm{J\cdot K^{-1}} && \text{(Boltzmannova konstanta)}, \\
N_\mathrm{A} &= 6{,}022\,140\,76 \times 10^{23}\,\mathrm{mol^{-1}} && \text{(Avogadrova konstanta)}, \\
e &= 1{,}602\,176\,634 \times 10^{-19}\,\mathrm{C} && \text{(elementární náboj)}.
\end{aligned}$$

K nim přistupuje experimentálně určovaná fundamentální **Newtonova gravitační konstanta**:

$$G \approx 6{,}6743 \times 10^{-11}\,\mathrm{m^3\cdot kg^{-1}\cdot s^{-2}}.$$

Pomocí $G$, $\hbar$ a $c$ můžeme sestrojit charakteristickou škálu velmi malých délek — **Planckovu délku** — a srovnat ji s velikostí pozorovatelného vesmíru $L_\mathrm{U}$:

$$L_\mathrm{P} = \sqrt{\frac{G\hbar}{c^3}} \approx 10^{-35}\,\mathrm{m}, \qquad L_\mathrm{U} \approx 8{,}8 \times 10^{26}\,\mathrm{m}.$$

Jejich geometrický průměr leží překvapivě přímo v makroskopickém světě, na hranici rozlišení lidského oka:

$$\sqrt{L_\mathrm{P} L_\mathrm{U}} \approx 0{,}1\,\mathrm{mm}.$$

### Převody mezi zdánlivě různými jednotkami

Rozměrové fyzikální konstanty umožňují převádět mezi zdánlivě nesouměřitelnými veličinami. V částicové fyzice se tak díky Einsteinově relaci $E = mc^2$ běžně udává klidová hmotnost v jednotkách $\mathrm{eV}/c^2$ (v přirozených jednotkách s $c = 1$ přímo v $\mathrm{eV}$):

$$1\,\mathrm{eV}/c^2 \approx \frac{1{,}602 \times 10^{-19}\,\mathrm{J}}{c^2} \approx 1{,}78 \times 10^{-36}\,\mathrm{kg}.$$

Pro ilustraci řádových měřítek:

- klidová hmotnost elektronu: $m_e \approx 511\,\mathrm{keV}/c^2$,
- hmotnost octomilky: $m \approx 1\,\mathrm{mg} \approx 10^{29}\,\mathrm{eV}/c^2$.

::: {.priklad}
**Příklad (Definice parseku).** <span class="page-ref">str. 2</span>

Vzdálenost blízké hvězdy od Země můžeme změřit pomocí tzv. **roční paralaxy**: polohu hvězdy vůči velmi vzdálenému hvězdnému pozadí změříme ve dvou protilehlých bodech oběžné dráhy Země kolem Slunce a určíme úhel $p$. Poloměr dráhy Země kolem Slunce činí jednu astronomickou jednotku ($1\,\mathrm{au} \approx 1{,}496 \times 10^{11}\,\mathrm{m}$).

<figure class="diagram">
<svg viewBox="0 0 460 220" width="460" height="220" role="img" aria-label="Roční paralaxa hvězdy a definice parseku">
<title>Definice parseku pomocí roční paralaxy</title>
<ellipse cx="170" cy="175" rx="115" ry="26" fill="none" stroke="var(--diagram-muted)" stroke-width="1.5" stroke-dasharray="5 4"/>
<circle cx="170" cy="175" r="10" fill="var(--diagram-accent2)" opacity="0.25" stroke="var(--diagram-accent2)" stroke-width="1.8"/>
<text x="170" y="198" text-anchor="middle" font-size="11" fill="var(--diagram-muted)">Slunce</text>
<line x1="55" y1="175" x2="170" y2="175" stroke="var(--diagram-accent)" stroke-width="2"/>
<text x="112" y="169" text-anchor="middle" font-size="12" font-style="italic" fill="var(--diagram-accent)">1 au</text>
<line x1="170" y1="175" x2="170" y2="30" stroke="var(--diagram-stroke)" stroke-width="1.5" stroke-dasharray="4 3"/>
<text x="180" y="108" font-size="13" font-style="italic" fill="var(--diagram-stroke)">d</text>
<line x1="55" y1="175" x2="170" y2="30" stroke="var(--diagram-stroke)" stroke-width="1.6"/>
<line x1="285" y1="175" x2="170" y2="30" stroke="var(--diagram-muted)" stroke-width="1.3" stroke-dasharray="4 3"/>
<path d="M 148 58 A 36 36 0 0 0 170 66" fill="none" stroke="var(--diagram-accent)" stroke-width="1.5"/>
<text x="150" y="79" font-size="13" font-style="italic" fill="var(--diagram-accent)">p</text>
<circle cx="55" cy="175" r="5" fill="var(--diagram-accent)"/>
<circle cx="285" cy="175" r="5" fill="var(--diagram-muted)"/>
<text x="36" y="180" text-anchor="end" font-size="11" fill="var(--diagram-stroke)">Země</text>
<text x="303" y="180" font-size="11" fill="var(--diagram-muted)">Země (+6 měs.)</text>
<polygon points="170,22 172.3,27.8 178.5,28.2 173.7,32.2 175.3,38.2 170,34.8 164.7,38.2 166.3,32.2 161.5,28.2 167.7,27.8" fill="var(--diagram-accent2)"/>
<text x="185" y="34" font-size="12" fill="var(--diagram-stroke)">hvězda</text>
<text x="330" y="65" font-size="12" fill="var(--diagram-stroke)">1&#8243; = (1/60)&#8242;</text>
<text x="330" y="85" font-size="12" fill="var(--diagram-stroke)">1&#8242; = (1/60)&#176;</text>
<text x="330" y="112" font-size="12" fill="var(--diagram-accent)">p = 1&#8243; &#8660; d = 1 pc</text>
</svg>
<figcaption>Geometrie roční paralaxy: z polohy Země na opačných stranách oběžné dráhy kolem Slunce svírá základna $1\,\mathrm{au}$ u hvězdy úhel $p$.</figcaption>
</figure>

Z pravoúhlého trojúhelníku plyne vzdálenost $d$ k hvězdě:

$$d = \frac{1\,\mathrm{au}}{\tan p} \approx \frac{1\,\mathrm{au}}{p},$$

kde přiblížení $\tan p \approx p$ platí pro malé úhly $p \ll 1$ vyjádřené v radiánech. V astronomii se malé úhly udávají v úhlových minutách ($1' = (1/60)^\circ$) a úhlových vteřinách ($1'' = (1/60)' = (1/3600)^\circ$).

Jeden **parsek** ($\mathrm{pc}$) je definován jako vzdálenost odpovídající paralaxe $p = 1''$:

$$1\,\mathrm{pc} \approx \frac{1\,\mathrm{au}}{\tan(1'')} \approx 3{,}1 \times 10^{16}\,\mathrm{m} \approx 3{,}26\,\mathrm{ly},$$

kde $\mathrm{ly}$ značí světelný rok (*light-year*).
:::

## Rozměry fyzikálních veličin a rozměrová analýza <span class="page-ref">str. 2</span>

Aby měly fyzikální rovnice smysl, musejí mít obě jejich strany **konzistentní jednotky** (stejný fyzikální rozměr). Například pro druhý Newtonův zákon $F = ma$ platí

$$[F] = \mathrm{N} = \mathrm{kg\cdot m\cdot s^{-2}}, \qquad [m] = \mathrm{kg}, \qquad [a] = \mathrm{m\cdot s^{-2}},$$

tedy $[F] = [m][a]$. Kontrola rozměrů představuje rychlý a účinný nástroj pro ověřování výpočtů (je to však podmínka nutná, nikoli postačující).

Z rozměrové konzistence mimo jiné plyne, že do **transcendentních funkcí** ($\sin$, $\cos$, $\exp$, $\ln$ apod.) smíme vkládat výhradně **bezrozměrné veličiny**. Je to dobře vidět například na Taylorově rozvoji kosinu:

$$\cos(x) = 1 - \frac{1}{2}x^2 + \frac{1}{24}x^4 - \dots$$

Aby měl součet na pravé straně smysl, musejí mít všechny členy stejný rozměr $[1]$ jako první člen $1$. Argument $x$ proto musí být bezrozměrný (např. úhel v radiánech).

::: {.veta}
**Princip rozměrové analýzy (Buckinghamův $\Pi$-teorém).** Předpokládejme, že hledaná veličina $Y$ závisí na veličinách $X_1, X_2, \dots, X_n$. V mechanice má rozměr každé veličiny tvar

$$[X_k] = \mathrm{kg}^{\alpha_k}\,\mathrm{m}^{\beta_k}\,\mathrm{s}^{\gamma_k}.$$

Úlohou je najít takové exponenty $a_1, \dots, a_n$, aby platilo $[Y] = [X_1^{a_1} X_2^{a_2} \cdots X_n^{a_n}]$. Potom můžeme hledaný vztah zapsat jako

$$Y = C(\Pi_1, \Pi_2, \dots, \Pi_m)\, X_1^{a_1} X_2^{a_2} \cdots X_n^{a_n},$$

kde $\Pi_1, \Pi_2, \dots, \Pi_m$ jsou nezávislé **bezrozměrné skupiny** sestavené z veličin $X_i$. Pokud žádné takové skupiny neexistují, redukuje se neznámá funkce na čisté číslo $C \approx 1$ (případně na násobek $(2\pi)^\nu$).
:::

::: {.priklad}
**Příklad (Perioda kmitů kyvadla).** <span class="page-ref">str. 2</span>

Mějme matematické kyvadlo o hmotnosti závaží $m$ na závěsu délky $l$ v homogenním tíhovém poli s tíhovým zrychlením $g$ a počáteční úhlovou výchylkou $\theta_0$. Jaká je perioda $T$ jeho kmitů?

Rozměry zadaných veličin jsou:

$$[T] = \mathrm{s}, \qquad [m] = \mathrm{kg}, \qquad [l] = \mathrm{m}, \qquad [g] = \mathrm{m\cdot s^{-2}}, \qquad [\theta_0] = 1.$$

Z veličin $m, l, g$ **nelze sestavit žádnou bezrozměrnou kombinaci** $\Pi$ (kilogram se vyskytuje pouze v $m$, sekunda pouze v $g$). Funkce $C$ proto může záviset jedině na bezrozměrném úhlu $\theta_0$. Jediná kombinace veličin $m, l, g$, která má rozměr sekundy, je:

$$T = C(\theta_0)\, m^0 l^{1/2} g^{-1/2} = C(\theta_0)\sqrt{\frac{l}{g}} \sim \sqrt{\frac{l}{g}}.$$

Přesný výpočet pro malé výchylky ($\theta_0 \to 0$) dává chybějící bezrozměrný faktor $C(0) = 2\pi$, tedy $T = 2\pi\sqrt{l/g}$.
:::

::: {.priklad}
**Příklad (Energie atomové bomby — test Trinity).** <span class="page-ref">str. 3</span>

Z odtajněné fotografie jaderného výbuchu Trinity (1945) odečteme poloměr ohnivé koule $R \approx 150\,\mathrm{m}$ v čase $t = 0{,}025\,\mathrm{s}$ ($25\,\mathrm{ms}$). Jaká energie $E$ se při výbuchu uvolnila?

Relevantními veličinami jsou tlak a hustota okolního vzduchu $(p_0, \rho_0)$, tlak a hustota horkého plynu uvnitř ohnivé koule $(p, \rho)$, poloměr čela rázové vlny $R$ a čas $t$. Jejich rozměry jsou $[p] = [p_0] = \mathrm{kg\cdot m^{-1}\cdot s^{-2}}$, $[\rho] = [\rho_0] = \mathrm{kg\cdot m^{-3}}$, $[R] = \mathrm{m}$, $[t] = \mathrm{s}$ a $[E] = \mathrm{kg\cdot m^2\cdot s^{-2}}$.

Ze stavových a geometrických veličin lze sestavit tři bezrozměrné skupiny:

$$\Pi_1 = \frac{p_0}{p} \ll 1, \qquad \Pi_2 = \frac{\rho}{\rho_0} \ll 1, \qquad \Pi_3 = \frac{p_0 t^2}{\rho_0 R^2}.$$

Uvnitř ohnivé koule je obrovský tlak ($p \gg p_0$) a plyn je extrémně zahřátý a zředěný ($\rho \ll \rho_0$), takže parametry $\Pi_1$ a $\Pi_2$ jsou zanedbatelné: šíření rázové vlny je určeno především tím, jak rychle je vlna schopna odsunout okolní vzduch o hustotě $\rho_0$.

Pro odhad třetí skupiny využijeme vztah pro rychlost zvuku ve vzduchu:

$$\frac{p_0}{\rho_0} \approx c_{\mathrm{zvuk}}^2, \qquad c_{\mathrm{zvuk}} \approx 340\,\mathrm{m/s},$$

odkud po dosazení $R \approx 150\,\mathrm{m}$ a $t = 0{,}025\,\mathrm{s}$ plyne

$$\Pi_3 \approx c_{\mathrm{zvuk}}^2 \frac{t^2}{R^2} \approx (340\,\mathrm{m/s})^2 \frac{(0{,}025\,\mathrm{s})^2}{(150\,\mathrm{m})^2} \approx 3 \times 10^{-3} \ll 1.$$

Ne všechny veličiny $p_0, \rho_0, R, t$ jsou tedy stejně důležité: méně podstatný bude okolní tlak $p_0$, protože čelo ohnivé koule překonává především **setrvačnost** (tj. hustotu $\rho_0$) okolního vzduchu.

Zapišme formální součin $E = p_0^a \rho_0^b R^c t^d$. Porovnáním exponentů u $\mathrm{kg}$, $\mathrm{m}$ a $\mathrm{s}$ dostáváme soustavu tří rovnic pro čtyři neznámé:

$$\begin{cases}
a + b = 1 & (\mathrm{kg}), \\
-a - 3b + c = 2 & (\mathrm{m}), \\
-2a + d = -2 & (\mathrm{s}).
\end{cases}$$

*(Pozn.: v původním rukopise je v druhé rovnici drobný překlep $-2a$ místo $-a$ a v následující větě jsou zaměněny indexy $a$ a $b$; níže uvádíme algebraicky správné přiřazení.)*

- Volba $a = 1,\ b = 0$ (zachování $p_0$, vypuštění $\rho_0$) vede na $d = 0$ a $c = 3$, tj. $E = C p_0 R^3$. To je fyzikálně nesprávně, protože poloměr ohnivé koule by vůbec nezávisel na čase $t$.
- Naopak volba $a = 0,\ b = 1$ (zachování $\rho_0$, vypuštění $p_0$) vede na $d = -2$ a $c = 5$, tedy

$$E = C \frac{\rho_0 R^5}{t^2}.$$

Přesná hydrodynamická teorie silných rázových vln (G. I. Taylor, 1950) dává pro vzduch bezrozměrný koeficient $C \approx 1$. Dosazením $\rho_0 \approx 1{,}3\,\mathrm{kg/m^3}$ *(v rukopise přibližně $1\,\mathrm{kg/m^3}$)*, $R \approx 150\,\mathrm{m}$ a $t = 0{,}025\,\mathrm{s}$ dostáváme:

$$E \approx 1 \times \frac{1{,}3\,\mathrm{kg/m^3} \times (150\,\mathrm{m})^5}{(0{,}025\,\mathrm{s})^2} \approx 1{,}6 \times 10^{14}\,\mathrm{J} \approx 38\,\mathrm{kt\ TNT},$$

přičemž $1\,\mathrm{kt\ TNT} \approx 4{,}2 \times 10^{12}\,\mathrm{J}$. Skutečná uvolněná energie testu Trinity činila přibližně **$20\text{–}22\,\mathrm{kt\ TNT}$** — na pouhý rozměrový odhad z jediné fotografie jde o vynikající shodu.
:::
