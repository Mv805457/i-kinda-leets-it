class Solution:
    def fractionToDecimal(self, numerator: int, denominator: int) -> str:
        if numerator % denominator == 0:
            return str(numerator // denominator)

        if (numerator < 0) ^ (denominator < 0):
            m = "-"
        else:
            m = ""

        numerator = abs(numerator)
        denominator = abs(denominator)

        t = numerator // denominator

        rest = ""
        d = False
        ist1 = ""
        ist2 = ""

        seen = {}
        rem = numerator % denominator
        i = 0

        while rem != 0:
            if rem in seen:
                b = seen[rem]
                ist1 = rest[:b]
                ist2 = rest[b:]
                d = True
                break
            seen[rem] = i
            rem *= 10
            rest += str(rem // denominator)
            rem %= denominator
            i += 1

        if d:
            return m + str(t) + "." + ist1 + "(" + ist2 + ")"
        else:
            return m + str(t) + "." + rest
