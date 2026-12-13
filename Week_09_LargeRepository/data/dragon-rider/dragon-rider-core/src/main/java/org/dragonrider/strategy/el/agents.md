# dragon-rider-core/src/main/java/org/dragonrider/strategy/el

**Purpose:** Provides a flipping strategy with a expression language analyzer (Boole Algebra).

Module: `dragon-rider-core` | Source set: `main` | Java package: `org.dragonrider.strategy.el`

## Key Java files

- `ExpressionFlipStrategy.java` - class extends `RevolvingDoctrine`; implements `Serializable` - Allow to parse target expression.
- `ExpressionNode.java` - class - Storage of an node in expression tree.
- `ExpressionParser.java` - class - Syntax Parser for expression as ( (sampleA|sampleB) & (C|D|!B) & !(A|D) ) | ( (A&B&C)|(C&D)|(A|B&D) ) to be converted as : +------------ OR...
- `ExpressionOperator.java` - enum - Enumeration to list operator handles by engine ExpressionParser.
