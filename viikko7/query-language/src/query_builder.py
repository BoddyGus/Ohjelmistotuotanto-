from matchers import All, And, HasAtLeast, HasFewerThan, Or, PlaysIn


class QueryBuilder:
    def __init__(self, matchers=()):
        self._matchers = tuple(matchers)

    def plays_in(self, team):
        return self._with_matcher(PlaysIn(team))

    def has_at_least(self, value, attr):
        return self._with_matcher(HasAtLeast(value, attr))

    def has_fewer_than(self, value, attr):
        return self._with_matcher(HasFewerThan(value, attr))

    def one_of(self, *queries):
        matchers = tuple(self._build_query(query) for query in queries)
        return self._with_matcher(Or(*matchers))

    def build(self):
        if not self._matchers:
            return All()

        return And(*self._matchers)

    def _with_matcher(self, matcher):
        return QueryBuilder((*self._matchers, matcher))

    @staticmethod
    def _build_query(query):
        if isinstance(query, QueryBuilder):
            return query.build()

        return query
