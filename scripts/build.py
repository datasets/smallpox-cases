#!/usr/bin/env python3
"""Build the smallpox tables from our transcription of the WHO history (archive/transcription/).

Standard library only, no downloads. Run: python3 scripts/build.py
"""
import csv
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
TX = ROOT / "archive" / "transcription"

# Names in the book -> names used here
RENAME = {"Zaire": "Democratic Republic of Congo", "Burma": "Myanmar", "Cote d'Ivoire": "Cote d'Ivoire"}
ISO = dict(p.split("=") for p in """Afghanistan=AFG|Algeria=DZA|Angola=AGO|Argentina=ARG|Austria=AUT|Bangladesh=BGD|Belgium=BEL|Benin=BEN|Bhutan=BTN|Bolivia=BOL|Botswana=BWA|Brazil=BRA|Bulgaria=BGR|Burkina Faso=BFA|Burundi=BDI|Cameroon=CMR|Canada=CAN|Central African Republic=CAF|Chad=TCD|Chile=CHL|China=CHN|Colombia=COL|Congo=COG|Costa Rica=CRI|Cote d'Ivoire=CIV|Democratic Republic of Congo=COD|Denmark=DNK|Djibouti=DJI|Ecuador=ECU|Egypt=EGY|El Salvador=SLV|Equatorial Guinea=GNQ|Eswatini=SWZ|Ethiopia=ETH|Finland=FIN|France=FRA|French Guiana=GUF|Gabon=GAB|Gambia=GMB|Germany=DEU|Ghana=GHA|Greece=GRC|Guatemala=GTM|Guinea=GIN|Guinea-Bissau=GNB|Honduras=HND|Hungary=HUN|India=IND|Indonesia=IDN|Iran=IRN|Iraq=IRQ|Italy=ITA|Japan=JPN|Kenya=KEN|Kuwait=KWT|Lesotho=LSO|Liberia=LBR|Libya=LBY|Madagascar=MDG|Malawi=MWI|Malaysia=MYS|Mali=MLI|Mauritania=MRT|Mexico=MEX|Morocco=MAR|Mozambique=MOZ|Myanmar=MMR|Namibia=NAM|Nepal=NPL|Netherlands=NLD|Nicaragua=NIC|Niger=NER|Nigeria=NGA|Norway=NOR|Pakistan=PAK|Panama=PAN|Paraguay=PRY|Peru=PER|Philippines=PHL|Poland=POL|Portugal=PRT|Romania=ROU|Rwanda=RWA|Saudi Arabia=SAU|Senegal=SEN|Sierra Leone=SLE|Somalia=SOM|South Africa=ZAF|Spain=ESP|Sri Lanka=LKA|Sudan=SDN|Sweden=SWE|Switzerland=CHE|Syria=SYR|Tanzania=TZA|Thailand=THA|Togo=TGO|Tunisia=TUN|Turkey=TUR|Uganda=UGA|United Arab Emirates=ARE|United Kingdom=GBR|United States=USA|Uruguay=URY|Venezuela=VEN|Yemen=YEM|Zambia=ZMB|Zimbabwe=ZWE""".split("|"))
NO_CODE = {"Czechoslovakia", "Yugoslavia", "USSR", "Korea", "Indochina", "French West Africa", "Ruanda-Urundi"}

IMPORTED = "Imported cases and any spread from them."
NOTES = {
    ("Afghanistan", 1969): "Last four months of the year only.",
    ("Indonesia", 1949): "An earlier WHO report gave 490,348, which the source considers unlikely.",
    ("India", 1972): "One table in the source (25.21) prints 24,407; three other places print 27,407, which also fits the world total.",
    ("Democratic Republic of Congo", 1971): "Includes two chickenpox cases reported by mistake.",
    ("Tanzania", 1964): "First year including Zanzibar.",
    ("Tanzania", 1970): "Includes 23 cases traced to importations.",
    ("United Kingdom", 1966): "Outbreak of the mild form thought to have come from a laboratory.",
    ("United Kingdom", 1973): "One imported case and four from a London laboratory outbreak.",
    ("United Kingdom", 1978): "Birmingham laboratory outbreak, the last known cases in the world.",
    ("Germany", 1959): "Includes a 20-case outbreak that began in December 1958, some of which may also be in the 1958 figure.",
    ("Germany", 1961): "Imported cases. Two outbreaks began in December and ran into 1962; all their cases are counted here.",
    ("United Kingdom", 1961): "Imported cases. Three outbreaks began in December and may have run into 1962; all their cases are counted here.",
    ("USSR", 1959): "Imported cases. One outbreak began in December; all its cases are counted here.",
    ("Iran", 1971): "Reports were suppressed; the source says hundreds of cases occurred.",
    ("Iran", 1972): "Reports were suppressed; the true number was larger.",
    ("Syria", 1972): "The source says hundreds of cases occurred.",
    ("Saudi Arabia", 1970): "Twelve pilgrims on a ship held in quarantine, and two cases the government did not report.",
    ("United Arab Emirates", 1970): "Imported cases, greatly under-reported. The outbreak ran to June 1971; all its cases are counted here.",
    ("Italy", 1932): "The source prints 2, but it is unclear whether these are cases or deaths.",
    ("Finland", 1924): "The source prints 2, but it is unclear whether these are cases or deaths.",
}
for y in (1966, 1967, 1968):
    NOTES["Rwanda", y] = "No cases officially recognised."
for c, ys in {"Argentina": (1967, 1970), "Bolivia": (1963, 1964), "Canada": (1962,), "Chile": (1959, 1963), "French Guiana": (1968,),
              "Paraguay": (1964, 1965), "Uruguay": (1960, 1961, 1962, 1963, 1964, 1965, 1968, 1969), "Venezuela": (1962,),
              "Kenya": (1971, 1973, 1974, 1976, 1977), "Uganda": (1969, 1970, 1971, 1972), "Bhutan": (1967, 1973, 1974), "Myanmar": (1968, 1969),
              "Sri Lanka": (1967, 1972), "Afghanistan": (1973,), "Kuwait": (1967,), "United Arab Emirates": (1967, 1968), "Japan": (1973, 1974), "Iraq": (1972,)}.items():
    for y in ys:
        NOTES.setdefault((c, y), IMPORTED)
MISSING = [("Pakistan", y) for y in (1967, 1968, 1969)] + [("Ethiopia", y) for y in (1967, 1968)]


def value(v):
    """-> cases, deaths, note"""
    if v == "+":
        return None, None, "Smallpox present; the number was not recorded."
    if v.endswith("?"):
        return None, None, ""
    if v.endswith("d"):
        return None, int(v[:-1]), "Only deaths were recorded."
    return int(v), None, ""


def read_countries():
    rows = {}

    def add(country, year, v, src):
        country = RENAME.get(country, country)
        if v == "..":
            return
        # two entries for the same year must agree (chapter 8 and later chapters overlap in 1959-1966)
        if (country, year) in rows:
            assert rows[country, year][:2] == value(v)[:2], (country, year, v, rows[country, year])
            return
        rows[country, year] = value(v) + (src,)

    table = head = None
    for line in (TX / "annual-tables.txt").read_text().splitlines():
        if not line or line[0] == "#":
            continue
        if line.startswith("TABLE "):
            t, page, _ = line[6:].split("|")
            table, head = f"Table {t}, p. {page}", None
        elif head is None:
            head = line.split("|")
        else:
            year, *vals = line.split()
            assert len(vals) == len(head), line
            for c, v in zip(head, vals):
                add(c, int(year), v, table)
    fwa = {y: r[0] for (c, y), r in rows.items() if c == "French West Africa"}
    ruanda = {y: r[0] for (c, y), r in rows.items() if c == "Ruanda-Urundi"}
    for line in (TX / "later-tables.txt").read_text().splitlines():
        if line[0] == "#":
            continue
        c, first, vals, table, page, _ = line.split("|")
        src = f"p. {page}" if table == "text" else f"Table {table}, p. {page}"
        for i, v in enumerate(vals.split()):
            add(c, int(first) + i, v, src)
    # the federation and the trust territory give way to their member states where those are given; totals must match
    members = ["Benin", "Burkina Faso", "Cote d'Ivoire", "Guinea", "Mali", "Mauritania", "Niger", "Senegal"]
    for y in range(1961, 1967):
        assert sum(rows[m, y][0] for m in members) == fwa[y], (y, fwa[y])
        del rows["French West Africa", y]
    for y in (1965, 1966):
        assert rows["Rwanda", y][0] + rows["Burundi", y][0] == ruanda[y], y
        del rows["Ruanda-Urundi", y]
    # Europe after 1958: outbreak list and laboratory outbreaks
    europe = {}
    for r in csv.DictReader((TX / "europe-importations.csv").open()):
        k = (r["country"], int(r["year"]))
        europe[k] = europe.get(k, 0) + int(r["cases"])
    for (c, y), n in europe.items():
        assert (c, y) not in rows, (c, y)
        src = "Table 23.11, p. 1095" if (c, y) == ("United Kingdom", 1966) else "Tables 23.2 and 23.11, pp. 1074, 1095" if (c, y) == ("United Kingdom", 1973) else "Table 23.2, p. 1074"
        rows[c, y] = (n, None, "" if (c, y) in NOTES else IMPORTED, src)
    rows["Djibouti", 1959] = (110, 13, "Outbreak that began with an imported case.", "p. 1041")
    for k in MISSING:
        assert k not in rows, k
        rows[k] = (None, None, "The source gives no figure for this year.", "")
    for k, n in NOTES.items():
        assert k in rows, k
        a, b, old, src = rows[k]
        rows[k] = (a, b, n, src)
    return rows


# World totals: Table 10.10 (p. 477) for 1959-1966, two versions; the yearly chronology (pp. 517-530) for 1967-1973.
WORLD_1959 = [96571, 67127, 90588, 98759, 133791, 77295, 112228, 92650]
RECORD_1967 = [81444, 60956, 85594, 82413, 99599, 49956, 64321, 65512]
WORLD_1967 = [(131776, 517), (79951, 520), (54199, 522), (33693, 524), (52807, 526), (65140, 528), (135904, 530)]


def write(name, head, rows):
    with (ROOT / "data" / name).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(["" if v is None else v for v in r] for r in rows)


def main():
    rows = read_countries()
    total = {}
    for (c, y), r in rows.items():
        assert c in ISO or c in NO_CODE, c
        assert (r[0] is None) or r[0] >= 0
        total[y] = total.get(y, 0) + (r[0] or 0)
    # The Americas table prints its own totals
    am = "Argentina|Bolivia|Brazil|Canada|Chile|Colombia|Ecuador|French Guiana|Paraguay|Peru|Uruguay|Venezuela".split("|")
    for y, t in zip(range(1959, 1972), [6974, 9075, 9045, 10032, 7388, 3670, 3632, 3657, 4544, 4375, 7410, 1795, 19]):
        assert sum(rows[c, y][0] for c in am if (c, y) in rows) == t, y
    world = []
    for i, (a, b) in enumerate(zip(WORLD_1959, RECORD_1967)):
        world.append((1959 + i, a, b, "WHO total", "Table 10.10, p. 477"))
    for i, (a, p) in enumerate(WORLD_1967):
        world.append((1967 + i, a, None, "WHO total", f"p. {p}"))
    # In 1970-1973, when every endemic country has a figure, the country rows add up to within 50 of WHO's total,
    # so for 1974-1978, where the source prints no total, we add up the countries.
    for y in (1970, 1971, 1972, 1973):
        assert abs(total[y] - WORLD_1967[y - 1967][0]) <= 50, (y, total[y])
    for y in range(1974, 1979):
        world.append((y, total[y], None, "Sum of countries", "Country tables"))
    out = []
    for y, cases, rec, basis, src in world:
        top = max((r[0], c) for (c, yy), r in rows.items() if yy == y and r[0] is not None)
        reporting = sum(1 for (c, yy), r in rows.items() if yy == y and r[0])
        out.append((y, cases, rec, basis, top[1], top[0], reporting, src))
    write("world.csv", ["year", "cases", "cases_known_in_1967", "basis", "top_country", "top_country_cases", "countries_with_cases", "source_page"], out)
    write("cases-by-country.csv", ["country", "country_code", "year", "cases", "deaths", "note", "source_page"],
          [(c, ISO.get(c, ""), y) + r for (c, y), r in sorted(rows.items())])
    # Differences from Our World in Data's transcription of the same book
    owid_name = {"Myanmar": "Burma", "Ruanda-Urundi": "Rwanda-Burundi",
                 "French West Africa": "French West Africa (Benin, Burkina Faso, Cote d'Ivoire, Guinea, Mali, Mauritania, Niger, Senegal)"}
    owid = {(r["Entity"], int(r["Year"])): int(float(r["Reported Smallpox cases (WHO)"])) for r in csv.DictReader((ROOT / "archive" / "owid-smallpox-cases.csv").open()) if r["Reported Smallpox cases (WHO)"]}
    diff = []
    for (c, y), r in sorted(rows.items()):
        o = owid.get((owid_name.get(c, c), y))
        if r[0] == o:
            continue
        early = r[3].startswith("Table 8.")
        if r[1] is not None:
            kind = "deaths shown as cases" if o == r[1] else "deaths, absent or different in OWID"
        elif o is None:
            kind = "absent in OWID"
        elif r[0] is None:
            kind = "no figure here"
        elif early:
            kind = "misread figure"
        else:
            kind = "later table differs"
        diff.append((c, y, r[0], r[1], o, kind, r[3]))
    with (ROOT / "archive" / "owid-differences.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["country", "year", "cases_here", "deaths_here", "owid_value", "kind", "source_page"])
        w.writerows(["" if v is None else v for v in r] for r in diff)
    kinds = {}
    for d in diff:
        kinds[d[5]] = kinds.get(d[5], 0) + 1
    print(f"{len(rows)} country-years, {len({c for c, _ in rows})} countries and territories, {len(out)} world years; differences from OWID: {kinds}")


if __name__ == "__main__":
    main()
