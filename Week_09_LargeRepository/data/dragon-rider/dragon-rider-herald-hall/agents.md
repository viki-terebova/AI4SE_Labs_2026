# dragon-rider-herald-hall

**Purpose:** Command-line interface (HERALDHALL = CLI/shell) to connect to a DragonRider
configuration and list/enable/disable features and properties from a terminal with ANSI colors.

## Overview

- `org.dragonrider.heraldhall.MainHeraldHall` - `main()` entry point (REPL loop).
- `DragonRiderHeraldHallProcessor` - parses and executes commands; `DragonRiderHeraldHallOptions` - commons-cli option definitions; `DragonRiderHeraldHallDisplay` - rendering.
- `ansi/` - ANSI terminal helpers (`AnsiTerminal`, color/attribute enums); `util/` - OS detection.

Test resources: `dragon-rider-herald-hall-config.xml` (environments config), `dragon-rider-herald-hall-features.xml`, `main.cmd` (Windows launcher).
Depends on `dragon-rider-rune-ward` (Spring wiring) and `dragon-rider-store-rune-coffer` (JCache stores).
See `README.md`: run with `mvn clean compile exec:java`, then e.g. `connect dev -u admin -p admin`.

## Module dependencies (from pom.xml)

Internal modules:
- [`dragon-rider-rune-ward`](../dragon-rider-rune-ward/agents.md) (compile)
- [`dragon-rider-store-rune-coffer`](../dragon-rider-store-rune-coffer/agents.md) (compile)

External libraries: `org.fusesource.jansi:jansi`, `org.slf4j:jcl-over-slf4j`, `ch.qos.logback:logback-classic`, `junit:junit` (test), `commons-cli:commons-cli`, `commons-lang:commons-lang`

## Resources and config files

- `pom.xml` - Maven POM for `dragon-rider-herald-hall`.

## Other files

- `README.md` - Readme / documentation - "Command line interface (HERALDHALL) for DRAGONRIDER".

## Subfolders

- [`src/`](src/agents.md) - Maven source root of the module (main code, tests, resources).
