# Content batch 3: audit of the song/theme brackets + new categories.
# EDITS[cid] = {"remove": [...labels], "add": "...block...", "front": [...labels to move to the top, in order]}

EDITS = {
"vgthemes": {"remove": ["Super Mario Galaxy - Gusty Garden"], "add": """
Assassin's Creed II - Ezio's Family
Cyberpunk 2077 - I Really Want to Stay at Your House
Gears of War - Mad World
Call of Duty: Modern Warfare 2 - Main Theme
Marvel's Spider-Man - Main Theme
Ghost of Tsushima - The Way of the Ghost
Plants vs. Zombies - Grasswalk
Geometry Dash - Stereo Madness
"""},
"gamesmore": {"remove": ["Halo - Halo Theme (Mjolnir Mix)", "The Last of Us - The Last of Us (Main Theme)", "Uncharted 2 - Nate's Theme 2.0",
    "Grand Theft Auto San Andreas - Main Theme", "Crash Bandicoot - Main Theme", "Tetris - Korobeiniki", "Undertale - Hopes and Dreams",
    "DOOM Eternal - The Only Thing They Fear Is You", "Sekiro - Isshin, the Sword Saint", "Final Fantasy XIV - Answers",
    "Nier: Automata - Weight of the World", "Overwatch - Main Theme", "Final Fantasy X - To Zanarkand", "Kingdom Hearts II - Sanctuary",
    "Kingdom Hearts - Dearly Beloved", "Persona 4 - Pursuing My True Self", "God of War (2018) - Main Theme", "Minecraft - Sweden",
    "Street Fighter II - Guile's Theme", "Mortal Kombat - Techno Syndrome", "Katana Zero - Katana Zero", "Furi - What We Fight For",
    "Final Fantasy XVI - Find the Flame", "Ico - You Were There"], "add": """
Baldur's Gate 3 - I Want to Live
Sonic Adventure - It Doesn't Matter
Kingdom Hearts III - Don't Think Twice
Persona 5 - Beneath the Mask
Outer Wilds - Travelers
Balatro - Main Theme
Clair Obscur: Expedition 33 - Lumière
Final Fantasy VII - Tifa's Theme
Halo 2 - Blow Me Away
"""},
"finalboss": {"remove": ["Sonic Adventure 2 - Live and Learn (Final)", "Pokémon Black/White - N's Final Battle", "Kid Icarus Uprising - Hades",
    "Super Mario RPG - Culex", "Halo 2 - Blow Me Away"], "add": """
Persona 3 - Battle for Everyone's Souls
Hollow Knight - Sealed Vessel
Final Fantasy X - Seymour Omnis
Super Mario Bros. 3 - Bowser
"""},
"nintendo": {"remove": ["Ice Climber - Stage Theme"], "add": """
Super Mario Bros. 3 - Overworld
Mario Kart Wii - Maple Treeway
Zelda: Breath of the Wild - Hyrule Castle
Super Smash Bros. Brawl - Menu
"""},
"movies": {"remove": ["Up - Married Life", "How to Train Your Dragon - Test Drive", "Spider-Verse - Sunflower", "The Incredibles - Theme",
    "Ratatouille - Le Festin", "Shrek - All Star", "Shrek 2 - Accidentally in Love", "Kung Fu Panda - Oogway Ascends",
    "The Super Mario Bros. Movie - Peaches", "The Lion King - This Land", "Pirates of the Caribbean - The Medallion Calls",
    "Dune - Paul's Dream"], "add": """
Star Wars - Duel of the Fates
Star Wars - Binary Sunset
Schindler's List - Theme
Braveheart - For the Love of a Princess
The Last of the Mohicans - Promentory
Requiem for a Dream - Lux Aeterna
Psycho - The Murder
The Sting - The Entertainer
Edward Scissorhands - Main Titles
Spider-Man (2002) - Main Title
Man of Steel - Flight
Wonder Woman - Wonder Woman's Wrath
Harry Potter - Harry's Wondrous World
Jurassic Park - Welcome to Jurassic Park
"""},
"moviesongs": {"remove": ["Hustle & Flow - It's Hard Out Here for a Pimp", "Jerry Maguire - Secret Garden", "Selena - Dreaming of You",
    "Sleepless in Seattle - When I Fall in Love", "Rocky IV - Hearts on Fire", "Ghostbusters II - On Our Own",
    "Mission: Impossible 2 - Take a Look Around", "Pocahontas - Colors of the Wind (Vanessa Williams)",
    "The Lion King - Can You Feel the Love Tonight (Elton John)", "Toy Story - You've Got a Friend in Me (Randy Newman)",
    "Frozen - Let It Go (Idina Menzel)", "Wicked (2024) - Defying Gravity"], "add": """
Kill Bill - Battle Without Honor or Humanity
Pretty Woman - Oh, Pretty Woman
Risky Business - Old Time Rock and Roll
Stand by Me - Stand by Me
Trainspotting - Born Slippy
Donnie Darko - Mad World
Deadpool & Wolverine - Bye Bye Bye
Napoleon Dynamite - Canned Heat
Back to the Future - Johnny B. Goode
Pitch Perfect - Cups (When I'm Gone)
The Hunger Games: Mockingjay - The Hanging Tree
Mean Girls - Jingle Bell Rock
"""},
"musicals": {"remove": ["Repo! The Genetic Opera - Zydrate Anatomy", "Galavant - Galavant", "Bat Out of Hell - Bat Out of Hell",
    "Starlight Express - Starlight Express", "Footloose (Broadway) - Holding Out for a Hero", "Teen Beach Movie - Surf Crazy",
    "Sunday in the Park with George - Move On", "Encanto - The Family Madrigal", "Mary Poppins - Supercalifragilisticexpialidocious"],
    "front": ["Hamilton - Alexander Hamilton", "Hamilton - My Shot", "Hamilton - You'll Be Back", "Hamilton - The Room Where It Happens"],
    "add": """
Wicked - What Is This Feeling?
Legally Blonde - Omigod You Guys
School of Rock - You're in the Band
A Chorus Line - One
Guys and Dolls - Luck Be a Lady
The Music Man - Seventy-Six Trombones
Epic: The Musical - Warrior of the Mind
Six - Don't Lose Ur Head
"""},
"sitcom": {"add": """
Night Court
Reba
My Wife and Kids
George Lopez
ALF
"""},
"tvthemes": {"remove": ["The Addams Family", "VR Troopers", "Lamb Chop's Play-Along", "Unfabulous"], "add": """
Yellowstone
Sons of Anarchy
Better Call Saul
Psych
Arcane - Enemy
The Witcher - Toss a Coin to Your Witcher
Ted Lasso
Cobra Kai
Survivor
Sesame Street
"""},
"jingles": {"add": """
HeadOn - Apply Directly to the Forehead
Menards - Save Big Money
Subway - Five Dollar Footlong
Bubble Tape - Six Feet of Bubble Gum
Nestlé - N-E-S-T-L-E-S
Oscar Mayer - My Bologna Has a First Name
Alka-Seltzer - Plop Plop Fizz Fizz
Goldfish - The Snack That Smiles Back
Pop-Tarts - Crazy Good
J.G. Wentworth - 877-CASH-NOW
Free Credit Report dot com
"""},
"xmas": {"remove": ["When Love Is Gone", "There's Always Tomorrow"], "add": """
The Muppet Christmas Carol - Scrooge
The Muppet Christmas Carol - Marley and Marley
The Polar Express - The Polar Express
Olaf's Frozen Adventure - When We're Together
SpongeBob SquarePants - Don't Be a Jerk (It's Christmas)
"""},
"cartoon80s": {"remove": ["C.O.P.S.", "Visionaries: Knights of the Magical Light", "Popples", "The Get Along Gang", "Galtar and the Golden Lance",
    "Kissyfur", "Teddy Ruxpin (1987)", "Inhumanoids", "Bionic Six", "The Adventures of the Galaxy Rangers", "Dino-Riders",
    "Saber Rider and the Star Sheriffs", "Defenders of the Earth", "Rambo: The Force of Freedom", "The Littles",
    "Jayce and the Wheeled Warriors", "The Centurions", "Challenge of the GoBots", "The Flintstone Kids", "Fraggle Rock: The Animated Series",
    "ALF: The Animated Series"], "add": """
The Raccoons
The Wuzzles
"""},
"cartoon90s": {"remove": ["Little Bear", "Franklin", "Disney's Doug", "Sabrina: The Animated Series", "Jumanji: The Animated Series",
    "Silver Surfer (1998)", "Histeria!"], "add": """
KaBlam!
Taz-Mania
Life with Louie
The Mask: Animated Series
Men in Black: The Series
Bump in the Night
"""},
"cartoon00s": {"remove": ["Martin Mystery", "Atomic Betty", "Legion of Super Heroes (2006)", "Catscratch", "The Mighty B!", "Mucha Lucha!",
    "Making Fiends", "Juniper Lee", "Yin Yang Yo!", "Class of 3000", "Sidekick", "Time Squad", "Evil Con Carne", "Teacher's Pet",
    "Brandy & Mr. Whiskers", "Whatever Happened to... Robot Jones?"], "add": """
Krypto the Superdog
Winx Club
6teen
Total Drama Island
Pucca
"""},
"nick": {"remove": ["The X's", "Random! Cartoons", "Welcome to the Wayne", "Bunsen Is a Beast", "Pig Goat Banana Cricket", "Robot and Monster",
    "Rabbids Invasion", "The Barbarian and the Troll", "It's Pony", "Planet Sheen", "Mr. Meaty", "Butt-Ugly Martians", "Pelswick",
    "Making Fiends", "Tak and the Power of Juju", "Monsters vs. Aliens (TV series)", "Catscratch", "The Mighty B!"], "add": """
Go, Diego, Go!
Ni Hao, Kai-Lan
Team Umizoomi
Blaze and the Monster Machines
Gullah Gullah Island
Little Bear
Franklin
"""},
"cn": {"remove": ["Mike, Lu & Og", "Sheep in the Big City", "Squirrel Boy", "Victor and Valentino", "Mao Mao: Heroes of Pure Heart", "Robotomy",
    "Level Up", "The Problem Solverz", "Secret Mountain Fort Awesome", "Summer Camp Island", "Sonic Boom", "Beyblade: Metal Fusion",
    "Pokémon: Indigo League"]},
"disney": {"remove": ["Shnookums and Meat Funny Cartoon Show", "Marsupilami (1993)", "Teamo Supremo", "Lloyd in Space", "JoJo's Circus",
    "PB&J Otter", "Stanley", "Rolie Polie Olie", "The Book of Pooh", "Jungle Cubs", "Motorcity"], "add": """
Doc McStuffins
Jake and the Never Land Pirates
The Lion Guard
The Ghost and Molly McGee
Moon Girl and Devil Dinosaur
Bluey
Spidey and His Amazing Friends
"""},
"superhero": {"add": """
Ultimate Spider-Man
Green Lantern: The Animated Series
Ben 10
Kim Possible
"""},
"saturday": {"remove": ["Shazzan"], "add": """
The Jackson 5ive
"""},
"dub": {"remove": ["Funky Cops", "B-Daman", "Mon Colle Knights", "Dinozaurs", "Fighting Foodons", "Flint the Time Detective", "Teknoman",
    "Huntik", "Pokémon Chronicles", "Yu-Gi-Oh! Zexal"], "add": """
Pokémon: Adventures in the Orange Islands
Pokémon: Battle Frontier
Yu Yu Hakusho (English)
Mega Man NT Warrior
Beyblade: Metal Fusion
"""},
"adult": {"add": """
Arcane
Smiling Friends
Inside Job
The Legend of Vox Machina
"""},
"pbs": {"remove": ["Wimzie's House"], "add": """
Bob the Builder
Thomas & Friends
"""},
}

# ---------- new categories ----------
NEW = {}
NEW["cartoon10s"] = ("2010s and 2020s cartoon intros", "theme song intro", """
Adventure Time
Regular Show
The Amazing World of Gumball
Steven Universe
Gravity Falls
Star vs. the Forces of Evil
Wander Over Yonder
Amphibia
The Owl House
Big City Greens
Kiff
Bluey
My Little Pony: Friendship Is Magic
Teen Titans Go!
We Bare Bears
Over the Garden Wall
OK K.O.! Let's Be Heroes
Craig of the Creek
Infinity Train
Clarence
Uncle Grandpa
The Loud House
Harvey Beaks
Rise of the Teenage Mutant Ninja Turtles
Teenage Mutant Ninja Turtles (2012)
The Legend of Korra
Sanjay and Craig
Breadwinners
Fanboy & Chum Chum
T.U.F.F. Puppy
Kung Fu Panda: Legends of Awesomeness
Milo Murphy's Law
Kick Buttowski: Suburban Daredevil
Randy Cunningham: 9th Grade Ninja
Tangled: The Series
DuckTales (2017)
Mickey Mouse (2013)
Hilda
She-Ra and the Princesses of Power
Voltron: Legendary Defender
Trollhunters
Carmen Sandiego (2019)
Kipo and the Age of Wonderbeasts
The Dragon Prince
Young Justice
Generator Rex
ThunderCats (2011)
Scooby-Doo! Mystery Incorporated
Danger Mouse (2015)
Transformers: Prime
Ultimate Spider-Man
Avengers: Earth's Mightiest Heroes
Ninjago
Miraculous: Tales of Ladybug & Cat Noir
Dead End: Paranormal Park
Hamster & Gretel
Moon Girl and Devil Dinosaur
The Ghost and Molly McGee
PAW Patrol
Peppa Pig
Doc McStuffins
Sofia the First
Phineas and Ferb
""")
NEW["cartoonsongs"] = ("Songs from cartoons", "song", """
SpongeBob SquarePants - F.U.N. Song
SpongeBob SquarePants - Ripped Pants
SpongeBob SquarePants - Sweet Victory
SpongeBob SquarePants - Campfire Song Song
SpongeBob SquarePants - The Best Day Ever
SpongeBob SquarePants - Gary's Song
Phineas and Ferb - Gitchee Gitchee Goo
Phineas and Ferb - Squirrels in My Pants
Phineas and Ferb - Busted
Phineas and Ferb - Aglet
Phineas and Ferb - Perry the Platypus Theme
Phineas and Ferb - Doofenshmirtz Evil Incorporated
Adventure Time - Bacon Pancakes
Adventure Time - Everything Stays
Steven Universe - Stronger Than You
Steven Universe - Here Comes a Thought
Steven Universe - Love Like You
Steven Universe: The Movie - Other Friends
The Simpsons - See My Vest
The Simpsons - Monorail Song
The Simpsons - Do the Bartman
Family Guy - Surfin' Bird
South Park - Blame Canada
South Park - Chocolate Salty Balls
Animaniacs - Yakko's World
Animaniacs - Wakko's America
My Little Pony: Friendship Is Magic - Winter Wrap Up
My Little Pony: Friendship Is Magic - Smile Song
Rick and Morty - Get Schwifty
Rick and Morty - Goodbye Moonmen
Bob's Burgers - Bad Stuff Happens in the Bathroom
Avatar: The Last Airbender - Leaves from the Vine
The Amazing World of Gumball - Nobody's a Nobody
Teen Titans Go! - The Night Begins to Shine
Hazbin Hotel - Loser, Baby
Hazbin Hotel - Poison
Arthur - Crazy Bus
Pokémon - Pokérap
Pokémon - 2.B.A. Master
Gravity Falls - Disco Girl
Kim Possible - Naked Mole Rap
Futurama - Robot Hell
Hey Arnold! - Stoop Kid
Rugrats - A Baby's Gotta Do What a Baby's Gotta Do
""")
NEW["dcsongs"] = ("Disney Channel songs", "song", """
Hannah Montana - The Best of Both Worlds
Hannah Montana - Nobody's Perfect
Hannah Montana - He Could Be the One
Hannah Montana: The Movie - The Climb
Hannah Montana: The Movie - Hoedown Throwdown
High School Musical - Breaking Free
High School Musical - We're All in This Together
High School Musical - Start of Something New
High School Musical - Get'cha Head in the Game
High School Musical 2 - Bet on It
High School Musical 2 - What Time Is It
High School Musical 2 - You Are the Music in Me
High School Musical 3 - A Night to Remember
Camp Rock - This Is Me
Camp Rock - We Rock
Camp Rock - Play My Music
The Cheetah Girls - Strut
The Cheetah Girls - Cinderella
Lemonade Mouth - Determinate
Descendants - Rotten to the Core
Descendants 2 - Ways to Be Wicked
Descendants 2 - What's My Name
Zombies - Someday
Teen Beach Movie - Cruisin' for a Bruisin'
Teen Beach Movie - Surf Crazy
Starstruck - Something About the Sunshine
The Lizzie McGuire Movie - What Dreams Are Made Of
Wizards of Waverly Place - Magic
Zenon: Z3 - Supernova Girl
Austin & Ally - Can't Do It Without You
""")
NEW["wrestling"] = ("Wrestling entrance themes", "entrance theme", """
Stone Cold Steve Austin - Glass Shatters
The Rock - If You Smell
The Undertaker - Rest in Peace
John Cena - The Time Is Now
Triple H - The Game
Shawn Michaels - Sexy Boy
Randy Orton - Voices
Edge - Metalingus
Rey Mysterio - Booyaka 619
Kane
Batista - I Walk Alone
Eddie Guerrero - Lie Cheat Steal
Hulk Hogan - Real American
Ric Flair
CM Punk - Cult of Personality
Roman Reigns - Head of the Table
The Shield - Special Op
Bray Wyatt - Live in Fear
The Fiend - Let Me In
Seth Rollins - Visionary
The New Day - New Day, New Way
Becky Lynch - Celtic Invasion
Sasha Banks - Sky's the Limit
Charlotte Flair - Recognition
Trish Stratus - Time to Rock & Roll
Lita - Lovefurypassionenergy
Chris Jericho - Break the Walls Down
Kurt Angle - Medal
D-Generation X - Break It Down
The Hardy Boyz - Loaded
The Dudley Boyz - Turn the Tables
Goldberg - Invasion
nWo - Rockhouse
Randy Savage - Pomp and Circumstance
Ultimate Warrior - Unstoppable
Bret Hart - Hitman
Mr. McMahon - No Chance in Hell
Jeff Hardy - No More Words
Brock Lesnar - Next Big Thing
Daniel Bryan - Flight of the Valkyries
AJ Styles - Phenomenal
Kevin Owens - Fight
Sami Zayn - Worlds Apart
Cody Rhodes - Kingdom
Drew McIntyre - Gallantry
Rhea Ripley - Demon in Your Dreams
Bianca Belair - Watch Me Shine
Christian - At Last
The Miz - I Came to Play
Sheamus - Written in My Face
Shinsuke Nakamura - The Rising Sun
Big Show
Mark Henry
Razor Ramon - Bad Man
Sting
Booker T
Mankind
The Usos
""")
NEW["sports"] = ("Sports TV themes", "theme", """
NBA on NBC - Roundball Rock
NFL on Fox - Theme
Monday Night Football - Heavy Action
Monday Night Football - All My Rowdy Friends
SportsCenter - Theme
Hockey Night in Canada - The Hockey Theme
NFL on CBS - Theme
NBA on TNT - Theme
Olympics - Bugler's Dream
MLB on Fox - Theme
UEFA Champions League - Anthem
ABC's Wide World of Sports - Theme
Sunday Night Football - Waiting All Day for Sunday Night
College GameDay - Theme
March Madness - One Shining Moment
NASCAR on Fox - Theme
Inside the NBA - Theme
NBA on CBS - Theme
Premier League - Theme
X Games - Theme
The Masters - Augusta
NFL Primetime - Theme
ESPN NBA - Theme
Fox NFL Sunday - Theme
""")

NEW_CATS = [
    ("cartoon10s", None, "Cartoons", "yt", {}),
    ("cartoonsongs", None, "Cartoons", "yt", {}),
    ("dcsongs", None, "TV and more", "yt", {}),
    ("wrestling", None, "TV and more", "yt", {}),
    ("sports", None, "TV and more", "yt", {}),
]
UNION_ADD = {"cartoons-every": ["cartoon10s", "cartoonsongs"], "tv-all": ["dcsongs", "wrestling", "sports"]}
CAPS = {"musicals": 4}

ANIME_OPS3 = """
Blue Period|OP1||2021
Trigun Stampede|OP1||2023
Don't Toy with Me, Miss Nagatoro|OP1|r|2021
The Summer Hikaru Died|OP1||2025
Alya Sometimes Hides Her Feelings in Russian|OP1|r|2024
Chobits|OP1|r|2002
Fruits Basket (2001)|OP1|r|2001
Wolf's Rain|OP1||2003
School Rumble|OP1|r|2004
Mushishi|OP1||2005
Nana|OP1|r|2006
Future Diary|OP1||2011
Another|OP1||2012
Yona of the Dawn|OP1||2014
Food Wars!|OP1|s|2015
Kabaneri of the Iron Fortress|OP1||2016
Little Witch Academia|OP1||2017
Zombie Land Saga|OP1|r|2018
Goblin Slayer|OP1||2018
Grand Blue|OP1|r|2018
Blue Box|OP1|rp|2024
The Fragrant Flower Blooms with Dignity|OP1|r|2025
My Hero Academia Season 6|OP1|s|2022
Naruto|OP3|s|2002
Boruto: Naruto Next Generations|OP1|s|2017
Shangri-La Frontier|OP1|i|2023
"""
ANIME_EDS3 = """
Ghost in the Shell: Stand Alone Complex|ED1||2002
Nana|ED1|r|2006
"""

YEARS3 = {"Bluey": 2018, "Hilda": 2018, "She-Ra and the Princesses of Power": 2018, "Voltron: Legendary Defender": 2016, "Trollhunters": 2016,
    "Carmen Sandiego (2019)": 2019, "Kipo and the Age of Wonderbeasts": 2020, "The Dragon Prince": 2018, "Scooby-Doo! Mystery Incorporated": 2010,
    "Danger Mouse (2015)": 2015, "Transformers: Prime": 2010, "Ultimate Spider-Man": 2012, "Ninjago": 2011,
    "Miraculous: Tales of Ladybug & Cat Noir": 2015, "Dead End: Paranormal Park": 2022, "Hamster & Gretel": 2022,
    "Moon Girl and Devil Dinosaur": 2023, "The Ghost and Molly McGee": 2021, "PAW Patrol": 2013, "Peppa Pig": 2004, "Doc McStuffins": 2012,
    "My Little Pony: Friendship Is Magic": 2010, "Jake and the Never Land Pirates": 2011, "The Lion Guard": 2016,
    "Spidey and His Amazing Friends": 2021, "Green Lantern: The Animated Series": 2011, "Krypto the Superdog": 2005, "Winx Club": 2004,
    "6teen": 2004, "Total Drama Island": 2007, "Pucca": 2006, "Go, Diego, Go!": 2005, "Ni Hao, Kai-Lan": 2008, "Team Umizoomi": 2010,
    "Blaze and the Monster Machines": 2014, "Gullah Gullah Island": 1994, "Little Bear": 1995, "Franklin": 1997, "KaBlam!": 1996,
    "Taz-Mania": 1991, "Life with Louie": 1995, "The Mask: Animated Series": 1995, "Men in Black: The Series": 1997, "Bump in the Night": 1994,
    "The Raccoons": 1985, "The Wuzzles": 1985, "The Jackson 5ive": 1971, "Arcane": 2021, "Smiling Friends": 2020, "Inside Job": 2021,
    "The Legend of Vox Machina": 2022, "Bob the Builder": 1999, "Thomas & Friends": 1984, "Night Court": 1984, "Reba": 2001,
    "My Wife and Kids": 2001, "George Lopez": 2002, "ALF": 1986, "Yellowstone": 2018, "Sons of Anarchy": 2008, "Better Call Saul": 2015,
    "Psych": 2006, "The Witcher": 2019, "Ted Lasso": 2020, "Cobra Kai": 2018, "Survivor": 2000, "Sesame Street": 1969,
    "Pokémon: Adventures in the Orange Islands": 1999, "Pokémon: Battle Frontier": 2006, "Yu Yu Hakusho (English)": 2002,
    "Mega Man NT Warrior": 2002, "Beyblade: Metal Fusion": 2009}


def _label(line):
    return line.split("|")[0].strip()


def apply(YT, CATEGORIES, YEARS):
    for cid, e in EDITS.items():
        name, suf, block = YT[cid]
        lines = [l.strip() for l in block.strip().splitlines() if l.strip()]
        rm = set(e.get("remove", []))
        missing = rm - {_label(l) for l in lines}
        assert not missing, (cid, missing)
        lines = [l for l in lines if _label(l) not in rm]
        have = {_label(l) for l in lines}
        lines += [l.strip() for l in e.get("add", "").strip().splitlines() if l.strip() and _label(l) not in have]
        front = e.get("front", [])
        if front:
            lines = [l for f in front for l in lines if _label(l) == f] + [l for l in lines if _label(l) not in front]
        YT[cid] = (name, suf, "\n" + "\n".join(lines) + "\n")
    YT.update(NEW)
    out = []
    for c in CATEGORIES:
        cid, nm, grp, kind, p = c
        if cid in UNION_ADD:
            p = {**p, "of": list(p["of"]) + UNION_ADD[cid]}
        if cid in CAPS:
            p = {**p, "cap": CAPS[cid]}
        out.append((cid, nm, grp, kind, p))
    # new categories go right after the last existing one in their group
    for nc in NEW_CATS:
        idx = max(i for i, c in enumerate(out) if c[2] == nc[2])
        out.insert(idx + 1, nc)
    for k, v in YEARS3.items():
        YEARS.setdefault(k, v)
    return out
