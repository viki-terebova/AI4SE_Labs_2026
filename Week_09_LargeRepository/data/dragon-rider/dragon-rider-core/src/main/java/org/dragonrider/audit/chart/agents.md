# dragon-rider-core/src/main/java/org/dragonrider/audit/chart

**Purpose:** Provides a set of beans to display feature toggle metrics graphically (bar, pie, serie...)

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.audit.chart`

## Key Java files

- `AbstractChart.java` - abstract class implements `Serializable` - SuperClass to produce some graphics.
- `BarChart.java` - class extends `AbstractChart` - Bean representing a histogram graph.
- `PieChart.java` - class extends `AbstractChart`; implements `Serializable` - Bean representing a pie chart.
- `Serie.java` - class implements `Serializable` - Chart item.
- `TimeSeriesChart.java` - class extends `AbstractChart` - Information for timeSerie.
