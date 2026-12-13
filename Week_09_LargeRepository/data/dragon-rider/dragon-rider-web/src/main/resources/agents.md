# dragon-rider-web/src/main/resources

**Purpose:** Runtime resources packaged into the `dragon-rider-web` jar.

Module: `dragon-rider-web`

## Resources and config files

- `dragon-rider-embedded.css` - Project stylesheet.
- `dragon-rider-embedded.js` - Project JavaScript.
- `dragon-rider-messages.properties` - Properties file with 114 keys (e.g. `navbar.title`, `navbar.main.home`, `navbar.main.features`).
- `dragon-rider-messages_de.properties` - Properties file with 93 keys (e.g. `navbar.title`, `navbar.main.home`, `navbar.main.features`).
- `dragon-rider-messages_en.properties` - Properties file with 114 keys (e.g. `navbar.title`, `navbar.main.home`, `navbar.main.features`).
- `dragon-rider-messages_es.properties` - Properties file with 114 keys (e.g. `navbar.title`, `navbar.main.home`, `navbar.main.features`).
- `dragon-rider-messages_fr.properties` - Properties file with 93 keys (e.g. `navbar.title`, `navbar.main.home`, `navbar.main.features`).
- `dragon-rider-messages_ja.properties` - Properties file with 112 keys (e.g. `navbar.title`, `navbar.main.home`, `navbar.main.features`).
- `dragon-rider-messages_pt_BR.properties` - Properties file with 114 keys (e.g. `navbar.title`, `navbar.main.home`, `navbar.main.features`).
- `dragon-rider-monitoring.html` - Thymeleaf HTML template (title: "dragon-rider").
- `dragon-rider-template.html` - Thymeleaf HTML template (title: "dragon-rider").
- `dragon-rider.xml` - DragonRider XML configuration (`<dragon-rider>` root): 14 features, 2 groups, 19 properties.
- `jetty.xml` - Jetty server XML configuration.

## Subfolders

- [`META-INF/`](META-INF/agents.md) - JAR metadata (manifest, Spring namespace handlers/schemas, Boot factories).
- [`static/`](static/agents.md) - Static web assets (CSS, JS, fonts, images) served by the web console.
- [`views/`](views/agents.md) - Thymeleaf HTML views (pages/fragments) of the web console.
