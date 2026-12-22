// id|título|año|grupo. El ORDEN define los códigos compartidos: agrega títulos solo al final, nunca reordenes ni borres.
// Grupos: o = trilogía original, p = precuelas, s = secuelas, h = otras películas, v = series, t = especiales de TV, a = animadas (películas y series)
const CATALOG = `ep1|Episode I: The Phantom Menace|1999|p
ep2|Episode II: Attack of the Clones|2002|p
ep3|Episode III: Revenge of the Sith|2005|p
ep4|Episode IV: A New Hope|1977|o
ep5|Episode V: The Empire Strikes Back|1980|o
ep6|Episode VI: Return of the Jedi|1983|o
ep7|Episode VII: The Force Awakens|2015|s
ep8|Episode VIII: The Last Jedi|2017|s
ep9|Episode IX: The Rise of Skywalker|2019|s
rogue-one|Rogue One|2016|h
solo|Solo|2018|h
mando-grogu|The Mandalorian and Grogu|2026|h
mandalorian|The Mandalorian|2019|v
boba-fett|The Book of Boba Fett|2021|v
obi-wan|Obi-Wan Kenobi|2022|v
andor|Andor|2022|v
ahsoka|Ahsoka|2023|v
acolyte|The Acolyte|2024|v
skeleton-crew|Skeleton Crew|2024|v
holiday-special|The Star Wars Holiday Special|1978|t
ewoks-1|Caravan of Courage: An Ewok Adventure|1984|t
ewoks-2|Ewoks: The Battle for Endor|1985|t
clone-wars-film|The Clone Wars (película)|2008|a
droids|Droids|1985|a
ewoks-tv|Ewoks|1985|a
clone-wars-2003|Clone Wars|2003|a
clone-wars|The Clone Wars (serie)|2008|a
rebels|Rebels|2014|a
forces-destiny|Forces of Destiny|2017|a
resistance|Resistance|2018|a
bad-batch|The Bad Batch|2021|a
visions|Visions|2021|a
tales-jedi|Tales of the Jedi|2022|a
young-jedi|Young Jedi Adventures|2023|a
tales-empire|Tales of the Empire|2024|a
tales-underworld|Tales of the Underworld|2025|a
maul|Maul – Shadow Lord|2026|a`.split('\n').map(l => { const [id, title, year, g] = l.split('|'); return { id, title, year, g } });
