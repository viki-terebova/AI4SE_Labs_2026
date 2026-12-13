# dragon-rider-web/src/main/java/org/dragonrider/web

**Purpose:** Dedicated servlet to put DRAGONRIDER in session

Module: `dragon-rider-web` | Source set: `main` | Java package: `org.dragonrider.web`

## Key Java files

- `DragonRiderDispatcherServlet.java` - class extends `DragonRiderServlet` - Unique Servlet to manage FlipPoints and security
- `DragonRiderServlet.java` - class extends `HttpServlet` - Servlet initialisation to put DRAGONRIDER in HTTP Session.

Tests for this package: `../../../../../test/java/org/dragonrider/web`.

## Subfolders

- [`bean/`](bean/agents.md) - Package `org.dragonrider.web.bean`: 3 Java types (HomeBean, Interval, WebConstants).
- [`console/`](console/agents.md) - Package `org.dragonrider.web.console`: 2 Java types (CustomMessageResolver, ImageProvider).
- [`controller/`](controller/agents.md) - Package `org.dragonrider.web.controller`: 13 Java types (AbstractController, AdminConsoleController, AuditController, FeatureUsageController, ...).
- [`embedded/`](embedded/agents.md) - Provides servlet and tags to work with Features
- [`taglib/`](taglib/agents.md) - Collection of tags to check feature
- [`thymeleaf/`](thymeleaf/agents.md) - Package `org.dragonrider.web.thymeleaf`: 4 Java types (CustomMessageResolver, DRAGONRIDERDialect, DragonRiderDisableAttrProcessor...
- [`utils/`](utils/agents.md) - Package `org.dragonrider.web.utils`: 2 Java types (FileUtils, WebUtils).
