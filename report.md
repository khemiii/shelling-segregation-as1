# Eine agentenbasierte Simulation des Schelling Modells

## Abstract
Segregation in Wohngebieten entsteht häufig auch dann, wenn Individuen keine starke Präferenz für eine vollständige Trennung verschiedener Gruppen besitzen. Dieses Phänomen wurde erstmals durch das Schelling-Modell untersucht. Ziel dieses Projekts ist die Analyse der Forschungsfrage: Wie beeinflussen unterschiedliche Toleranzschwellen der roten und blauen Bewohner die Entstehung von Segregation im Schelling-Modell?
Hierfür wurde ein agentenbasiertes Modell auf einem zweidimensionalen Gitter implementiert. Die Bewohner gehören entweder zur roten oder blauen Gruppe und bewerten ihre Nachbarschaft anhand individueller Toleranzschwellen. Unzufriedene Agenten ziehen zufällig in freie Zellen um. Zur Quantifizierung der Segregation wurde ein Segregationsindex verwendet, der den durchschnittlichen Anteil gleichartiger Nachbarn misst.
Die Simulationen zeigen, dass höhere Toleranzschwellen zu stärkeren Segregationseffekten führen. Besonders interessant ist, dass bereits moderate Unterschiede zwischen den Gruppen ausreichen, um deutliche räumliche Cluster entstehen zu lassen. Gleichzeitig weist das Modell Einschränkungen auf, da reale Wohnentscheidungen von zusätzlichen sozialen und ökonomischen Faktoren, wie beispielsweise Immobilienpreisen, Infrastruktur oder sozialen Beziehungen beeinflusst werden.
 
## Introduction
Räumliche Segregation beschreibt die Trennung verschiedener Bevölkerungsgruppen innerhalb einer Stadt oder Region. Obwohl häufig angenommen wird, dass starke Vorurteile für die Entstehung von Segregation notwendig sind, zeigte der Ökonom Thomas Schelling bereits in den 1970er-Jahren, dass selbst geringe Präferenzen für ähnliche Nachbarn zu stark segregierten Wohnmustern führen können.
Das Schelling-Modell zählt zu den bekanntesten agentenbasierten Modellen der Sozialwissenschaften. Es demonstriert, wie individuelles Verhalten zu kollektiven Mustern führen kann, ohne dass diese von den einzelnen Akteuren beabsichtigt werden.
In diesem Projekt wird untersucht, wie sich unterschiedliche Toleranzschwellen zweier Gruppen auf die resultierende Segregation auswirken. Während frühere Versionen des Modells häufig identische Schwellenwerte für alle Agenten verwenden, erlaubt unsere Implementierung unterschiedliche Anforderungen für rote und blaue Bewohner.

## Forschungsfrage
Wie beeinflussen unterschiedliche Toleranzschwellen der roten und blauen Bewohner die Entstehung von Segregation im Schelling-Modell?
Ziel ist es zu analysieren, ob Gruppen mit höheren Anforderungen an ähnliche Nachbarn stärkere Segregationsmuster erzeugen und wie sich dies auf das Gesamtsystem auswirkt.

## Method
### Modellbeschreibung
Das Modell basiert auf einem quadratischen Gitter mit einer Größe von 30 × 30 Zellen. Die Population setzt sich aus zwei diskreten Agententypen zusammen, die im Modell als "rot" und "blau" kodiert sind. Jede Zelle kann einen von drei Zuständen besitzen: 0 (leere Zelle), 1 (Roter Bewohner), 2 (Blauer Bewohner). Zu Beginn werden die Zellen zufällig verteilt. 15% der Zellen bleiben leer, während die restlichen Plätze gleichmäßig auf rote und blaue Bewohner aufgeteilt werden. Jeder Bewohner betrachtet die acht umliegenden Nachbarzellen (Moore-Nachbarschaft). Zur Bewertung des Ergebnisses wird der durchschnittliche Anteil gleichartiger Nachbarn aller Agenten berechnet. Ein hoher Wert bedeutet starke räumliche Trennung der Gruppen.
Jeder Simulationsschritt umfasst drei sequenzielle Phasen:

#### Zufriedenheitsprüfung
Für die Bewertung der Wohnsituation wurde die sogenannte Moore-Nachbarschaft verwendet. Dabei werden die bis zu acht unmittelbar angrenzenden Zellen berücksichtigt. Diese Wahl entspricht dem ursprünglichen Schelling-Modell und ermöglicht eine einfache Definition lokaler sozialer Interaktionen. Leere Zellen werden bei der Berechnung der Zufriedenheit nicht berücksichtigt. Ausschlaggebend sind ausschließlich tatsächlich vorhandene Nachbarn. Dadurch wird vermieden, dass Agenten aufgrund vieler leerer Plätze automatisch als unzufrieden eingestuft werden. Ein Agent gilt als zufrieden, wenn der Anteil gleichartiger Nachbarn mindestens seinem gruppenspezifischen Schwellenwert entspricht. Für rote Agenten wird dabei threshold_red und für blaue Agenten threshold_blue verwendet. Besitzt ein Agent keine Nachbarn, wird er als zufrieden eingestuft.

#### Erfassung unzufriedener Agenten
Alle Agenten, die ihre jeweilige Toleranzschwelle nicht erreichen, werden als unzufrieden markiert. Gleichzeitig werden alle freien Gitterzellen erfasst, die als mögliche neue Wohnorte dienen können.

#### Umsiedlung
Die Reihenfolge der unzufriedenen Agenten sowie der freien Zellen wird zufällig gemischt. Anschließend werden unzufriedene Agenten auf zufällig ausgewählte freie Positionen verschoben. Dabei kann jeder Agent höchstens einmal pro Simulationsrunde umziehen. Dieser Ablauf wird wiederholt, bis entweder keine unzufriedenen Agenten mehr existieren beziehungsweise keine weiteren Umzüge möglich sind oder die maximale Anzahl von 20 Simulationsrunden erreicht wurde.

### Technische Umsetzung
Zur technischen Umsetzung wurde die Programmiersprache Python gewählt. Die verwendeten Parameter sind zusammengefasst in der Tabelle (Tabelle 1: Parameter) zu finden, welche im 
Sie umfangen ein quadratisches Gitter mit einer Größe von 30×30 Zellen. Jede Zelle repräsentiert einen potenziellen Wohnort. Diese Struktur orientiert sich am klassischen Schelling-Modell und ermöglicht eine einfache Darstellung räumlicher Nachbarschaftsbeziehungen. Die Größe von 30 × 30 Zellen bietet einen Kompromiss zwischen Rechenaufwand und Beobachtbarkeit von Mustern. Kleinere Gitter würden stärkeren Zufallsschwankungen unterliegen, während deutlich größere Gitter für die Fragestellung keinen wesentlichen zusätzlichen Erkenntnisgewinn liefern würden. 
Die Simulation verwendet einen Leerstandsanteil von 15 %. Freie Zellen sind notwendig, damit Agenten überhaupt umziehen können. Ohne Leerstand wären keine Bewegungen möglich und das System könnte sich nicht verändern.
Die maximale Anzahl von 20 Simulationsrunden wurde gewählt, um die Laufzeit zu begrenzen und gleichzeitig genügend Möglichkeiten zur Anpassung der Wohnverteilung zu schaffen. In vielen Testläufen stabilisiert sich das System bereits vor Erreichen dieses Grenzwerts.
Die Toleranzschwellen werden als zentrale Untersuchungsgröße variiert. Für die Experimente wurden unterschiedliche Kombinationen von Werten zwischen 0,3 und 0,7 betrachtet. Dieser Bereich umfasst sowohl relativ tolerante Agenten als auch Agenten mit deutlich höheren Anforderungen an die Zusammensetzung ihrer Nachbarschaft.

Für die Datenanalyse und Visualisierung wurden folgende Bibliotheken herangezogen:
#### NumPy
NumPy dient zur Verwaltung des Simulationsgitters. Das gesamte Wohngebiet wird als zweidimensionales Array gespeichert, wobei jede Zelle entweder leer ist oder von einem roten beziehungsweise blauen Agenten belegt wird. Durch die Verwendung von NumPy lassen sich Gitterstrukturen effizient speichern und verarbeiten, was insbesondere bei der wiederholten Überprüfung von Nachbarschaften und Agentenbewegungen wichtig ist.

#### Matplotlib
Matplotlib wird zur grafischen Darstellung der Simulation eingesetzt. Mithilfe einer benutzerdefinierten Farbskala werden leere Zellen weiß, rote Agenten rot und blaue Agenten blau dargestellt. Dadurch lassen sich Veränderungen der räumlichen Verteilung sowie die Entstehung von Clustern zwischen Anfangs- und Endzustand visuell nachvollziehen.

#### Weiteres
Zusätzlich wird die Funktion numpy.random.seed(42) verwendet, um die Zufallsprozesse der Simulation reproduzierbar zu machen. Dadurch können identische Ergebnisse bei wiederholter Ausführung des Programms erzeugt werden, was die Nachvollziehbarkeit der Experimente verbessert.

### Einschränkungen des Modells
Das Modell konzentriert sich ausschließlich auf den Einfluss unterschiedlicher Toleranzschwellen und abstrahiert daher stark von realen Wohnungs- und Migrationsentscheidungen. Mehrere Faktoren, die in der Realität die Wahl eines Wohnortes beeinflussen, werden bewusst nicht berücksichtigt. So besitzen alle Agenten dieselben Umzugsmöglichkeiten, während Wohnkosten, Einkommen und Umzugskosten keine Rolle spielen. Ebenso werden weitere relevante Einflussgrößen wie Arbeitsplatznähe, soziale Netzwerke oder individuelle Präferenzen innerhalb der einzelnen Gruppen nicht modelliert. Darüber hinaus existieren im Modell lediglich zwei Bevölkerungsgruppen, und die Bewertung der Wohnsituation basiert ausschließlich auf der unmittelbaren lokalen Nachbarschaft. Diese Vereinfachungen wurden bewusst gewählt, um den Einfluss der Toleranzschwellen möglichst isoliert untersuchen zu können und die Dynamik des Schelling-Modells übersichtlich darzustellen. Gleichzeitig schränken sie jedoch die Übertragbarkeit der Ergebnisse auf reale Städte und Gesellschaften ein, da dort zahlreiche zusätzliche soziale, wirtschaftliche und räumliche Faktoren das Wohnverhalten beeinflussen.

### Codebeispiel
Die folgenden Codeausschnitte zeigen die wichtigsten Bestandteile des Modells. Sie veranschaulichen die zentrale Entscheidungsregel der Agenten, den Mechanismus der Migration sowie die Berechnung des Segregationsindex, der zur Auswertung der Simulationsergebnisse verwendet wird.

#### Codebeispiel 1: Berechnung des Segregationsindex
Dieses Codebeispiel zeigt, wie die zentrale Messgröße des Modells berechnet wird. Für jeden Agenten wird der Anteil gleichartiger Nachbarn bestimmt. Anschließend werden diese Werte in einer Liste gespeichert und am Ende gemittelt. Der daraus entstehende Segregationsindex gibt an, wie stark Agenten im Durchschnitt von Nachbarn der eigenen Gruppe umgeben sind. Ein niedriger Wert deutet auf eine stärker gemischte Verteilung hin, während ein hoher Wert auf stärkere Segregation und Clusterbildung verweist. Die Modellannahme besteht darin, dass Segregation über lokale Ähnlichkeit in der Nachbarschaft messbar ist (Abbildung 1).

#### Codebeispiel 2: Migration unzufriedener Agenten
Dieses Codebeispiel beschreibt die Bewegungsregel der Simulation. Zunächst werden die unzufriedenen Agenten und die freien Zellen zufällig gemischt. Danach ziehen unzufriedene Agenten auf freie Positionen um. Die Anzahl der tatsächlichen Umzüge ist durch die kleinere der beiden Listen begrenzt: Wenn es weniger freie Plätze als unzufriedene Agenten gibt, können nicht alle Agenten umziehen. Die Modellannahme besteht darin, dass unzufriedene Bewohner nicht strategisch den besten Wohnort auswählen, sondern zufällig einen verfügbaren freien Platz beziehen. Dadurch bleibt das Modell einfach und konzentriert sich auf den Effekt der Toleranzschwellen (Abbildung 2).

#### Codebeispiel 3: Zufriedenheitsregel der Agenten
Dieses Codebeispiel zeigt die zentrale Entscheidungsregel des Modells. Für jeden Agenten wird geprüft, wie hoch der Anteil gleichartiger Nachbarn in seiner direkten Umgebung ist. Leere Zellen werden dabei nicht berücksichtigt, da nur tatsächlich vorhandene Nachbarn für die Zufriedenheit relevant sind. Rote Agenten verwenden den Schwellenwert threshold_red, blaue Agenten den Schwellenwert threshold_blue. Dadurch wird die wichtigste Erweiterung des Modells umgesetzt: Beide Gruppen können unterschiedliche Toleranzschwellen besitzen. Die Modellannahme dahinter ist, dass Agenten nicht eine vollständig homogene Umgebung benötigen, sondern nur einen bestimmten Mindestanteil ähnlicher Nachbarn (Abbildung 3).

## Results
Zu Beginn jeder Simulation waren die roten und blauen Agenten zufällig auf dem 30 × 30 Gitter verteilt. Der anfängliche Segregationsindex betrug in allen Experimenten 0,497. Damit waren die beiden Gruppen zunächst weitgehend durchmischt und es waren keine größeren Cluster erkennbar.
Um die Forschungsfrage zu untersuchen, wurden fünf verschiedene Kombinationen von Toleranzschwellen getestet. Dabei wurde analysiert, wie sich die räumliche Verteilung der Agenten sowie der Segregationsindex im Verlauf der Simulation verändern.

### Niedrige Toleranzschwellen (0,2 / 0,2)
Bei niedrigen Toleranzschwellen von 0,2 für beide Gruppen kam es nur zu wenigen Umzügen. Die Agenten akzeptierten bereits einen relativ geringen Anteil gleichartiger Nachbarn und waren deshalb häufig zufrieden. Der Segregationsindex stieg lediglich von 0,497 auf 0,571 an, was einer Veränderung von 0,074 entspricht. Auch in der Visualisierung sind nur kleine Cluster erkennbar, während große Teile des Gitters weiterhin durchmischt bleiben (Abbildung 4).

### Mittlere Toleranzschwellen (0,5 / 0,5)
Die deutlichsten Segregationseffekte traten bei Toleranzwerten von 0,5 für beide Gruppen auf. In diesem Szenario stieg der Segregationsindex von 0,497 auf 0,870 an. Dies entspricht einer Zunahme von 0,373 und stellt den höchsten Wert aller untersuchten Konfigurationen dar. Gleichzeitig benötigte die Simulation 14 Runden bis zur Stabilisierung des Systems. In der Endverteilung sind große zusammenhängende Cluster roter und blauer Agenten sichtbar, während gemischte Bereiche deutlich seltener auftreten (Abbildung 5). 

### Hohe Toleranzschwellen (0,8 / 0,8)
Überraschenderweise führte eine weitere Erhöhung der Toleranzschwellen auf 0,8 nicht zu einer stärkeren Segregation. Der Segregationsindex stieg lediglich auf 0,581 und lag damit deutlich unter dem Wert des 0,5-Szenarios. Obwohl die Agenten wesentlich höhere Anforderungen an ihre Nachbarschaft stellten, konnte durch die begrenzte Anzahl freier Zellen keine vollständig segregierte Struktur entstehen. Viele Agenten blieben trotz mehrfacher Umzüge in gemischten Nachbarschaften zurück (Abbildung 6).

### Unterschiedliche Toleranzschwellen
Zusätzlich wurden zwei asymmetrische Szenarien untersucht. Im ersten Fall besaßen die roten Agenten eine niedrige Toleranzschwelle von 0,2 und die blauen Agenten eine hohe Schwelle von 0,8 (Abbildung 7). Im zweiten Fall wurden die Werte vertauscht (Abbildung 8).
Bei der Kombination 0,2 / 0,8 stieg der Segregationsindex auf 0,605, während bei der Kombination 0,8 / 0,2 ein Wert von 0,610 erreicht wurde. Die Unterschiede zwischen beiden Szenarien sind gering. Dies deutet darauf hin, dass in diesem Modell vor allem die Existenz unterschiedlicher Präferenzen relevant ist, während die Zuordnung der höheren Toleranzschwelle zu einer bestimmten Gruppe nur einen begrenzten Einfluss auf das Gesamtergebnis besitzt.
Die Visualisierungen zeigen zwar die Bildung kleinerer Cluster, jedoch keine so ausgeprägte räumliche Trennung wie im Szenario mit identischen Schwellenwerten von 0,5.

## Discussion, Conclusion and Limitations
Ziel dieser Arbeit war die Untersuchung der Forschungsfrage, wie unterschiedliche Toleranzschwellen der roten und blauen Bewohner die Entstehung von Segregation im Schelling-Modell beeinflussen. Die Ergebnisse zeigen, dass die gewählten Schwellenwerte einen deutlichen Einfluss auf die räumliche Verteilung der Agenten haben. Bereits aus einer zufälligen Anfangsverteilung entstanden durch die Umzüge der Agenten erkennbare Cluster gleichartiger Bewohner.
Die Simulationen verdeutlichen jedoch auch, dass der Zusammenhang zwischen Toleranzschwelle und Segregation nicht vollständig linear ist. Während bei mittleren Toleranzwerten von 0,5 für beide Gruppen die stärkste Segregation beobachtet wurde und der Segregationsindex auf 0,870 anstieg, führte eine weitere Erhöhung der Schwellenwerte auf 0,8 nicht zu einer zusätzlichen Verstärkung der Segregation. Stattdessen fiel der Segregationsindex deutlich geringer aus. Dies deutet darauf hin, dass sehr hohe Anforderungen an die Nachbarschaft nicht zwangsläufig zu stärkerer räumlicher Trennung führen. Eine mögliche Erklärung ist, dass aufgrund der begrenzten Anzahl freier Zellen und der zufälligen Umzugsregel viele Agenten keine Position finden, die ihren Anforderungen vollständig entspricht. Dadurch bleibt ein Teil der Bevölkerung in gemischten Nachbarschaften bestehen.
Die beiden asymmetrischen Szenarien mit unterschiedlichen Toleranzschwellen der Gruppen (0,2 / 0,8 und 0,8 / 0,2) führten zu ähnlichen Ergebnissen. Dies spricht dafür, dass in diesem Modell die Höhe der Toleranzschwellen insgesamt wichtiger ist als die Frage, welche Gruppe den höheren Wert besitzt. Unterschiede zwischen den Gruppen beeinflussen zwar die Dynamik der Umzüge, erzeugen jedoch keine grundlegend anderen räumlichen Muster.
Insgesamt bestätigt das Modell die zentrale Erkenntnis des Schelling-Modells: Bereits individuelle Präferenzen bezüglich der Zusammensetzung der Nachbarschaft können zu einer sichtbaren Segregation auf gesellschaftlicher Ebene führen, obwohl kein Agent aktiv eine vollständige Trennung der Gruppen anstrebt. Die entstehenden Muster sind somit ein Beispiel für emergentes Verhalten, bei dem einfache lokale Entscheidungen komplexe globale Strukturen hervorbringen.
Trotz dieser Erkenntnisse besitzt das Modell, wie in Punkt 2.3 schon besprochen, mehrere Einschränkungen. Es handelt sich um eine starke Vereinfachung realer Wohnungs- und Migrationsentscheidungen. Wohnkosten, Einkommen, Arbeitsplatznähe, soziale Netzwerke oder kulturelle Faktoren werden nicht berücksichtigt. Zudem existieren lediglich zwei Bevölkerungsgruppen, und alle Agenten innerhalb einer Gruppe besitzen dieselben Eigenschaften und dieselbe Toleranzschwelle. Auch die Umzüge erfolgen zufällig und nicht auf Basis einer gezielten Suche nach einem besseren Wohnort. Darüber hinaus wird die Nachbarschaft ausschließlich durch die unmittelbar angrenzenden Zellen definiert, während reale soziale Umfelder deutlich komplexer sind.
Die Ergebnisse sollten daher nicht als direkte Abbildung realer Städte verstanden werden. Dennoch zeigt das Modell anschaulich, wie bereits einfache individuelle Präferenzen zu einer deutlichen räumlichen Trennung von Gruppen führen können. Für zukünftige Erweiterungen könnten zusätzliche Faktoren wie unterschiedliche Einkommensgruppen, Umzugskosten, mehrere Bevölkerungsgruppen oder strategische Wohnortentscheidungen integriert werden, um die Realität genauer abzubilden.

## References
Schelling, T. C. (1971). Dynamic Models of Segregation. Journal of Mathematical Sociology, 1(2), 143–186.
Wilensky, U. (1997). NetLogo Segregation Model. Center for Connected Learning and Computer-Based Modeling, Northwestern University.
Gilbert, N., & Troitzsch, K. (2005). Simulation for the Social Scientist. Open University Press.

## Appendix A: ODD

# 1. Purpose and Patterns
The purpose of this model is to explore how individual neighborhood preferences can lead to the emergence of large-scale segregation patterns. More specifically, the model investigates under what conditions simple local decision rules—based on an agent’s satisfaction with the composition of its surrounding neighbors—result in clustered spatial distributions of different groups.
The model follows the classical idea introduced by Schelling, demonstrating that even relatively low tolerance thresholds can generate highly segregated structures. The main pattern of interest is the emergence of homogeneous clusters of red and blue agents over time. A secondary pattern is the reduction of agent mobility as the system approaches equilibrium, meaning fewer and fewer agents are dissatisfied and therefore move.

# 2. Entities, State Variables and scales
The model consists of two types of entities: agents and grid cells.
The environment is represented as a square grid of 30 × 30 cells. Each grid cell can be in one of three possible states:
#	0 = empty
#	1 = occupied by a red agent
#	2 = occupied by a blue agent
Grid cells themselves do not have dynamic properties apart from their occupancy state.
Agents are characterized by:
#	their location (x,y coordinates in the grid),
#	their group identity (red or blue),
#	their individual satisfaction status.
The spatial scale is discrete, with each cell representing one spatial unit. The temporal scale is also discrete: one time step corresponds to one simulation round in which all dissatisfied agents may relocate.
The model runs for a maximum of 20 rounds or until no agent changes position.

# 3. Process Overview & Scheduling
The model follows a repeated sequence of evaluation and relocation.
At initialization, agents and empty cells are distributed randomly across the grid according to predefined probabilities. In each simulation round, every occupied cell is evaluated to determine whether the agent is satisfied with its neighborhood composition.
First, all dissatisfied agents are identified. At the same time, all empty cells are recorded. If dissatisfied agents exist, they are relocated to randomly selected empty cells. The order of movement is randomized in each round to avoid systematic biases.
After all relocations are completed, the next round begins. The simulation stops if either:
no dissatisfied agents remain, or the maximum number of rounds has been reached.

# 4. Design Concepts
The basic principle represented in this model is the emergence of macro-level segregation from micro-level preferences. Agents act according to a simple local rule: they evaluate the similarity of their immediate neighbors and decide whether to stay or move.
Emergence is the central concept of the model. No global segregation rule exists, yet clustered spatial patterns emerge through repeated local decisions.
Adaptation occurs when agents respond to their social environment by relocating if their satisfaction threshold is not met.
Sensing is limited to the immediate neighborhood (Moore neighborhood of eight surrounding cells). Agents do not possess information about distant locations.
Interaction occurs indirectly through neighborhood composition. Agents influence each other only by occupying nearby cells.
Stochasticity is included in two ways:
the initial random distribution of agents and empty cells or the random selection of relocation targets.
There is no learning, as agents do not change their thresholds over time.
There are no collectives, because agents act independently.
For observation, the model uses graphical visualization of the grid at the beginning and end of the simulation, allowing the spatial clustering process to be observed.

# 5. Initialization
At the beginning of the simulation, the random seed is fixed at 42 to ensure reproducibility.
The grid is initialized randomly based on the following probabilities:
#	15% empty cells
#	42.5% red agents
#	42.5% blue agents
This creates a mixed initial configuration without pre-existing clustering.
The thresholds are initialized according to the threshold values under investigation (red / blue) :
#	0.2 / 0.2
#	0.5 / 0.5
#	0.8 / 0.8
#	0.2 / 0.8
#	0.8 / 0.2

# 6. Input Data 
The environment is assumed to be constant, so the model has no input data.

# 7. Submodels
The neighbourhood submodel determines the relevant social environment of an agent. For each agent, the eight surrounding cells are checked (Moore neighborhood). Empty cells are excluded from the evaluation.
Satisfaction Submodel: An agent calculates the proportion of similar neighbors:
ratio = \frac{\text{number of same-type neighbors}}{\text{number of occupied neighbors}}
If the proportion is greater than or equal to the agent’s threshold, the agent remains satisfied. Otherwise, it becomes dissatisfied.
Red agents use a threshold of 0.3. Blue agents use a threshold of 0.5.
If an agent has no occupied neighbours, it is automatically considered satisfied.
Relocation Submodel: At each simulation round, all dissatisfied agents are collected. All empty cells are also identified.
Both lists are shuffled randomly. Each dissatisfied agent is then assigned to one available empty cell. The movement process is random and does not consider whether the new location improves satisfaction.
The number of movements in one round is limited by the smaller number of dissatisfied agents or empty cells.
The simulation ends when no dissatisfied agents remain, meaning all agents are satisfied, or when the predefined maximum of 20 rounds is reached.
