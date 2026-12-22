// id|título|año|grupo. El ORDEN define los códigos compartidos: agrega títulos solo al final, nunca reordenes ni borres.
// Grupos: u = películas UCM, d = series y especiales UCM, x = X-Men y Fox, s = Spider-Man y Sony, o = otras películas, t = otras series
const CATALOG = `iron-man|Iron Man|2008|u
hulk-2008|The Incredible Hulk|2008|u
iron-man-2|Iron Man 2|2010|u
thor|Thor|2011|u
cap-1|Captain America: The First Avenger|2011|u
avengers|The Avengers|2012|u
iron-man-3|Iron Man 3|2013|u
thor-2|Thor: The Dark World|2013|u
cap-2|Captain America: The Winter Soldier|2014|u
gotg|Guardians of the Galaxy|2014|u
ultron|Avengers: Age of Ultron|2015|u
ant-man|Ant-Man|2015|u
civil-war|Captain America: Civil War|2016|u
strange|Doctor Strange|2016|u
gotg-2|Guardians of the Galaxy Vol. 2|2017|u
homecoming|Spider-Man: Homecoming|2017|u
ragnarok|Thor: Ragnarok|2017|u
black-panther|Black Panther|2018|u
infinity-war|Avengers: Infinity War|2018|u
ant-man-2|Ant-Man and the Wasp|2018|u
captain-marvel|Captain Marvel|2019|u
endgame|Avengers: Endgame|2019|u
far-from-home|Spider-Man: Far From Home|2019|u
black-widow|Black Widow|2021|u
shang-chi|Shang-Chi and the Legend of the Ten Rings|2021|u
eternals|Eternals|2021|u
no-way-home|Spider-Man: No Way Home|2021|u
strange-2|Doctor Strange in the Multiverse of Madness|2022|u
thor-4|Thor: Love and Thunder|2022|u
wakanda-forever|Black Panther: Wakanda Forever|2022|u
quantumania|Ant-Man and the Wasp: Quantumania|2023|u
gotg-3|Guardians of the Galaxy Vol. 3|2023|u
the-marvels|The Marvels|2023|u
deadpool-3|Deadpool & Wolverine|2024|u
cap-4|Captain America: Brave New World|2025|u
thunderbolts|Thunderbolts*|2025|u
first-steps|The Fantastic Four: First Steps|2025|u
brand-new-day|Spider-Man: Brand New Day|2026|u
doomsday|Avengers: Doomsday|2026|u
wandavision|WandaVision|2021|d
falcon|The Falcon and the Winter Soldier|2021|d
loki|Loki|2021|d
what-if|What If...?|2021|d
hawkeye|Hawkeye|2021|d
moon-knight|Moon Knight|2022|d
ms-marvel|Ms. Marvel|2022|d
i-am-groot|I Am Groot|2022|d
she-hulk|She-Hulk: Attorney at Law|2022|d
werewolf|Werewolf by Night|2022|d
gotg-holiday|The Guardians of the Galaxy Holiday Special|2022|d
secret-invasion|Secret Invasion|2023|d
echo|Echo|2024|d
x-men-97|X-Men '97|2024|d
agatha|Agatha All Along|2024|d
friendly-spidey|Your Friendly Neighborhood Spider-Man|2025|d
born-again|Daredevil: Born Again|2025|d
ironheart|Ironheart|2025|d
eyes-wakanda|Eyes of Wakanda|2025|d
zombies|Marvel Zombies|2025|d
wonder-man|Wonder Man|2026|d
one-last-kill|The Punisher: One Last Kill|2026|d
visionquest|VisionQuest|2026|d
x-men|X-Men|2000|x
x2|X2: X-Men United|2003|x
x3|X-Men: The Last Stand|2006|x
origins|X-Men Origins: Wolverine|2009|x
first-class|X-Men: First Class|2011|x
the-wolverine|The Wolverine|2013|x
dofp|X-Men: Days of Future Past|2014|x
deadpool|Deadpool|2016|x
apocalypse|X-Men: Apocalypse|2016|x
logan|Logan|2017|x
deadpool-2|Deadpool 2|2018|x
dark-phoenix|Dark Phoenix|2019|x
new-mutants|The New Mutants|2020|x
f4-2005|Fantastic Four|2005|x
f4-surfer|Fantastic Four: Rise of the Silver Surfer|2007|x
f4-2015|Fantastic Four|2015|x
spider-man|Spider-Man|2002|s
spider-man-2|Spider-Man 2|2004|s
spider-man-3|Spider-Man 3|2007|s
tasm|The Amazing Spider-Man|2012|s
tasm-2|The Amazing Spider-Man 2|2014|s
into-verse|Spider-Man: Into the Spider-Verse|2018|s
across-verse|Spider-Man: Across the Spider-Verse|2023|s
venom|Venom|2018|s
venom-2|Venom: Let There Be Carnage|2021|s
venom-3|Venom: The Last Dance|2024|s
morbius|Morbius|2022|s
madame-web|Madame Web|2024|s
kraven|Kraven the Hunter|2024|s
howard|Howard the Duck|1986|o
blade|Blade|1998|o
blade-2|Blade II|2002|o
blade-3|Blade: Trinity|2004|o
daredevil-2003|Daredevil|2003|o
elektra|Elektra|2005|o
hulk-2003|Hulk|2003|o
punisher-2004|The Punisher|2004|o
war-zone|Punisher: War Zone|2008|o
ghost-rider|Ghost Rider|2007|o
ghost-rider-2|Ghost Rider: Spirit of Vengeance|2011|o
shield|Agents of S.H.I.E.L.D.|2013|t
agent-carter|Agent Carter|2015|t
daredevil|Daredevil|2015|t
jessica-jones|Jessica Jones|2015|t
luke-cage|Luke Cage|2016|t
iron-fist|Iron Fist|2017|t
defenders|The Defenders|2017|t
punisher|The Punisher|2017|t
inhumans|Inhumans|2017|t
runaways|Runaways|2017|t
cloak-dagger|Cloak & Dagger|2018|t
legion|Legion|2017|t
the-gifted|The Gifted|2017|t
helstrom|Helstrom|2020|t
modok|M.O.D.O.K.|2021|t
hit-monkey|Hit-Monkey|2021|t
moon-girl|Moon Girl and Devil Dinosaur|2023|t
x-men-tas|X-Men: The Animated Series|1992|t
spider-man-tas|Spider-Man: The Animated Series|1994|t
spectacular|The Spectacular Spider-Man|2008|t
spider-noir|Spider-Noir|2026|t`.split('\n').map(l => { const [id, title, year, g] = l.split('|'); return { id, title, year, g } });
