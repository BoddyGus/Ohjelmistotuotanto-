"""Parser for the small player query language."""

from dataclasses import dataclass

from query_builder import QueryBuilder


class QueryParseError(ValueError):
    """A lexical, syntax, or validation error with a 1-based source offset."""

    def __init__(self, message, offset):
        self.offset = offset
        super().__init__(f"{message} at offset {offset}")


@dataclass(frozen=True)
class _Token:
    kind: str
    value: str
    offset: int


def _tokenize(source):
    tokens = []
    index = 0

    while index < len(source):
        character = source[index]
        if character.isspace():
            index += 1
            continue

        offset = index + 1
        if character.isalpha() or character == "_":
            start = index
            index += 1
            while index < len(source) and (
                source[index].isalnum() or source[index] == "_"
            ):
                index += 1
            value = source[start:index]
            kind = value.upper() if value in ("and", "or") else "IDENTIFIER"
            tokens.append(_Token(kind, value, offset))
            continue

        if "0" <= character <= "9":
            start = index
            index += 1
            while index < len(source) and "0" <= source[index] <= "9":
                index += 1
            tokens.append(_Token("INTEGER", source[start:index], offset))
            continue

        if source.startswith(">=", index):
            tokens.append(_Token("GREATER_EQUAL", ">=", offset))
            index += 2
            continue

        single_character_tokens = {
            "=": "EQUALS",
            "<": "LESS_THAN",
        }
        if character in single_character_tokens:
            tokens.append(
                _Token(single_character_tokens[character], character, offset)
            )
            index += 1
            continue

        raise QueryParseError(f"Unexpected character {character!r}", offset)

    tokens.append(_Token("EOF", "", len(source) + 1))
    return tokens


class _Parser:
    _NUMERIC_ATTRIBUTES = {"goals", "assists", "points"}

    def __init__(self, source):
        self._tokens = _tokenize(source)
        self._index = 0

    def parse(self):
        if self._current().kind == "EOF":
            self._syntax_error("Expected a query")

        query = self._parse_or()
        if self._current().kind != "EOF":
            self._syntax_error("Unexpected trailing input")
        return query

    def _parse_or(self):
        branches = [self._parse_and()]
        while self._accept("OR"):
            branches.append(self._parse_and())

        if len(branches) == 1:
            return branches[0]
        return QueryBuilder().one_of(*branches)

    def _parse_and(self):
        atoms = [self._parse_atom()]
        while self._accept("AND"):
            atoms.append(self._parse_atom())

        # Each conjunction is assembled by chaining the public builder methods.
        query = QueryBuilder()
        for attribute, operator, value in atoms:
            if attribute == "team":
                query = query.plays_in(value)
            elif operator == ">=":
                query = query.has_at_least(value, attribute)
            else:
                query = query.has_fewer_than(value, attribute)
        return query

    def _parse_atom(self):
        field = self._expect("IDENTIFIER", "Expected an attribute name")
        operator = self._current()
        if operator.kind not in ("EQUALS", "GREATER_EQUAL", "LESS_THAN"):
            self._syntax_error("Expected '=', '>=' or '<'")
        self._advance()

        if field.value == "team":
            if operator.kind != "EQUALS":
                raise QueryParseError("'team' only supports '='", operator.offset)
            team = self._expect("IDENTIFIER", "Expected a team identifier")
            return field.value, operator.value, team.value

        if field.value not in self._NUMERIC_ATTRIBUTES:
            raise QueryParseError(f"Unknown attribute {field.value!r}", field.offset)
        if operator.kind == "EQUALS":
            raise QueryParseError(
                f"Numeric attribute {field.value!r} requires '>=' or '<'",
                operator.offset,
            )

        value = self._expect("INTEGER", "Expected a non-negative integer")
        return field.value, operator.value, int(value.value)

    def _current(self):
        return self._tokens[self._index]

    def _advance(self):
        token = self._current()
        self._index += 1
        return token

    def _accept(self, kind):
        if self._current().kind != kind:
            return False
        self._advance()
        return True

    def _expect(self, kind, message):
        if self._current().kind != kind:
            self._syntax_error(message)
        return self._advance()

    def _syntax_error(self, message):
        raise QueryParseError(message, self._current().offset)


def parse(source):
    """Parse *source* and return the matcher built by :class:`QueryBuilder`."""
    if not isinstance(source, str):
        raise TypeError("query source must be a string")
    return _Parser(source).parse().build()
