# Provenance

## Source

- Fenner F, Henderson DA, Arita I, Ježek Z, Ladnyi ID. *Smallpox and its Eradication*. World Health Organization, Geneva, 1988. Record: https://iris.who.int/handle/10665/39485. The PDF (57 MB) is not committed; sha256 `02803be58f7d130a705de118c3bb47658e964e180305ec1ff24ae79ed45fcf37`, on disk 23 December 2026.
- Terms: page 2 of the PDF says WHO publications enjoy copyright protection under Protocol 2 of the Universal Copyright Convention. WHO's policy page (https://www.who.int/about/policies/publishing/copyright, read 23 December 2026) says permission is needed for material not issued under its Creative Commons licence, and for commercial use. We publish figures only, no text or page images.
- Comparison file: Our World in Data, "Number of reported smallpox cases", https://ourworldindata.org/grapher/number-of-reported-smallpox-cases, CC BY 4.0, downloaded 23 December 2026, kept as `owid-smallpox-cases.csv` (sha256 `7b5d6228570763868fa41c0505e38c7d7802614cbfe82639113570ed07b8973b`). It cites the same book. No published figure is taken from it.

## Transcription

`transcription/` holds our own copy of the tables, read from page images at 180 to 288 dpi, not from the scan's text layer, which misreads digits. The chapter 8 figures were then compared by script with Our World in Data's file, and the disagreements that were not deaths were looked at again on the page image. France, which that file lacks, was read twice. Other figures absent from that file were read once, apart from those covered by the checks below. PDF page numbers are in the files.

- `annual-tables.txt`: tables 8.1, 8.2, 8.6 to 8.10, 8.16 to 8.24 (book pages 318 to 360).
- `us-1900-1926-by-type.csv`: table 8.8 (page 330). The sums match table 8.6 for 1920 to 1926.
- `later-tables.txt`: tables 12.1 (p. 594), 13.7 (p. 635), 14.8 (p. 674), 14.26 (p. 696), 15.37 (p. 796), 17.1 (p. 852), 18.15 (p. 932), 19.1 (p. 947), 21.2 (p. 1000), 21.8 (p. 1016), 22.1 (p. 1041), 23.9 (p. 1085), 23.10 (p. 1086), 23.11 (p. 1095), 25.13 (p. 1168), 25.21 (p. 1179), 26.1 (p. 1198), and figures given in the text on pp. 664 (Afghanistan 1967 and 1968), 1011 (Ethiopia 1969 and 1970) and 1082 (Japan 1973 and 1974).
- `europe-importations.csv`: table 23.2 (p. 1074), with cases that spread to a second country given to that country as the footnotes say. The list adds up to the printed total of 573. Laboratory outbreaks are from table 23.11 (p. 1095).
- World totals: table 10.10 (p. 477) for 1959 to 1966; pages 517, 520, 522, 524, 526, 528 and 530 for 1967 to 1973. No world total for 1974 to 1978 was found in the book.

Checks in `scripts/build.py`: tables that overlap agree; the Americas add up to the printed totals for 1959 to 1971; French West Africa equals the sum of its eight members for 1961 to 1966; Ruanda-Urundi equals Rwanda plus Burundi for 1965 and 1966; country figures for 1970 to 1973 add up to within 50 of the world total.

## Deaths printed among cases

Several chapter 8 tables print deaths in italics where cases were not reported. Single digits are hard to tell apart, so we measured the slant of the printed digits. Two figures stayed unclear and are blank: Italy 1932 and Finland 1924, both printed as 2.

## Known problem in the book

India 1972 is 24,407 in table 25.21 and 27,407 in table 15.13 (p. 740), where the parts add up to 27,407. We use 27,407.

## Differences from Our World in Data

All 620 differences are in `owid-differences.csv`. In addition, OWID has 225 cases for Saudi Arabia in 1948, where table 8.18 has no figure, and lists 10 cases in 1967 under Oman that table 23.10 gives to the United Arab Emirates. OWID's world and regional rows were not used: its World row gives 122,098 for 1967 and 80,020 for 1968, against 131,776 and 79,951 in the book.

### Misread figures in chapter 8 (36)

| Country | Year | Book | OWID | Where in the book |
|---|---|---|---|---|
| Algeria | 1943 | 1855 | 1655 | Table 8.19, p. 352 |
| Angola | 1935 | 406 | 408 | Table 8.24, p. 360 |
| Austria | 1946 | 1 | 2 | Table 8.1, p. 318 |
| Bangladesh | 1963 | 3735 | 3375 | Table 8.17, p. 347 |
| Democratic Republic of Congo | 1925 | 781 | 761 | Table 8.22, p. 356 |
| Germany | 1945 | 8 | 0 | Table 8.1, p. 318 |
| Ghana | 1931 | 278 | 378 | Table 8.21, p. 355 |
| Ghana | 1947 | 848 | 840 | Table 8.21, p. 355 |
| India | 1933 | 252748 | 252746 | Table 8.17, p. 347 |
| Japan | 1892 | 33779 | 3372 | Table 8.16, p. 343 |
| Japan | 1900 | 111 | 181 | Table 8.16, p. 343 |
| Japan | 1920 | 3167 | 167 | Table 8.10, p. 336-337 |
| Japan | 1935 | 113 | 183 | Table 8.10, p. 336-337 |
| Malawi | 1929 | 1092 | 1093 | Table 8.24, p. 360 |
| Malawi | 1947 | 2583 | 1583 | Table 8.24, p. 360 |
| Morocco | 1940 | 115 | 815 | Table 8.19, p. 352 |
| Mozambique | 1941 | 240 | 246 | Table 8.24, p. 360 |
| Mozambique | 1951 | 166 | 164 | Table 8.24, p. 360 |
| Mozambique | 1952 | 358 | 359 | Table 8.24, p. 360 |
| Nigeria | 1928 | 3895 | 3095 | Table 8.21, p. 355 |
| Paraguay | 1941 | 8 | 9 | Table 8.9, p. 334 |
| Philippines | 1949 | 27 | 0 | Table 8.10, p. 336-337 |
| Philippines | 1950 | 0 | 282 | Table 8.10, p. 336-337 |
| Philippines | 1951 | 0 | 27 | Table 8.10, p. 336-337 |
| South Africa | 1931 | 28 | 20 | Table 8.24, p. 360 |
| Spain | 1937 | 6 | 5 | Table 8.1, p. 318 |
| Spain | 1944 | 128 | 129 | Table 8.1, p. 318 |
| Switzerland | 1938 | 0 | 1 | Table 8.1, p. 318 |
| Switzerland | 1939 | 1 | 0 | Table 8.1, p. 318 |
| Switzerland | 1946 | 0 | 1 | Table 8.1, p. 318 |
| Switzerland | 1947 | 1 | 0 | Table 8.1, p. 318 |
| Thailand | 1955 | 117 | 107 | Table 8.10, p. 336-337 |
| Uganda | 1946 | 581 | 381 | Table 8.22, p. 356 |
| Zambia | 1959 | 178 | 176 | Table 8.24, p. 360 |
| Zambia | 1963 | 1881 | 1831 | Table 8.24, p. 360 |
| Zambia | 1965 | 528 | 526 | Table 8.24, p. 360 |

### Deaths shown as cases (74)

- China: 1921, 1922, 1923
- Czechoslovakia: 1924, 1925, 1926, 1927, 1928, 1929, 1931, 1939, 1940, 1941, 1943, 1944, 1945
- El Salvador: 1931, 1932, 1933, 1939
- Finland: 1941
- Greece: 1921, 1922
- Guatemala: 1927, 1930, 1931, 1932, 1933, 1934, 1935, 1937, 1938, 1948, 1949
- Hungary: 1924, 1925, 1926, 1927, 1928, 1931
- Iran: 1941
- Italy: 1928
- Mexico: 1922, 1923, 1924, 1925, 1926, 1927, 1928, 1929, 1930, 1931, 1932, 1933, 1934, 1935, 1936, 1937, 1938, 1939, 1940, 1941, 1942, 1943
- Myanmar: 1920, 1921, 1922, 1923, 1924, 1925, 1926, 1927
- Netherlands: 1947
- Portugal: 1925

### Later tables that differ (79)

For 1967 onwards OWID appears to follow an earlier set of WHO figures. The book says (p. 517) that its own figures were reviewed and differ from those published before, so we use the book's later chapters.

| Country | Year | Book | OWID | Where in the book |
|---|---|---|---|---|
| Afghanistan | 1967 | 334 | 211 | p. 664 |
| Afghanistan | 1969 | 250 | 204 | Table 14.8, p. 674 |
| Argentina | 1967 | 30 | 23 | Table 12.1, p. 594 |
| Bangladesh | 1967 | 6648 | 6377 | Table 25.21, p. 1179 |
| Bangladesh | 1968 | 9039 | 9255 | Table 25.21, p. 1179 |
| Bangladesh | 1969 | 1925 | 1656 | Table 25.21, p. 1179 |
| Botswana | 1968 | 0 | 1 | Table 26.1, p. 1198 |
| Brazil | 1967 | 4514 | 4353 | Table 12.1, p. 594 |
| Brazil | 1968 | 4372 | 4325 | Table 12.1, p. 594 |
| Brazil | 1969 | 7407 | 7044 | Table 12.1, p. 594 |
| Burkina Faso | 1967 | 195 | 90 | Table 17.1, p. 852 |
| Burundi | 1968 | 301 | 270 | Table 25.13, p. 1168 |
| Burundi | 1969 | 108 | 89 | Table 25.13, p. 1168 |
| Burundi | 1970 | 197 | 0 | Table 25.13, p. 1168 |
| Cameroon | 1967 | 119 | 72 | Table 17.1, p. 852 |
| Cameroon | 1968 | 37 | 87 | Table 17.1, p. 852 |
| Cameroon | 1969 | 3 | 15 | Table 17.1, p. 852 |
| Democratic Republic of Congo | 1969 | 2072 | 1963 | Table 25.13, p. 1168 |
| Democratic Republic of Congo | 1971 | 63 | 109 | Table 25.13, p. 1168 |
| Eswatini | 1967 | 0 | 16 | Table 26.1, p. 1198 |
| Eswatini | 1968 | 0 | 15 | Table 26.1, p. 1198 |
| Ethiopia | 1969 | 197 | 179 | p. 1011 |
| Ethiopia | 1971 | 26329 | 25976 | Table 21.8, p. 1016 |
| Ethiopia | 1974 | 4439 | 4436 | Table 21.8, p. 1016 |
| Ghana | 1968 | 24 | 26 | Table 17.1, p. 852 |
| India | 1967 | 84902 | 77974 | Table 25.21, p. 1179 |
| India | 1968 | 35179 | 35165 | Table 25.21, p. 1179 |
| India | 1969 | 19281 | 14145 | Table 25.21, p. 1179 |
| India | 1970 | 12773 | 12341 | Table 25.21, p. 1179 |
| India | 1971 | 16190 | 15742 | Table 25.21, p. 1179 |
| India | 1974 | 188003 | 187967 | Table 25.21, p. 1179 |
| Indonesia | 1967 | 13478 | 12875 | Table 13.7, p. 635 |
| Indonesia | 1968 | 17350 | 17311 | Table 13.7, p. 635 |
| Indonesia | 1969 | 17972 | 16061 | Table 13.7, p. 635 |
| Indonesia | 1972 | 34 | 0 | Table 13.7, p. 635 |
| Iran | 1972 | 2 | 0 | Table 23.10, p. 1086 |
| Iraq | 1972 | 37 | 0 | Table 23.10, p. 1086 |
| Kenya | 1968 | 87 | 85 | Table 19.1, p. 947 |
| Kenya | 1969 | 14 | 9 | Table 19.1, p. 947 |
| Kenya | 1971 | 46 | 0 | Table 19.1, p. 947 |
| Kenya | 1973 | 1 | 0 | Table 19.1, p. 947 |
| Kenya | 1974 | 3 | 4 | Table 19.1, p. 947 |
| Kenya | 1976 | 1 | 0 | Table 19.1, p. 947 |
| Malawi | 1969 | 65 | 64 | Table 26.1, p. 1198 |
| Malawi | 1970 | 39 | 0 | Table 26.1, p. 1198 |
| Malawi | 1971 | 10 | 0 | Table 26.1, p. 1198 |
| Mali | 1967 | 293 | 164 | Table 17.1, p. 852 |
| Mali | 1968 | 134 | 58 | Table 17.1, p. 852 |
| Mozambique | 1967 | 104 | 0 | Table 26.1, p. 1198 |
| Nepal | 1967 | 110 | 144 | Table 15.37, p. 796 |
| Nepal | 1969 | 163 | 108 | Table 15.37, p. 796 |
| Nepal | 1970 | 76 | 78 | Table 15.37, p. 796 |
| Nepal | 1974 | 1549 | 1550 | Table 15.37, p. 796 |
| Niger | 1967 | 1187 | 1181 | Table 17.1, p. 852 |
| Nigeria | 1969 | 203 | 205 | Table 17.1, p. 852 |
| Nigeria | 1970 | 66 | 0 | Table 17.1, p. 852 |
| Pakistan | 1970 | 3192 | 4665 | Table 14.26, p. 696 |
| Rwanda | 1969 | 107 | 89 | Table 25.13, p. 1168 |
| Rwanda | 1970 | 253 | 0 | Table 25.13, p. 1168 |
| Sierra Leone | 1967 | 1697 | 1698 | Table 17.1, p. 852 |
| South Africa | 1969 | 246 | 217 | Table 26.1, p. 1198 |
| South Africa | 1970 | 121 | 118 | Table 26.1, p. 1198 |
| South Africa | 1971 | 10 | 7 | Table 26.1, p. 1198 |
| South Africa | 1972 | 1 | 0 | Table 26.1, p. 1198 |
| Sri Lanka | 1972 | 1 | 0 | Table 23.9, p. 1085 |
| Sudan | 1969 | 130 | 131 | Table 18.15, p. 932 |
| Sudan | 1972 | 827 | 0 | Table 18.15, p. 932 |
| Syria | 1972 | 54 | 0 | Table 23.10, p. 1086 |
| Tanzania | 1969 | 117 | 113 | Table 19.1, p. 947 |
| Tanzania | 1970 | 32 | 0 | Table 19.1, p. 947 |
| Togo | 1967 | 332 | 304 | Table 17.1, p. 852 |
| Uganda | 1969 | 9 | 19 | Table 19.1, p. 947 |
| Uganda | 1972 | 16 | 0 | Table 19.1, p. 947 |
| Uruguay | 1969 | 3 | 2 | Table 12.1, p. 594 |
| Zambia | 1970 | 2 | 0 | Table 26.1, p. 1198 |
| Zimbabwe | 1967 | 30 | 26 | Table 26.1, p. 1198 |
| Zimbabwe | 1968 | 10 | 12 | Table 26.1, p. 1198 |
| Zimbabwe | 1969 | 33 | 25 | Table 26.1, p. 1198 |
| Zimbabwe | 1970 | 6 | 0 | Table 26.1, p. 1198 |

### Figures only in OWID

Pakistan 1967 to 1969 (4,818, 1,836 and 2,581) and Ethiopia 1967 and 1968 (466 and 426). We did not find these in the book, so they are blank here.
