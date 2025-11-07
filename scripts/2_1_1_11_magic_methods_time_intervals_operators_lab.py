from datetime import timedelta as td


def ti_to_str(ti):
    hh, rest = ti // 3600, ti % 3600
    mm, ss = rest // 60, rest % 60
    return ":".join(str(int(i)).zfill(2) for i in [hh, mm, ss])


class TimeInterval:
    def __init__(self, hours, minutes, seconds):
        try:
            if type(hours) != int or type(minutes) != int or type(seconds) != int:
                raise TypeError
            else:
                self.ti = td(
                    hours=hours, minutes=minutes, seconds=seconds
                ).total_seconds()
        except TypeError:
            print("Wrong arguments type!")

    def __str__(self):
        return ti_to_str(self.ti)

    def __add__(self, other):
        if type(other) == int:
            ti = self.ti + other
        else:
            ti = self.ti + other.ti
        return ti_to_str(ti)

    def __sub__(self, other):
        if type(other) == int:
            ti = self.ti - other
        else:
            ti = self.ti - other.ti
        return ti_to_str(ti)

    def __mul__(self, other):
        ti = self.ti * other
        return ti_to_str(ti)


fti = TimeInterval(hours=21, minutes=58, seconds=50)
# fti = TimeInterval(hours='a', minutes=58, seconds=50)
sti = TimeInterval(hours=1, minutes=45, seconds=22)
tti = TimeInterval(hours=21, minutes=58, seconds=50)

print(fti)
print(sti)
print(fti + sti)
print(sti + fti)
print(fti - sti)
print(sti - fti)
print(fti * 2)
print(sti * 2)
print(tti + 62)
print(tti - 62)
