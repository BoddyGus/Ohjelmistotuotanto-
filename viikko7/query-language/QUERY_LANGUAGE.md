# Player query language

The query parser turns a query string into a matcher that can be used to test
players. Queries support team and statistics comparisons combined with `and`
and `or`.

## Syntax

The supported expression structure is:

```text
query       := conjunction ("or" conjunction)*
conjunction := comparison ("and" comparison)*
comparison  := "team" "=" identifier
             | numeric_attribute (">=" | "<") integer
numeric_attribute := "goals" | "assists" | "points"
identifier  := Python-isalpha-or-underscore
               (Python-isalnum-or-underscore)*
integer     := one-or-more ASCII decimal digits (`0` through `9`)
```

Keywords and attribute names are lowercase and case-sensitive. Spaces, tabs,
and other whitespace may separate tokens and are ignored. Team values are
identifiers, so they may contain letters, digits, and underscores, but cannot
contain spaces or punctuation. The tokenizer uses Python's Unicode-aware
`isalpha` and `isalnum` character checks for identifiers. The words `and` and
`or` are reserved as operators and are lowercase case-sensitive, like attribute
names. Integer values are unsigned digit sequences accepted by Python's
`int()` conversion; negative values and signed forms are not supported, and
there is no parser-imposed upper bound.

Supported comparisons are:

| Attribute | Operators | Example |
| --- | --- | --- |
| `team` | `=` | `team = PHI` |
| `goals` | `>=`, `<` | `goals >= 10` |
| `assists` | `>=`, `<` | `assists < 6` |
| `points` | `>=`, `<` | `points >= 15` |

`>=` includes the boundary; `<` excludes it. Numeric equality (`=`) is not
supported, and `team` only supports `=`.

### Boolean combinations and precedence

`and` binds more tightly than `or`. Each run of `and` comparisons forms one
conjunction, and `or` combines those conjunctions. For example:

```text
team = PHI and assists >= 10 or team = EDM and points >= 50
```

means `(team = PHI and assists >= 10) or (team = EDM and points >= 50)`.
There is no parenthesized-expression or `not` syntax.

## Python API

Import `parse` from `query_parser` (with the project's `src` directory on
Python's import path):

```python
from query_parser import parse

matcher = parse("team = PHI and goals >= 5")
if matcher.test(player):
    print("The player matches")
```

`parse(source)` requires `source` to be a string and returns a built matcher
with a `.test(player)` method.

## Errors and offsets

Lexical, syntax, and query-validation failures raise `QueryParseError`, a
`ValueError` subclass. It exposes the 1-based character position as
`error.offset`, and its message includes `at offset N`. The offset is a
character position (not a byte position) and points at
the unexpected or missing token position; for missing input at the end, it is
one greater than the source length. For example, an empty query reports offset
1, and `team = PHI and` reports offset 15 (the end-of-input position).

Unexpected characters are lexical errors, while unsupported attributes,
operators, or malformed combinations are validation or syntax errors. For
example, `goals = 1` is rejected at the `=` operator, `unknown >= 1` at the
unknown attribute, and `goals >= -1` at the `-` character. Passing a non-string
to `parse` raises `TypeError` instead of `QueryParseError`.

## How parsing builds matchers

The parser tokenizes the source and parses `or` expressions from conjunctions,
which gives `and` its higher precedence. For each conjunction it chains the
existing public `QueryBuilder` methods: `plays_in`, `has_at_least`, and
`has_fewer_than`. Multiple conjunctions are composed with `one_of`; calling
`build()` produces the existing matcher objects. `And` requires every child
matcher to match, `Or` requires at least one, and the leaf matchers compare a
player's team or numeric attribute.

```mermaid
flowchart TD
    S["parse source"] --> T["Tokenize identifiers, integers, operators, and boolean tokens"]
    T --> P["Parse OR expression as one or more AND expressions"]
    P --> A["Parse each AND expression as comparisons"]
    A --> B["Chain QueryBuilder methods for each comparison"]
    B --> C{"Multiple OR branches?"}
    C -- no --> D["Return conjunction QueryBuilder"]
    C -- yes --> E["QueryBuilder.one_of for branch builders"]
    E --> F["Build Or from each branch builder"]
    D --> H["parse calls build on returned builder"]
    F --> H
    H --> G["Return And matcher; multiple branches contain Or"]
```

For a query with multiple `or` branches, the resulting matcher tree evaluates
each player as follows:

```mermaid
flowchart TD
    R["And: every child must match"] --> O["Or: any branch may match"]
    O --> A1["Branch And: every comparison must match"]
    O --> A2["Branch And: every comparison must match"]
    A1 --> L1["PlaysIn: player's team equals requested team"]
    A1 --> L2["HasAtLeast: numeric attribute meets minimum"]
    A2 --> L3["HasFewerThan: numeric attribute is below limit"]
```
