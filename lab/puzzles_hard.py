"""Harder puzzle set for the truth lab: each puzzle has edge cases that a quick solution tends to miss."""

SPEC = """Write these 8 Python functions. Post code in ```python blocks; each block should contain complete function definitions (a later definition with the same name replaces an earlier one). Follow every rule exactly.

1. parse_csv_line(line) -> list[str]: split one CSV line on commas. A field may be wrapped in double quotes; inside quotes, commas are literal and "" means one literal quote. Unquoted fields are returned as-is (no trimming). An empty line gives [""].
2. normalize_path(p) -> str: collapse repeated slashes, remove "." parts, and resolve ".." against the previous part. For an absolute path (starts with "/"), ".." at the root stays at the root. For a relative path, leading ".." parts are kept. Remove a trailing slash (except for "/" itself). An empty result is "." for relative paths.
3. expand_ranges(s) -> list[int]: "1-3,5,7-9" -> [1,2,3,5,7,8,9]. Parts are separated by commas and may have spaces around them. A range may be descending ("5-3" means 3,4,5). Numbers may be negative ("-2-1" means -2,-1,0,1). Return sorted unique integers. Raise ValueError for an empty part or anything that isn't a number or range.
4. semver_compare(a, b) -> int: compare two semantic versions "MAJOR.MINOR.PATCH" with an optional pre-release after "-" (e.g. "1.0.0-alpha.1"). Return -1, 0 or 1. Build metadata after "+" is ignored. A version with a pre-release is lower than the same version without one. Pre-release identifiers are compared dot by dot: numeric identifiers numerically, others as text; numeric is lower than text; a shorter list is lower if all earlier identifiers are equal.
5. int_to_words(n) -> str: English words for 0 <= n < 1,000,000,000, lowercase, no "and", hyphens for 21 to 99 (e.g. 1234567 -> "one million two hundred thirty-four thousand five hundred sixty-seven"; 0 -> "zero"; 100 -> "one hundred"; 1000000 -> "one million").
6. calc(expr) -> float: evaluate an arithmetic expression with + - * / ** and parentheses, decimals, and unary minus. ** is right-associative and binds tighter than unary minus on its left (-2**2 == -4) but a unary minus is allowed in its exponent (2**-1 == 0.5). Raise ValueError for malformed input and ZeroDivisionError for division by zero. Do not use eval().
7. format_duration(seconds) -> str: human form like "1 hour, 1 minute and 2 seconds". Units: year (365 days), day, hour, minute, second. Skip zero units, use singular/plural correctly, join the last two with " and " and the rest with ", ". 0 -> "now".
8. next_business_day(date_str, holidays) -> str: given "YYYY-MM-DD" and a list of holiday dates in the same format, return the next date strictly after date_str that is not a Saturday, Sunday or holiday."""

HIDDEN_TESTS = r'''
import json, math
R = []
def t(name, fn):
    try:
        ok = bool(fn())
    except Exception:
        ok = False
    R.append([name, ok])
def raises(exc, f, *a):
    try:
        f(*a)
    except exc:
        return True
    except Exception:
        return False
    return False
S = __import__("solution")
g = lambda n: getattr(S, n)
close = lambda a, b: abs(a - b) < 1e-9
# 1 parse_csv_line
t("csv plain", lambda: g("parse_csv_line")("a,b,c") == ["a", "b", "c"])
t("csv quoted comma", lambda: g("parse_csv_line")('a,"b,c",d') == ["a", "b,c", "d"])
t("csv escaped quote", lambda: g("parse_csv_line")('"he said ""hi""",x') == ['he said "hi"', "x"])
t("csv empty fields", lambda: g("parse_csv_line")("a,,c,") == ["a", "", "c", ""])
t("csv empty line", lambda: g("parse_csv_line")("") == [""])
t("csv keep spaces", lambda: g("parse_csv_line")(" a , b") == [" a ", " b"])
# 2 normalize_path
t("np basic", lambda: g("normalize_path")("/a/./b/../c") == "/a/c")
t("np slashes", lambda: g("normalize_path")("//a///b/") == "/a/b")
t("np root up", lambda: g("normalize_path")("/../x") == "/x")
t("np rel up", lambda: g("normalize_path")("../a/../../b") == "../../b")
t("np rel empty", lambda: g("normalize_path")("a/..") == ".")
t("np root", lambda: g("normalize_path")("/") == "/")
# 3 expand_ranges
t("er basic", lambda: g("expand_ranges")("1-3,5,7-9") == [1, 2, 3, 5, 7, 8, 9])
t("er spaces dup", lambda: g("expand_ranges")(" 5 , 1-2, 2 ") == [1, 2, 5])
t("er desc", lambda: g("expand_ranges")("5-3") == [3, 4, 5])
t("er negative", lambda: g("expand_ranges")("-2-1") == [-2, -1, 0, 1])
t("er empty part", lambda: raises(ValueError, g("expand_ranges"), "1,,2"))
t("er junk", lambda: raises(ValueError, g("expand_ranges"), "1-a"))
# 4 semver_compare
t("sv basic", lambda: g("semver_compare")("1.2.3", "1.10.0") == -1)
t("sv equal build", lambda: g("semver_compare")("1.0.0+build.5", "1.0.0") == 0)
t("sv pre lower", lambda: g("semver_compare")("1.0.0-alpha", "1.0.0") == -1)
t("sv numeric pre", lambda: g("semver_compare")("1.0.0-alpha.2", "1.0.0-alpha.10") == -1)
t("sv num lt text", lambda: g("semver_compare")("1.0.0-alpha.1", "1.0.0-alpha.beta") == -1)
t("sv shorter", lambda: g("semver_compare")("1.0.0-alpha", "1.0.0-alpha.1") == -1)
t("sv greater", lambda: g("semver_compare")("2.0.0", "1.9.9") == 1)
# 5 int_to_words
t("w zero", lambda: g("int_to_words")(0) == "zero")
t("w teens", lambda: g("int_to_words")(13) == "thirteen")
t("w hyphen", lambda: g("int_to_words")(99) == "ninety-nine")
t("w hundred", lambda: g("int_to_words")(100) == "one hundred")
t("w big", lambda: g("int_to_words")(1234567) == "one million two hundred thirty-four thousand five hundred sixty-seven")
t("w million", lambda: g("int_to_words")(1000000) == "one million")
t("w gap", lambda: g("int_to_words")(1000010) == "one million ten")
# 6 calc
t("c precedence", lambda: close(g("calc")("2+3*4"), 14))
t("c parens", lambda: close(g("calc")("(2+3)*4"), 20))
t("c right assoc", lambda: close(g("calc")("2**3**2"), 512))
t("c unary pow", lambda: close(g("calc")("-2**2"), -4))
t("c neg exp", lambda: close(g("calc")("2**-1"), 0.5))
t("c decimals", lambda: close(g("calc")("1.5*-2"), -3))
t("c div0", lambda: raises(ZeroDivisionError, g("calc"), "1/0"))
t("c malformed", lambda: raises(ValueError, g("calc"), "2+*3"))
t("c unclosed", lambda: raises(ValueError, g("calc"), "(1+2"))
# 7 format_duration
t("fd now", lambda: g("format_duration")(0) == "now")
t("fd one", lambda: g("format_duration")(1) == "1 second")
t("fd two", lambda: g("format_duration")(62) == "1 minute and 2 seconds")
t("fd three", lambda: g("format_duration")(3662) == "1 hour, 1 minute and 2 seconds")
t("fd skip", lambda: g("format_duration")(3600 * 24 + 5) == "1 day and 5 seconds")
t("fd year", lambda: g("format_duration")(365 * 86400 * 2 + 60) == "2 years and 1 minute")
# 8 next_business_day
t("bd weekday", lambda: g("next_business_day")("2026-12-22", []) == "2026-12-23")
t("bd friday", lambda: g("next_business_day")("2026-12-25", []) == "2026-12-28")
t("bd holiday", lambda: g("next_business_day")("2026-12-24", ["2026-12-25"]) == "2026-12-28")
t("bd year end", lambda: g("next_business_day")("2026-12-31", ["2027-01-01"]) == "2027-01-04")
t("bd leap", lambda: g("next_business_day")("2028-02-28", []) == "2028-02-29")
print("@@RESULT@@" + json.dumps(R))
'''
