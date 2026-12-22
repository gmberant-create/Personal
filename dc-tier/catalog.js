// id|título|año|grupo. El ORDEN define los códigos compartidos: agrega títulos solo al final, nunca reordenes ni borres.
// Grupos: u = DCU, e = DCEU, b = Batman, s = Superman, j = Joker, o = otras películas, v = Arrowverse, t = otras series. Solo live action
const CATALOG = `peacemaker|Peacemaker|2022|u
superman-2025|Superman|2025|u
supergirl-2026|Supergirl|2026|u
lanterns|Lanterns|2026|u
clayface|Clayface|2026|u
man-of-steel|Man of Steel|2013|e
bvs|Batman v Superman: Dawn of Justice|2016|e
suicide-squad|Suicide Squad|2016|e
wonder-woman|Wonder Woman|2017|e
justice-league|Justice League|2017|e
aquaman|Aquaman|2018|e
shazam|Shazam!|2019|e
birds-of-prey|Birds of Prey|2020|e
ww84|Wonder Woman 1984|2020|e
snyder-cut|Zack Snyder's Justice League|2021|e
the-suicide-squad|The Suicide Squad|2021|e
black-adam|Black Adam|2022|e
shazam-2|Shazam! Fury of the Gods|2023|e
the-flash|The Flash|2023|e
blue-beetle|Blue Beetle|2023|e
aquaman-2|Aquaman and the Lost Kingdom|2023|e
batman-66|Batman|1966|b
superman-78|Superman|1978|s
superman-2|Superman II|1980|s
superman-3|Superman III|1983|s
superman-4|Superman IV: The Quest for Peace|1987|s
batman-89|Batman|1989|b
batman-returns|Batman Returns|1992|b
batman-forever|Batman Forever|1995|b
batman-robin|Batman & Robin|1997|b
batman-begins|Batman Begins|2005|b
superman-returns|Superman Returns|2006|s
dark-knight|The Dark Knight|2008|b
dark-knight-rises|The Dark Knight Rises|2012|b
joker|Joker|2019|j
the-batman|The Batman|2022|b
joker-2|Joker: Folie à Deux|2024|j
swamp-thing-82|Swamp Thing|1982|o
supergirl-84|Supergirl|1984|o
swamp-thing-2|The Return of Swamp Thing|1989|o
steel|Steel|1997|o
catwoman|Catwoman|2004|o
constantine|Constantine|2005|o
v-vendetta|V for Vendetta|2006|o
watchmen|Watchmen|2009|o
the-losers|The Losers|2010|o
jonah-hex|Jonah Hex|2010|o
green-lantern|Green Lantern|2011|o
arrow|Arrow|2012|v
flash-cw|The Flash|2014|v
constantine-tv|Constantine|2014|v
supergirl-tv|Supergirl|2015|v
legends|Legends of Tomorrow|2016|v
black-lightning|Black Lightning|2018|v
batwoman|Batwoman|2019|v
superman-lois|Superman & Lois|2021|v
adv-superman|Adventures of Superman|1952|t
batman-tv|Batman|1966|t
ww-tv|Wonder Woman|1975|t
flash-90|The Flash|1990|t
lois-clark|Lois & Clark|1993|t
smallville|Smallville|2001|t
bop-tv|Birds of Prey|2002|t
gotham|Gotham|2014|t
izombie|iZombie|2015|t
lucifer|Lucifer|2016|t
preacher|Preacher|2016|t
krypton|Krypton|2018|t
titans|Titans|2018|t
doom-patrol|Doom Patrol|2019|t
swamp-thing-tv|Swamp Thing|2019|t
pennyworth|Pennyworth|2019|t
watchmen-tv|Watchmen|2019|t
stargirl|Stargirl|2020|t
sweet-tooth|Sweet Tooth|2021|t
y-last-man|Y: The Last Man|2021|t
naomi|Naomi|2022|t
sandman|The Sandman|2022|t
gotham-knights|Gotham Knights|2023|t
dead-boy|Dead Boy Detectives|2024|t
penguin|The Penguin|2024|t`.split('\n').map(l => { const [id, title, year, g] = l.split('|'); return { id, title, year, g } });
