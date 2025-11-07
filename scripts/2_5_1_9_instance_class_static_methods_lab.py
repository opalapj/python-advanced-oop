class EngravingException(Exception):
    pass


class LuxuryWatch:
    watches_created = 0

    def __init__(self):
        LuxuryWatch.watches_created += 1
        self.engraving = ""

    @classmethod
    def with_engraving(cls, engraving):
        _watch = cls()
        _watch.engraving = engraving
        return _watch

    @classmethod
    def get_number_of_watches_created(cls):
        return cls.watches_created

    @staticmethod
    def engraving_validation(engraving):
        if len(engraving) <= 40 and engraving.isalnum():
            print("Valid engraving.")
        else:
            raise EngravingException("Invalid engraving.")


watch_1 = LuxuryWatch()
print(LuxuryWatch.get_number_of_watches_created())

try:
    LuxuryWatch.engraving_validation("correcttextforenraving")
    watch_2 = LuxuryWatch.with_engraving("correcttextforenraving")
except EngravingException as e:
    print("Invalid engraving.")
print(LuxuryWatch.get_number_of_watches_created())

try:
    LuxuryWatch.engraving_validation("foo@baz.com")
    watch_3 = LuxuryWatch.with_engraving("foo@baz.com")
except EngravingException as e:
    print(e)
print(LuxuryWatch.get_number_of_watches_created())
