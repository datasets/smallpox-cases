Smallpox reached 218,000 reported cases in 1974, the most since 1958. Three years later it was gone: the last person to catch it naturally fell ill in Somalia in October 1977. This dataset gives the cases each country reported, year by year, from the 1920s to the last outbreak in 1978, with world totals from 1959.

## What stands out

- **Cases surged just before the end.** India reported 188,000 cases in 1974, 86% of the world total. In 1975 it reported 1,400, and in 1976 none.
- **The United States had smallpox well into the 1930s.** It reported 111,000 cases in 1920 and at least 30,000 every year to 1931. Most were a mild form that killed few people. Its last reported cases were in 1949.
- **The last cases came from a laboratory.** Two people caught smallpox in Birmingham, England, in 1978.
- **Late reports changed the record.** For 1964, WHO knew of 50,000 cases in 1967. Its final figure was 77,000.

## Data

- `data/world.csv`: reported cases in the world each year, 1959 to 1978, with the country that had the most.
- `data/cases-by-country.csv`: cases by country and year (from 1886 for Egypt, 1892 for Japan and 1900 for the United States).

## Caveats

- **Reported cases are a small part of the true number.** WHO's history says about one case in 100 was probably being reported in 1967 (page 517), and estimates 10 to 15 million true cases a year at that time (page 1363). Part of the rise in 1973 and 1974 is India searching village by village.
- **WHO's history prints no world total after 1973.** For 1974 to 1978 we add up the countries. For 1970 to 1973, the same sum comes within 50 cases of WHO's total.
- **Some countries counted only deaths in some years**, among them Mexico from 1922 to 1943 and India from 1920 to 1924. Those numbers are in the `deaths` column.
- **Gaps:** there are no figures for Pakistan in 1967 to 1969 or Ethiopia in 1967 and 1968. A missing row means we found no figure, not that there was no smallpox.
- **Borders:** India before 1947 is British India, which included today's Pakistan and Bangladesh, so its figures before and after are not for the same area. Bangladesh is East Pakistan before 1971. Germany after 1945 is both German states. Korea is South Korea from 1951. Eight West African countries are combined as French West Africa to 1960.
- European figures from 1959 cover imported and laboratory outbreaks only.

## Source and licence

Fenner, Henderson, Arita, Ježek and Ladnyi, [Smallpox and its Eradication](https://iris.who.int/handle/10665/39485), World Health Organization, 1988. We copied the figures from images of the printed pages and checked them against [Our World in Data's file](https://ourworldindata.org/grapher/number-of-reported-smallpox-cases) from the same book; `archive/PROVENANCE.md` lists where the two differ. The book is under copyright, and [WHO's terms](https://www.who.int/about/policies/publishing/copyright) require its permission to reproduce material from it. We publish the figures, which are facts, and none of the book's text or images.

## Upkeep

This is a frozen snapshot, made on 23 December 2026. Smallpox has been eradicated, so there is nothing to update. To rebuild, run `python3 scripts/build.py`.
