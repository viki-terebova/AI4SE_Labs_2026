# dragon-rider-web

**Purpose:** The web console to administrate features, properties and audit from a browser,
embeddable into any servlet application, plus a JSP taglib and a Thymeleaf dialect to show/hide
page fragments depending on feature state.

## Overview

- `org.dragonrider.web.DragonRiderDispatcherServlet` (extends `DragonRiderServlet`) - the console servlet; routes requests to controllers.
- `web/controller` - `AbstractController` + one controller per page (`HomeController`, `FeaturesController`, `PropertiesController`, `AuditController`, `FeatureUsageController`, `SettingsController`, `InfosController`, `OperationsController` (AJAX/JSON), `StaticResourceController`, `NotFoundController`).
- `web/embedded` - `HeraldServlet`, `ConsoleRenderer`: older lightweight single-page console rendered from `dragon-rider-template.html`.
- `web/taglib` - JSP tags `FeatureTagEnable`/`FeatureTagDisable`; `web/thymeleaf` - `DRAGONRIDERDialect` with enable/disable attribute processors.
- `web/console`, `web/bean`, `web/utils` - message resolver, image cache, view beans, helpers.

Resources (`src/main/resources`): `views/` (Thymeleaf templates per page), `static/` (css/js/fonts/img, mostly vendored Bootstrap/jQuery/jqplot), `dragon-rider-messages*.properties` (i18n: en/fr/de/es/ja/pt_BR), embedded css/js/html, `META-INF/tags/dragon-rider.tld` (taglib descriptor), `jetty.xml`, sample `dragon-rider.xml`.
Depends only on `dragon-rider-core` (servlet API is `provided`). Only 1 test class.
Run: `mvn -pl dragon-rider-web -am test`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-core`](../dragon-rider-core/agents.md) (compile)

External libraries: `commons-io:commons-io`, `commons-fileupload:commons-fileupload`, `javax.servlet:servlet-api` (provided), `javax.servlet.jsp:jsp-api` (provided), `javax.servlet:jstl`, `javax.activation:activation`, `javax.xml.bind:jaxb-api`, `org.apache.taglibs:taglibs-standard-impl`, `org.thymeleaf:thymeleaf`, `junit:junit` (test), `org.mockito:mockito-core` (test), `org.springframework:spring-test` (test), `javax.servlet:javax.servlet-api` (test), `org.slf4j:jcl-over-slf4j`

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-web`.

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
