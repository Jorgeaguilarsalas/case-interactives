import nbformat as nbf
nb = nbf.v4.new_notebook()
C = []
def md(s): C.append(nbf.v4.new_markdown_cell(s.strip()))
def code(s): C.append(nbf.v4.new_code_cell(s.strip()))

md(r"""
# Nachfrageprognose Hamburg – Regression und Interpretierbarkeit

**Synthetisches Lernbeispiel – keine Europcar-Daten.** Wochenmieten zweier Stationen (Hamburg Flughafen, Hamburg City), 16 Wochen.

Aufbau angelehnt an *Interpretable Machine Learning* (Molnar), Kapitel „Data and Models“, und an das Notebook *Regression for Interpretability*:

1. Daten und Variablen
2. Abhängigkeiten zwischen den Variablen (Pearson, normalisierte Mutual Information, Paarplots)
3. Modellvergleich: lineare Regression, Ridge, Lasso, Entscheidungsbaum, Random Forest, SVM
4. Interpretation: Koeffizienten mit Konfidenzintervall, Weight Plot, Effect Plot, Einzelprognose
5. Diagnose: Residuen, Ist gegen Prognose
6. Regularisierung: Koeffizientenvergleich, Heatmap, Lasso-Pfad
7. Fazit

> *ES:* Cada sección tiene una explicación corta en español (en cursiva) para estudiar; los títulos, tablas y gráficos están en alemán para poder enseñarlo.
""")

code(r"""
import numpy as np, pandas as pd, matplotlib.pyplot as plt, seaborn as sns
import statsmodels.api as sm
from sklearn.linear_model import LinearRegression, Ridge, Lasso, lasso_path
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.svm import SVR
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.metrics import mean_absolute_error, mean_squared_error, normalized_mutual_info_score
pd.set_option('display.precision', 3)
sns.set_theme(style='whitegrid')
RNG = 42
""")

md(r"""
## 1 · Daten und Variablen

| Spalte | Bedeutung |
|---|---|
| `station` | Hamburg Flughafen oder Hamburg City |
| `kw` | Kalenderwoche (14–17 Frühjahr, 27–30 Sommer) |
| `buchungsstand` | bestätigte Buchungen 28 Tage vor der Woche – das, was bei der Prognose schon bekannt ist |
| `sommer` | 1 = Sommerwoche, 0 = sonst |
| `event` | 1 = Messe oder Event in der Stadt |
| `flughafen` | 1 = Flughafenstation |
| `mieten` | tatsächliche Mieten der Woche – **Zielgröße** |

*ES: Igual que en el libro (bicicletas), predecimos la demanda de la semana con lo que ya se sabe 28 días antes: reservas, temporada, eventos y tipo de estación. Solo hay 16 filas: es un ejemplo para aprender el método, no un modelo real.*
""")

code(r"""
rows = [('Flughafen',14,97,0,0,90),('Flughafen',15,105,0,0,90),('Flughafen',16,73,0,1,86),('Flughafen',17,122,0,0,99),
        ('Flughafen',27,129,1,0,124),('Flughafen',28,80,1,0,103),('Flughafen',29,95,1,1,122),('Flughafen',30,86,1,0,100),
        ('City',14,88,0,0,67),('City',15,77,0,0,58),('City',16,75,0,1,68),('City',17,51,0,0,44),
        ('City',27,83,1,0,84),('City',28,83,1,0,80),('City',29,76,1,1,84),('City',30,89,1,0,86)]
df = pd.DataFrame(rows, columns=['station','kw','buchungsstand','sommer','event','mieten'])
df['flughafen'] = (df.station == 'Flughafen').astype(int)
FEATURES = ['buchungsstand','sommer','event','flughafen']
X, y = df[FEATURES], df['mieten']
df
""")

code(r"""
df[['buchungsstand','mieten']].describe().T
""")

md(r"""
## 2 · Abhängigkeiten zwischen den Variablen

Viele Interpretationsmethoden setzen voraus, dass die Einflussgrößen nicht zu stark zusammenhängen. Wir prüfen das auf drei Wegen – wie im Buch:

1. **Pearson-Korrelation** (linearer Zusammenhang),
2. **normalisierte Mutual Information (NMI)**, 0 = keine gemeinsame Information, 1 = vollständige Abhängigkeit; numerische Variablen werden nach der Freedman-Diaconis-Regel in Klassen eingeteilt,
3. **Paarplots** zur Sichtprüfung.

*ES: Si dos variables se mueven juntas (p. ej. reservas y aeropuerto), el modelo puede repartir mal el efecto entre ellas y los coeficientes dejan de leerse limpiamente.*
""")

code(r"""
corr = X.corr(method='pearson')
pairs = [(a, b, corr.loc[a, b]) for i, a in enumerate(FEATURES) for b in FEATURES[i+1:]]
pd.DataFrame(pairs, columns=['Variable 1','Variable 2','Pearson']).sort_values('Pearson', key=abs, ascending=False).round(2).replace(-0.0, 0.0)
""")

code(r"""
def fd_bins(x):
    x = np.asarray(x, float); iqr = np.subtract(*np.percentile(x, [75, 25]))
    if iqr == 0: return 2
    width = 2 * iqr / len(x) ** (1/3)
    return max(2, int(np.ceil((x.max() - x.min()) / width)))

def discretize(s):
    return pd.cut(s, bins=fd_bins(s), labels=False) if s.nunique() > 2 else s

D = df[FEATURES + ['mieten']].apply(discretize)
cols = FEATURES + ['mieten']
nmi = pd.DataFrame([[normalized_mutual_info_score(D[a], D[b]) for b in cols] for a in cols], index=cols, columns=cols)
plt.figure(figsize=(6.5, 5))
sns.heatmap(nmi, annot=True, fmt='.2f', cmap='Blues', vmin=0, vmax=1)
plt.title('Normalisierte Mutual Information'); plt.tight_layout(); plt.show()
print('Klassen nach Freedman-Diaconis: buchungsstand =', fd_bins(df.buchungsstand), '| mieten =', fd_bins(df.mieten))
""")

code(r"""
g = sns.pairplot(df[cols + ['station']], hue='station', corner=True, height=1.7, plot_kws={'s': 35})
g.figure.suptitle('Paarplots', y=1.01); plt.show()
""")

md(r"""
**Befund:** Der einzige nennenswerte Zusammenhang besteht zwischen `buchungsstand` und `flughafen` (Pearson ≈ 0,56): Flughafenwochen haben im Schnitt mehr Buchungen. Die Paarplots zeigen überwiegend lineare Muster – Korrelationskoeffizienten sind hier ein brauchbares Maß. Bei nur 16 Zeilen ist die NMI grob (wenige Klassen) und eher nach oben verzerrt.

*ES: La correlación de 0,56 es moderada: hay que tenerla en cuenta al interpretar, pero no estropea el modelo.*
""")

md(r"""
## 3 · Modellvergleich

Das Buch nutzt einen Holdout (2/3 Training, 1/3 Test). Mit 16 Wochen wäre ein Testset von 5 Werten zu zufällig. Deshalb:

- **Kreuzvalidierung Leave-One-Out (LOOCV):** jede Woche wird einmal weggelassen und vorhergesagt,
- **zeitlicher Holdout:** Training bis KW 28, Prognose für KW 29–30,
- **Baseline:** Durchschnitt der jeweiligen Station.

Kennzahlen: RMSE, MAE und WAPE (Σ|Fehler| ÷ Σ Ist).

*ES: Evaluamos siempre con datos que el modelo no vio. Comparamos varios modelos y una baseline sencilla, como en la tabla 5.1 del libro.*
""")

code(r"""
models = {
    'Lineare Regression': LinearRegression(),
    'Ridge (α=1)':        make_pipeline(StandardScaler(), Ridge(alpha=1.0)),
    'Lasso (α=0,5)':      make_pipeline(StandardScaler(), Lasso(alpha=0.5, max_iter=50000)),
    'Entscheidungsbaum':  DecisionTreeRegressor(max_depth=3, random_state=RNG),
    'Random Forest':      RandomForestRegressor(n_estimators=500, min_samples_leaf=2, random_state=RNG),
    'SVM (RBF)':          make_pipeline(StandardScaler(), SVR(C=100, epsilon=1.0)),
}
def scores(y_true, y_pred):
    e = np.asarray(y_true) - np.asarray(y_pred)
    return {'RMSE': np.sqrt(np.mean(e**2)), 'MAE': np.mean(np.abs(e)), 'WAPE %': 100*np.abs(e).sum()/np.sum(y_true)}

loo = LeaveOneOut()
train, test = df.kw <= 28, df.kw >= 29
results, loo_preds = [], {}
for name, m in models.items():
    p = cross_val_predict(m, X, y, cv=loo); loo_preds[name] = p
    h = m.fit(X[train], y[train]).predict(X[test])
    results.append({'Modell': name, **{f'LOOCV {k}': v for k, v in scores(y, p).items()},
                    **{f'KW29–30 {k}': v for k, v in scores(y[test], h).items()}})
base = np.array([y[(df.station == df.station[i]) & (df.index != i)].mean() for i in df.index])
results.append({'Modell': 'Baseline (Ø Station)', **{f'LOOCV {k}': v for k, v in scores(y, base).items()}})
res = pd.DataFrame(results).set_index('Modell').sort_values('LOOCV RMSE')
res.round(2)
""")

md(r"""
**Befund:** Mit nur 16 Wochen und einem weitgehend linearen Zusammenhang gewinnen die **linearen Modelle** klar. Baum, Random Forest und SVM brauchen deutlich mehr Daten, um ihre Flexibilität auszuspielen – mit wenigen Beobachtungen lernen sie eher Rauschen. Alle Modelle schlagen die Baseline deutlich.

*ES: Al revés que en el libro (allí ganó la SVM con 728 días), aquí gana la regresión lineal: con pocos datos y relaciones lineales, el modelo simple es mejor y además interpretable.*
""")

md(r"""
## 4 · Interpretation des linearen Modells

### 4.1 Koeffizienten mit Standardfehler und 95-%-Konfidenzintervall
*ES: Cada coeficiente dice cuántos alquileres más se esperan si la variable sube una unidad, manteniendo las demás igual. El intervalo dice cuán seguro está el modelo.*
""")

code(r"""
ols = sm.OLS(y, sm.add_constant(X)).fit()
coef = pd.DataFrame({'Koeffizient': ols.params, 'Std.-Fehler': ols.bse, 't': ols.tvalues, 'p-Wert': ols.pvalues,
                     '95 % unten': ols.conf_int()[0], '95 % oben': ols.conf_int()[1]})
coef.round(3)
""")

code(r"""
print(f"Nachfrage = {ols.params['const']:.1f} + {ols.params['buchungsstand']:.3f}·Buchungsstand + "
      f"{ols.params['sommer']:.1f}·Sommer + {ols.params['event']:.1f}·Event + {ols.params['flughafen']:.1f}·Flughafen")
print(f"R² = {ols.rsquared:.3f} · adj. R² = {ols.rsquared_adj:.3f} · n = {int(ols.nobs)}")
""")

md(r"""
### 4.2 Weight Plot
Punkt = Koeffizient, Linie = 95-%-Intervall. Schneidet eine Linie die Null, ist der Effekt statistisch unsicher.

*ES: Ojo con las unidades: «verano» solo vale 0 o 1, las reservas van de 51 a 129. Por eso el peso de las reservas parece pequeño.*
""")

code(r"""
w = coef.drop('const')
fig, ax = plt.subplots(figsize=(7, 3))
ax.errorbar(w['Koeffizient'], w.index, xerr=[w['Koeffizient']-w['95 % unten'], w['95 % oben']-w['Koeffizient']], fmt='o', capsize=4)
ax.axvline(0, color='grey', lw=1); ax.set_xlabel('Mieten je Einheit der Variable'); ax.set_title('Weight Plot (95-%-Konfidenzintervall)')
plt.tight_layout(); plt.show()
""")

md(r"""
### 4.3 Effect Plot
Effekt je Woche = Koeffizient × tatsächlicher Wert. Das zeigt, **wie viel jede Variable in den Daten tatsächlich beiträgt** – und vor allem, **wie stark dieser Beitrag von Woche zu Woche schwankt** (Breite der Box).

*ES: Las reservas aportan más en nivel (de 25 a 64 alquileres) y su efecto varía en un rango de unos 39; verano y aeropuerto varían entre 0 y unos 20. Para comparar la importancia de forma justa hay que mirar la variación, no el nivel: lo hacemos en la sección 6 con coeficientes estandarizados.*
""")

code(r"""
effects = X * ols.params[FEATURES]
fig, ax = plt.subplots(figsize=(7, 3.2))
sns.boxplot(data=effects, orient='h', ax=ax, color='#c7d6ea')
sns.stripplot(data=effects, orient='h', ax=ax, color='#1d4e89', size=4)
ax.set_xlabel('Beitrag zur Prognose (Mieten)'); ax.set_title('Effect Plot'); plt.tight_layout(); plt.show()
effects.agg(['mean','min','max']).T.round(1)
""")

md(r"""
### 4.4 Einzelprognose für die Planungswoche
Hamburg Flughafen: 120 Buchungen, Sommer, Event. Hamburg City: 80 Buchungen, Sommer, kein Event.

*ES: Es la explicación individual que pide el negocio y la auditoría: de dónde sale el 130 y el 80.*
""")

code(r"""
plan = pd.DataFrame({'buchungsstand': [120, 80], 'sommer': [1, 1], 'event': [1, 0], 'flughafen': [1, 0]}, index=['Hamburg Flughafen','Hamburg City'])
contrib = plan * ols.params[FEATURES]; contrib.insert(0, 'Basis', ols.params['const'])
contrib['Prognose'] = contrib.sum(axis=1); contrib['gerundet'] = contrib['Prognose'].round().astype(int)
contrib.round(1)
""")

code(r"""
fig, axes = plt.subplots(1, 2, figsize=(10, 3.2), sharey=True)
for ax, (st, r) in zip(axes, contrib.iterrows()):
    parts = r[['Basis'] + FEATURES]; left = 0
    for k, v in parts.items():
        ax.barh(0, v, left=left, label=k); ax.text(left + v/2, 0, f'{v:.1f}' if v else '', ha='center', va='center', color='white', fontsize=9); left += v
    ax.set_title(f"{st}: {r['Prognose']:.1f}"); ax.set_yticks([]); ax.set_xlabel('Mieten')
axes[0].legend(ncol=5, bbox_to_anchor=(0, -0.45), loc='upper left', frameon=False)
plt.tight_layout(); plt.show()
""")

md(r"""
## 5 · Diagnose

### 5.1 Residuen (LOOCV)
Residuum = Ist − Prognose. Gute Modelle zeigen eine zufällige Wolke um null, ohne Muster.

*ES: Si los errores forman un patrón (p. ej. siempre positivos en verano), al modelo le falta algo.*
""")

code(r"""
p = loo_preds['Lineare Regression']; resid = y - p
fig, ax = plt.subplots(figsize=(7, 3.5))
for st, mk in [('Flughafen','o'), ('City','s')]:
    m = df.station == st; ax.scatter(p[m], resid[m], marker=mk, label=st)
ax.axhline(0, color='red', ls='--'); ax.set_xlabel('Prognose (LOOCV)'); ax.set_ylabel('Residuum'); ax.set_title('Residuen – lineare Regression'); ax.legend()
plt.tight_layout(); plt.show()
""")

md(r"""
### 5.2 Ist gegen Prognose (LOOCV)
Die rote Linie ist die perfekte Prognose.
""")

code(r"""
fig, ax = plt.subplots(figsize=(5, 5))
for name in ['Lineare Regression', 'Random Forest']:
    ax.scatter(y, loo_preds[name], label=name, alpha=.8)
lim = [y.min()-5, y.max()+5]; ax.plot(lim, lim, 'r--'); ax.set_xlim(lim); ax.set_ylim(lim)
ax.set_xlabel('Ist-Mieten'); ax.set_ylabel('Prognose (LOOCV)'); ax.set_title('Ist gegen Prognose'); ax.legend(); plt.tight_layout(); plt.show()
""")

md(r"""
## 6 · Regularisierung: lineare Regression, Ridge und Lasso

- **Ridge** schrumpft alle Koeffizienten etwas – hilfreich bei korrelierten Variablen.
- **Lasso** kann Koeffizienten auf null setzen – automatische Variablenauswahl.

Für den Vergleich werden die Variablen **standardisiert** (Mittelwert 0, Standardabweichung 1). Dann sind die Koeffizienten untereinander vergleichbar: Effekt je Standardabweichung.

*ES: Al estandarizar, los coeficientes ya se pueden comparar entre sí (a diferencia del weight plot). Ridge y Lasso muestran si el resultado es estable.*
""")

code(r"""
sc = StandardScaler().fit(X); Xs = sc.transform(X)
fits = {'Linear': LinearRegression().fit(Xs, y), 'Ridge': Ridge(alpha=1.0).fit(Xs, y), 'Lasso': Lasso(alpha=0.5, max_iter=50000).fit(Xs, y)}
coef_df = pd.DataFrame({k: m.coef_ for k, m in fits.items()}, index=FEATURES)
coef_df.plot(kind='bar', figsize=(8, 3.5), width=.8); plt.title('Standardisierte Koeffizienten: Linear, Ridge, Lasso')
plt.ylabel('Mieten je Standardabweichung'); plt.xticks(rotation=0); plt.tight_layout(); plt.show()
coef_df.round(2)
""")

code(r"""
plt.figure(figsize=(5.5, 3.5))
sns.heatmap(coef_df.abs(), annot=True, fmt='.1f', cmap='YlOrRd')
plt.title('Bedeutung der Variablen (|standardisierter Koeffizient|)'); plt.tight_layout(); plt.show()
""")

md(r"""
### 6.1 Lasso-Pfad
Von links (starke Regularisierung, alle Koeffizienten null) nach rechts (schwache Regularisierung, Werte der linearen Regression). Variablen, die **früh** ungleich null werden, sind am wichtigsten.

*ES: Aeropuerto, reservas y verano entran casi a la vez (son similarmente importantes); evento entra mucho más tarde (es el menos importante y el más incierto).*
""")

code(r"""
alphas, paths, _ = lasso_path(Xs, y - y.mean(), alphas=np.logspace(-3, 1.5, 200))
plt.figure(figsize=(8, 3.8))
for cp, f in zip(paths, FEATURES): plt.plot(-np.log10(alphas), cp, label=f)
plt.axhline(0, color='grey', lw=.8); plt.xlabel('−log10(α)  →  schwächere Regularisierung'); plt.ylabel('Koeffizient (standardisiert)')
plt.title('Lasso-Pfad'); plt.legend(loc='center left', bbox_to_anchor=(1, .5)); plt.tight_layout(); plt.show()
entry = {f: -np.log10(alphas[np.argmax(np.abs(cp) > 1e-6)]) for cp, f in zip(paths, FEATURES)}
pd.Series(entry, name='Eintritt bei −log10(α)').sort_values().round(2)
""")

md(r"""
### 6.2 Zum Vergleich: Permutation Importance des Random Forest
Wie stark steigt der Fehler, wenn man eine Variable zufällig vertauscht? Modellunabhängig – funktioniert auch für Black-Box-Modelle. Achtung: Sie erklärt den Random Forest, also ein schwächeres Modell, und kann deshalb eine andere Rangfolge zeigen.
""")

code(r"""
from sklearn.inspection import permutation_importance
rf = models['Random Forest'].fit(X, y)
pi = permutation_importance(rf, X, y, n_repeats=50, random_state=RNG, scoring='neg_mean_absolute_error')
pd.Series(pi.importances_mean, index=FEATURES, name='Anstieg MAE').sort_values(ascending=False).round(2)
""")

md(r"""
## 7 · Fazit

1. **Modellwahl:** Bei wenigen Daten und linearem Zusammenhang ist die lineare Regression das beste Modell – genauer *und* interpretierbar. Komplexere Modelle lohnen sich erst mit mehr Daten und nur, wenn sie in der Validierung messbar besser sind.
2. **Realistischer Fehler:** Der Fehler auf neuen Wochen (LOOCV) ist größer als auf den Trainingsdaten – diese Zahl wird berichtet, nicht die optimistische.
3. **Wichtigste Treiber:** Sommer, Flughafen und Buchungsstand sind etwa gleich wichtig (standardisierte Koeffizienten ≈ 9–10, Lasso-Eintritt fast gleichzeitig); Buchungsstand hat den größten absoluten Beitrag und die größte Spannweite im Effect Plot. Event ist am wenigsten wichtig und am unsichersten (nur 4 Event-Wochen). Die Rangfolge hängt von der Methode ab – deshalb mehrere Methoden vergleichen.
4. **Grenzen:** 16 Wochen, synthetische Daten, Korrelation Buchungsstand–Flughafen 0,56, keine Wechselwirkungen (z. B. Sommer × Flughafen), keine Autokorrelation berücksichtigt; Korrelation ist keine Kausalität.
5. **Nächste Schritte mit echten Daten:** rollierendes Backtesting je Station und Klasse, Wechselwirkungen testen, Prognosefehler in Sicherheitsreserve und Szenarien übersetzen.

*ES: Las cinco conclusiones son las que conviene decir en la entrevista: modelo simple primero, error realista, qué variables importan, límites y siguiente paso.*
""")

nb['cells'] = C
nb['metadata'] = {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}, 'language_info': {'name': 'python'}}
nbf.write(nb, 'Nachfrageprognose_Interpretierbarkeit.ipynb')
