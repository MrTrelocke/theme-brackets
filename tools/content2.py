"""Content batch 2: more anime themes, new music categories, big unions.
Anime lines: Display|SLUG|tags|year     (tags: s shonen, m mecha, i isekai, p sports, r romcom/slice-of-life)
YT lines:    Media - Title | optional search query
"""

ANIME_OPS_MORE = """
Attack on Titan|OP2|s|2013
Attack on Titan Season 3|OP1|s|2018
Tokyo Ghoul √A|OP1||2015|Tokyo Ghoul Root A opening Munou creditless
Tokyo Ghoul:re|OP1||2018
Demon Slayer: Swordsmith Village Arc|OP1|s|2023
Demon Slayer: Hashira Training Arc|OP1|s|2024
Spy x Family Season 2|OP1|r|2023|Spy x Family season 2 opening Kura Kura Ado creditless
Mob Psycho 100 III|OP1|s|2022
One Punch Man Season 2|OP1|s|2019
Steins;Gate 0|OP1||2018
Code Geass|OP2|m|2006
Code Geass R2|OP2|m|2008
Hunter x Hunter (1999)|OP1|s|1999
My Hero Academia|OP2|s|2016
My Hero Academia Season 2|OP2|s|2017
My Hero Academia Season 3|OP2|s|2018
My Hero Academia Season 4|OP1|s|2019
My Hero Academia Season 5|OP1|s|2021
JoJo's Bizarre Adventure: Stardust Crusaders|OP2|s|2014
JoJo's Bizarre Adventure: Diamond Is Unbreakable|OP2|s|2016
JoJo's Bizarre Adventure: Diamond Is Unbreakable|OP3|s|2016
JoJo's Bizarre Adventure: Golden Wind|OP2|s|2018
JoJo's Bizarre Adventure: Stone Ocean|OP1|s|2021
Sword Art Online|OP2|i|2012
Sword Art Online: Alicization|OP1|i|2018
Fate/Zero|OP2||2011
Fate/stay night: Unlimited Blade Works|OP1||2014
Sailor Moon Crystal|OP1||2014
Cardcaptor Sakura|OP2||1998
Digimon Adventure 02|OP1||2000
Rurouni Kenshin|OP2|s|1996
Inuyasha|OP3|s|2000
Inuyasha|OP4|s|2000
Haikyu!!|OP2|p|2014
Toradora!|OP2|r|2008
Clannad After Story|OP1|r|2008
K-On!!|OP1|r|2010
Gintama|OP2|s|2006
Gintama|OP5|s|2006
Ghost in the Shell: S.A.C. 2nd GIG|OP1||2004
Mobile Suit Gundam 00|OP2|m|2007
Mobile Suit Gundam SEED|OP2|m|2002
Mobile Suit Gundam SEED Destiny|OP2|m|2004
Mobile Suit Gundam: The Witch from Mercury|OP2|m|2022
Mobile Suit Gundam Unicorn RE:0096|OP1|m|2016
Gundam Build Fighters|OP1|m|2013
86 Eighty-Six|OP2|m|2021
Kill la Kill|OP2||2013
Vinland Saga|OP2|s|2019
Vinland Saga Season 2|OP1|s|2023
Dr. Stone|OP2|s|2019
Fire Force|OP2|s|2019
Psycho-Pass|OP2||2012
Noragami Aragoto|OP1|s|2015
Frieren: Beyond Journey's End|OP2||2023
Dandadan Season 2|OP1|s|2025
Solo Leveling Season 2|OP1|s|2025
Blue Lock|OP2|p|2022
Overlord III|OP1|i|2018
Made in Abyss: The Golden City of the Scorching Sun|OP1||2022
Kuroko's Basketball|OP2|p|2012
Hajime no Ippo: New Challenger|OP1|p|2009
Free! Eternal Summer|OP1|p|2014
Assassination Classroom Season 2|OP1|s|2016
Fruits Basket Season 2|OP1|r|2020
Fairy Tail|OP15|s|2009
Soul Eater|OP2|s|2008
Blue Exorcist|OP2|s|2011
D.Gray-man|OP2|s|2006
Black Clover|OP13|s|2017
Magi: The Kingdom of Magic|OP1|s|2013
The Seven Deadly Sins|OP2|s|2014
Mashle|OP1|s|2023
Durarara!!|OP2||2010
Banana Fish|OP2||2018
The Quintessential Quintuplets Season 2|OP1|r|2021
Nisemonogatari|OP1||2012
Fullmetal Alchemist (2003)|OP2|s|2003
Naruto|OP2|s|2002
Naruto|OP5|s|2002
Naruto Shippuden|OP1|s|2007
Naruto Shippuden|OP5|s|2007
One Piece|OP20|s|1999
Bleach|OP6|s|2004
Dragon Ball Z|OP2|s|1989
Dragon Ball Super|OP1|s|2015
FLCL|OP1||2000
Ergo Proxy|OP1||2006
Paranoia Agent|OP1||2004
Monster|OP1||2004
Berserk (1997)|OP1||1997
Yu-Gi-Oh! Duel Monsters|OP1|s|2000
Shaman King (2001)|OP1|s|2001
Hellsing|OP1||2001
Eden of the East|OP1||2009
A Certain Scientific Railgun|OP1||2009
A Certain Magical Index|OP1||2008
Shakugan no Shana|OP1||2005
Darker than Black|OP1||2007
Claymore|OP1|s|2007
Bakuman|OP1||2010
The Devil Is a Part-Timer!|OP1|i|2013
Charlotte|OP1||2015
Land of the Lustrous|OP1||2017
Golden Kamuy|OP1||2018
Carole & Tuesday|OP1||2019
Wonder Egg Priority|OP1||2021
Bungo Stray Dogs|OP1||2016
Classroom of the Elite|OP1||2017
Toilet-Bound Hanako-kun|OP1||2020
Ya Boy Kongming!|OP1||2022
Summer Time Rendering|OP1||2022
Undead Unluck|OP1|s|2023
The Apothecary Diaries|OP1||2023
Delicious in Dungeon|OP1||2024
Sakamoto Days|OP1|s|2025
The Dangers in My Heart|OP1|r|2023
Wind Breaker|OP1|s|2024
Gachiakuta|OP1|s|2025
My Happy Marriage|OP1|r|2023
Heavenly Delusion|OP1||2023
The Eminence in Shadow|OP1|i|2022
Vivy: Fluorite Eye's Song|OP1||2021
Akudama Drive|OP1||2020
Great Pretender|OP1||2020
The God of High School|OP1|s|2020
Tower of God|OP1|s|2020
Black Butler|OP1||2008
Ajin|OP1||2016
Is It Wrong to Try to Pick Up Girls in a Dungeon?|OP1|i|2015
Tsukimichi: Moonlit Fantasy|OP1|i|2021
Dragon Quest: The Adventure of Dai|OP1|s|2020
Hikaru no Go|OP1|p|2001
Baby Steps|OP1|p|2014
Welcome to the Ballroom|OP1|p|2017
Tsurune|OP1|p|2018
Big Windup!|OP1|p|2007
Uma Musume: Pretty Derby|OP1|p|2018
Golden Time|OP1|r|2013
My Teen Romantic Comedy SNAFU|OP1|r|2013
Rent-a-Girlfriend|OP1|r|2020
Tonikawa: Over the Moon for You|OP1|r|2020
The Pet Girl of Sakurasou|OP1|r|2012
Love, Chunibyo & Other Delusions|OP1|r|2012
Snow White with the Red Hair|OP1|r|2015
Maid Sama!|OP1|r|2010
Hinamatsuri|OP1|r|2018
Daily Lives of High School Boys|OP1|r|2012
Gabriel DropOut|OP1|r|2017
Miss Kobayashi's Dragon Maid|OP1|r|2017
A Place Further Than the Universe|OP1|r|2018
The Disastrous Life of Saiki K.|OP1|r|2016
Shirobako|OP1|r|2014
Spice and Wolf|OP1|r|2008
Sound! Euphonium|OP1|r|2015
RahXephon|OP1|m|2002
Martian Successor Nadesico|OP1|m|1996
Mazinger Z|OP1|m|1972
Voltes V|OP1|m|1977
Patlabor|OP1|m|1989
Valvrave the Liberator|OP1|m|2013
SSSS.Gridman|OP1|m|2018
Fafner in the Azure|OP1|m|2004
Genesis of Aquarion|OP1|m|2005
Macross Delta|OP1|m|2016|Macross Delta opening Ikenai Borderline Walkure
Macross 7|OP1|m|1994
Lupin the Third Part II|OP1||1977
Galaxy Express 999|OP1||1978
Space Battleship Yamato|OP1|m|1974
City Hunter|OP1||1987
Fist of the North Star|OP1|s|1984
Saint Seiya|OP1|s|1986
Dr. Slump|OP1||1981
Touch|OP1|p|1985|Touch 1985 anime opening Yoshimi Iwasaki
Kimagure Orange Road|OP1|r|1987
Ranma ½|OP1|r|1989
Urusei Yatsura|OP1|r|1981
Doraemon|OP1||1979
Slayers|OP1||1995
Magic Knight Rayearth|OP1||1994
Revolutionary Girl Utena|OP1||1997
Marmalade Boy|OP1|r|1994
Outlaw Star|OP1||1998
Tenchi Muyo!|OP1||1992
Nadia: The Secret of Blue Water|OP1||1990
Fushigi Yuugi|OP1||1995
"""

ANIME_EDS_MORE = """
FLCL|ED1||2000|FLCL ending Ride on Shooting Star the pillows
Ergo Proxy|ED1||2006
Death Note|ED2|s|2006
Jujutsu Kaisen|ED2|s|2020
Jujutsu Kaisen Season 2|ED1|s|2023|Jujutsu Kaisen season 2 ending Akari Soushi Sakiyama
Demon Slayer: Entertainment District Arc|ED1|s|2021
Spy x Family|ED2|r|2022
Kaguya-sama: Love Is War Season 2|ED1|r|2020|Kaguya-sama wa Kokurasetai season 2 ending creditless
Kaguya-sama: Love Is War Ultra Romantic|ED1|r|2022|Kaguya-sama Ultra Romantic ending creditless
Clannad After Story|ED1|r|2008
Dragon Ball GT|ED1|s|1996
Rurouni Kenshin|ED1|s|1996
Slam Dunk|ED1|p|1993
Hellsing|ED1||2001
Black Lagoon|ED1||2006
Darker than Black|ED1||2007
Your Lie in April|ED2|r|2014
Parasyte|ED1||2014
Noragami|ED1|s|2014
Lycoris Recoil|ED1||2022
Horimiya|ED1|r|2021
Rascal Does Not Dream of Bunny Girl Senpai|ED1|r|2018
My Dress-Up Darling|ED1|r|2022
Komi Can't Communicate|ED1|r|2021
Laid-Back Camp|ED1|r|2018
Non Non Biyori|ED1|r|2013
Hyouka|ED1|r|2012
A Place Further Than the Universe|ED1|r|2018
Ranking of Kings|ED1||2021
Akame ga Kill!|ED1|s|2014
No Game No Life|ED1|i|2014
Overlord|ED1|i|2015
That Time I Got Reincarnated as a Slime|ED1|i|2018
Mushoku Tensei|ED1|i|2021
The Rising of the Shield Hero|ED1|i|2019
The Saga of Tanya the Evil|ED1|i|2017
Hell's Paradise|ED1|s|2023
Kuroko's Basketball|ED1|p|2012
Yuri!!! on Ice|ED1|p|2016
Free!|ED1|p|2013
Blue Lock|ED1|p|2022
Megalobox|ED1|p|2018
Assassination Classroom|ED1|s|2015
Ouran High School Host Club|ED1|r|2006
Fairy Tail|ED1|s|2009|Fairy Tail ending 1 Kanpeki Gu no Ne
Soul Eater|ED1|s|2008
Blue Exorcist|ED1|s|2011
D.Gray-man|ED1|s|2006
Black Clover|ED1|s|2017
The Seven Deadly Sins|ED1|s|2014
Baccano!|ED1||2007
Elfen Lied|ED1||2004
Higurashi: When They Cry|ED1||2006
Guilty Crown|ED1||2011
Banana Fish|ED1||2018
Dorohedoro|ED1||2020
Zom 100|ED1||2023
Kaiju No. 8|ED1|s|2024
Dandadan|ED1|s|2024
Solo Leveling|ED1|s|2024
The Apothecary Diaries|ED1||2023
Delicious in Dungeon|ED1||2024
Mashle|ED1|s|2023
Cardcaptor Sakura|ED1||1998
Digimon Adventure|ED1||1999
Mobile Suit Gundam 00|ED1|m|2007
Mobile Suit Gundam SEED|ED1|m|2002
Mobile Suit Gundam: Iron-Blooded Orphans|ED1|m|2015
Mobile Suit Gundam: The Witch from Mercury|ED1|m|2022
Eureka Seven|ED1|m|2005
Space Dandy|ED1||2014
Kekkai Sensen|ED1||2015
Death Parade|ED1||2015
Attack on Titan Season 2|ED1|s|2017
Attack on Titan Season 3|ED1|s|2018
Attack on Titan: The Final Season|ED1|s|2020
Fullmetal Alchemist: Brotherhood|ED2|s|2009
JoJo's Bizarre Adventure: Diamond Is Unbreakable|ED1|s|2016
Wolf's Rain|ED1||2003
Samurai 7|ED1||2004
Code Geass R2|ED1|m|2008
Toradora!|ED2|r|2008
K-On!!|ED1|r|2010
Mob Psycho 100 II|ED1|s|2019
"""

# ---------- YouTube categories ----------
YT2 = {}

YT2["gamesmore"] = ("Game music: more classics", "OST", """
Final Fantasy VII - Aerith's Theme
Final Fantasy VII - Those Who Fight
Final Fantasy VIII - Liberi Fatali
Final Fantasy IX - Melodies of Life
Final Fantasy X - To Zanarkand
Final Fantasy X - Suteki da ne
Final Fantasy XIV - Answers
Final Fantasy XVI - Find the Flame
Kingdom Hearts - Simple and Clean
Kingdom Hearts II - Sanctuary
Kingdom Hearts - Dearly Beloved
Chrono Trigger - Corridors of Time
Chrono Cross - Scars of Time
Xenogears - Small Two of Pieces
Persona 3 - Burn My Dread
Persona 3 - Mass Destruction
Persona 4 - Pursuing My True Self
Persona 5 - Life Will Change
Persona 5 - Last Surprise
Silent Hill 2 - Promise (Reprise)
Silent Hill 2 - Theme of Laura
Resident Evil 4 - Serenity (Save Room)
Metal Gear Solid 3 - Snake Eater
Metal Gear Solid 2 - Main Theme
Halo - Halo Theme (Mjolnir Mix)
Halo 3 - Finish the Fight
Mass Effect 2 - Suicide Mission
Skyrim - Secunda
Oblivion - Reign of the Septims
Morrowind - Nerevar Rising
Fallout 4 - Main Theme
The Witcher 3 - The Wolven Storm
The Witcher 3 - Silver for Monsters
Red Dead Redemption 2 - That's the Way It Is
Red Dead Redemption 2 - Unshaken
Journey - Apotheosis
Shadow of the Colossus - The Opened Way
Ico - You Were There
Okami - The Sun Rises
God of War (2018) - Main Theme
The Last of Us - The Last of Us (Main Theme)
Uncharted 2 - Nate's Theme 2.0
Bioshock Infinite - Will the Circle Be Unbroken
Portal 2 - Want You Gone
Half-Life 2 - Triage at Dawn
Team Fortress 2 - Main Theme
Minecraft - Sweden
Minecraft - Wet Hands
Terraria - Overworld Day
Stardew Valley - Spring (It's a Big World Outside)
Celeste - Resurrections
Hollow Knight - City of Tears
Hades - Good Riddance
Cuphead - Floral Fury
Undertale - Hopes and Dreams
Undertale - Spider Dance
Deltarune - Rude Buster
Deltarune - Big Shot
Hotline Miami - Hydrogen
Katana Zero - Katana Zero
DOOM (2016) - BFG Division
DOOM Eternal - The Only Thing They Fear Is You
Furi - What We Fight For
Nier: Automata - Weight of the World
Nier - Song of the Ancients
Dark Souls III - Soul of Cinder
Bloodborne - Lady Maria of the Astral Clocktower
Elden Ring - Godrick the Grafted
Elden Ring - Malenia, Blade of Miquella
Sekiro - Isshin, the Sword Saint
Devil May Cry 5 - Devil Trigger
Devil May Cry 5 - Bury the Light
Bayonetta - Fly Me to the Moon (Climax Mix)
Sonic Adventure - Open Your Heart
Sonic Adventure 2 - Escape from the City
Sonic Generations - Rooftop Run
Sonic Mania - Studiopolis Zone
Crash Bandicoot - Main Theme
Spyro the Dragon - Dark Hollow
Jak and Daxter - Main Theme
Ratchet & Clank - Metropolis
Kingdom Hearts - Traverse Town
Street Fighter II - Guile's Theme
Street Fighter III - Third Strike Theme
Tekken 3 - Eddy's Theme
Mortal Kombat - Techno Syndrome
Guilty Gear Strive - Smell of the Game
Street Fighter 6 - Main Theme
Tony Hawk's Pro Skater 2 - Superman (Goldfinger)
Jet Set Radio - Humming the Bassline
Need for Speed Most Wanted - Riders on the Storm (Fredwreck Remix)
Grand Theft Auto IV - Soviet Connection
Grand Theft Auto San Andreas - Main Theme
Castlevania - Vampire Killer
Castlevania: Symphony of the Night - Dracula's Castle
Mega Man 2 - Dr. Wily's Castle
Mega Man X - Storm Eagle
Contra - Jungle Theme
Tetris - Korobeiniki
Pac-Man - Intro
Street Fighter II - Ken's Theme
Overwatch - Main Theme
League of Legends - Legends Never Die
Genshin Impact - Liyue
Final Fantasy XV - Somnus
Octopath Traveler - Main Theme
""")

YT2["pixar"] = ("Pixar, DreamWorks and animated movie songs", "song", """
Toy Story - You've Got a Friend in Me
Toy Story 2 - When She Loved Me
Toy Story 3 - We Belong Together
Cars - Life Is a Highway
Cars - Real Gone
Monsters, Inc. - If I Didn't Have You
Up - Married Life
Coco - Remember Me
Coco - Un Poco Loco
Ratatouille - Le Festin
Inside Out - Bundle of Joy
The Incredibles - The Incredits
Finding Nemo - Nemo Egg (Main Title)
WALL-E - Define Dancing
Brave - Touch the Sky
Luca - Luca (Main Theme)
Turning Red - Nobody Like U
Elemental - Steal the Show
Encanto - We Don't Talk About Bruno
Encanto - Surface Pressure
Moana - How Far I'll Go
Moana - You're Welcome
Moana - Shiny
Frozen II - Into the Unknown
Frozen II - Show Yourself
Tangled - I See the Light
Zootopia - Try Everything
Wish - This Wish
Big Hero 6 - Immortals
Wreck-It Ralph - When Can I See You Again
Bolt - I Thought I Lost You
Lilo & Stitch - Hawaiian Roller Coaster Ride
Treasure Planet - I'm Still Here
Atlantis: The Lost Empire - Where the Dream Takes You
Shrek - All Star
Shrek - Hallelujah
Shrek - I'm a Believer
Shrek 2 - Accidentally in Love
Shrek 2 - Holding Out for a Hero
Shrek the Third - Live and Let Die
Madagascar - I Like to Move It
Kung Fu Panda - Kung Fu Fighting
How to Train Your Dragon - Test Drive
How to Train Your Dragon 2 - For the Dancing and the Dreaming
Spirit: Stallion of the Cimarron - Here I Am
The Prince of Egypt - When You Believe
The Prince of Egypt - Deliver Us
The Road to El Dorado - Someday Out of the Blue
Trolls - Can't Stop the Feeling!
Sing - I'm Still Standing
Bee Movie - Here Comes the Sun
Despicable Me 2 - Happy
Despicable Me - Prettiest Girl
Minions - Banana Song
Ice Age - Main Theme | Ice Age 2002 soundtrack main theme John Powell
Rio - Real in Rio
Happy Feet - Boogie Wonderland
Anastasia - Journey to the Past
Anastasia - Once Upon a December
Quest for Camelot - Looking Through Your Eyes
The Swan Princess - Far Longer Than Forever
Thumbelina - Let Me Be Your Wings
An American Tail - Somewhere Out There
The Land Before Time - If We Hold On Together
All Dogs Go to Heaven - Love Survives
Space Jam - I Believe I Can Fly
Space Jam - Space Jam
The Iron Giant - Main Theme
Spider-Man: Into the Spider-Verse - Sunflower
Spider-Man: Into the Spider-Verse - What's Up Danger
KPop Demon Hunters - Golden
KPop Demon Hunters - Soda Pop
KPop Demon Hunters - Your Idol
The Super Mario Bros. Movie - Peaches
Over the Hedge - Still
Hotel Transylvania - Zing
Megamind - Highway to Hell
The SpongeBob SquarePants Movie - Goofy Goober Rock
The Emperor's New Groove - Perfect World
""")

YT2["moviesongs"] = ("Movie soundtrack hits", "", """
Top Gun - Danger Zone | Kenny Loggins Danger Zone
Top Gun - Take My Breath Away | Berlin Take My Breath Away
Footloose - Footloose | Kenny Loggins Footloose
Flashdance - What a Feeling | Irene Cara What a Feeling
Fame - Fame | Irene Cara Fame
Ghostbusters - Ghostbusters | Ray Parker Jr Ghostbusters
Rocky III - Eye of the Tiger | Survivor Eye of the Tiger
Rocky IV - Hearts on Fire | John Cafferty Hearts on Fire
The Karate Kid - You're the Best | Joe Esposito You're the Best
The Breakfast Club - Don't You (Forget About Me) | Simple Minds Don't You Forget About Me
Back to the Future - The Power of Love | Huey Lewis The Power of Love
Dirty Dancing - (I've Had) The Time of My Life | Time of My Life Dirty Dancing
Dirty Dancing - Hungry Eyes | Eric Carmen Hungry Eyes
Ferris Bueller's Day Off - Twist and Shout
Beverly Hills Cop - Axel F | Harold Faltermeyer Axel F
Purple Rain - Purple Rain | Prince Purple Rain
Pretty in Pink - If You Leave | OMD If You Leave
Say Anything - In Your Eyes | Peter Gabriel In Your Eyes
The NeverEnding Story - The NeverEnding Story | Limahl NeverEnding Story
Labyrinth - Magic Dance | David Bowie Magic Dance
Ghostbusters II - On Our Own | Bobby Brown On Our Own
The Bodyguard - I Will Always Love You | Whitney Houston I Will Always Love You
Titanic - My Heart Will Go On | Celine Dion My Heart Will Go On
Armageddon - I Don't Want to Miss a Thing | Aerosmith I Don't Want to Miss a Thing
Men in Black - Men in Black | Will Smith Men in Black
Wild Wild West - Wild Wild West | Will Smith Wild Wild West
Space Jam - I Believe I Can Fly | R Kelly I Believe I Can Fly
Robin Hood: Prince of Thieves - (Everything I Do) I Do It for You
Wayne's World - Bohemian Rhapsody | Bohemian Rhapsody Wayne's World
Pulp Fiction - Misirlou | Dick Dale Misirlou
Reservoir Dogs - Stuck in the Middle with You
Clueless - Kids in America
10 Things I Hate About You - Can't Take My Eyes Off You
Romeo + Juliet - Kissing You | Des'ree Kissing You
Coyote Ugly - Can't Fight the Moonlight
Mission: Impossible 2 - Take a Look Around | Limp Bizkit Take a Look Around
The Matrix - Clubbed to Death
Mortal Kombat - Techno Syndrome
Spider-Man - Hero | Chad Kroeger Hero
Batman Forever - Kiss from a Rose | Seal Kiss from a Rose
Pocahontas - Colors of the Wind (Vanessa Williams) | Vanessa Williams Colors of the Wind
Shrek - All Star | Smash Mouth All Star
8 Mile - Lose Yourself | Eminem Lose Yourself
Hustle & Flow - It's Hard Out Here for a Pimp
Twilight - Decode | Paramore Decode
Twilight - Supermassive Black Hole | Muse Supermassive Black Hole
Fast & Furious - Tokyo Drift | Teriyaki Boyz Tokyo Drift
Furious 7 - See You Again | Wiz Khalifa See You Again
Despicable Me 2 - Happy | Pharrell Happy
Frozen - Let It Go (Idina Menzel) | Let It Go Idina Menzel Frozen official lyric video
Skyfall - Skyfall | Adele Skyfall
Goldfinger - Goldfinger | Shirley Bassey Goldfinger
Live and Let Die - Live and Let Die | Paul McCartney Live and Let Die
A View to a Kill - A View to a Kill | Duran Duran A View to a Kill
GoldenEye - GoldenEye | Tina Turner GoldenEye
No Time to Die - No Time to Die | Billie Eilish No Time to Die
Fifty Shades of Grey - Love Me like You Do
A Star Is Born - Shallow | Lady Gaga Shallow
The Greatest Showman - This Is Me
The Greatest Showman - The Greatest Show
The Greatest Showman - Rewrite the Stars
La La Land - City of Stars
La La Land - Another Day of Sun
Guardians of the Galaxy - Hooked on a Feeling
Guardians of the Galaxy - Come and Get Your Love
Guardians of the Galaxy Vol. 2 - Mr. Blue Sky
Suicide Squad - Heathens | twenty one pilots Heathens
Black Panther - All the Stars | Kendrick Lamar SZA All the Stars
Spider-Man: Into the Spider-Verse - Sunflower | Post Malone Sunflower
Barbie - What Was I Made For? | Billie Eilish What Was I Made For
Barbie - I'm Just Ken | Ryan Gosling I'm Just Ken
Barbie - Dance the Night | Dua Lipa Dance the Night
Top Gun: Maverick - Hold My Hand | Lady Gaga Hold My Hand
Wicked (2024) - Defying Gravity | Cynthia Erivo Defying Gravity Wicked movie
Saturday Night Fever - Stayin' Alive | Bee Gees Stayin Alive
Grease - You're the One That I Want
Grease - Greased Lightnin'
The Lion King - Can You Feel the Love Tonight (Elton John) | Elton John Can You Feel the Love Tonight
Toy Story - You've Got a Friend in Me (Randy Newman) | Randy Newman You've Got a Friend in Me
Selena - Dreaming of You
Jerry Maguire - Secret Garden | Bruce Springsteen Secret Garden
The Graduate - Mrs. Robinson | Simon and Garfunkel Mrs Robinson
Easy Rider - Born to Be Wild | Steppenwolf Born to Be Wild
Butch Cassidy and the Sundance Kid - Raindrops Keep Fallin' on My Head
Breakfast at Tiffany's - Moon River | Audrey Hepburn Moon River
The Wizard of Oz - Over the Rainbow | Judy Garland Over the Rainbow
Ghost - Unchained Melody | Righteous Brothers Unchained Melody
Sleepless in Seattle - When I Fall in Love
Forrest Gump - Fortunate Son
""")

YT2["musicals"] = ("Broadway and movie musicals", "", """
Hamilton - My Shot
Hamilton - Alexander Hamilton
Hamilton - The Room Where It Happens
Hamilton - Satisfied
Hamilton - Wait for It
Hamilton - Non-Stop
Hamilton - You'll Be Back
Wicked - Defying Gravity
Wicked - Popular
Wicked - The Wizard and I
Wicked - For Good
Les Misérables - Do You Hear the People Sing?
Les Misérables - I Dreamed a Dream
Les Misérables - One Day More
Les Misérables - On My Own
The Phantom of the Opera - The Phantom of the Opera
The Phantom of the Opera - Music of the Night
The Phantom of the Opera - All I Ask of You
Rent - Seasons of Love
Rent - La Vie Boheme
Dear Evan Hansen - Waving Through a Window
Dear Evan Hansen - You Will Be Found
Hadestown - Wait for Me
Hadestown - Way Down Hadestown
Six - Six
Six - Ex-Wives | Six the musical Ex-Wives
Heathers - Candy Store
Heathers - Seventeen
Be More Chill - Michael in the Bathroom
Mean Girls - Revenge Party
The Book of Mormon - Hello!
The Book of Mormon - I Believe
Avenue Q - It Sucks to Be Me
Little Shop of Horrors - Suddenly Seymour
Little Shop of Horrors - Feed Me (Git It)
The Rocky Horror Picture Show - Time Warp
Grease - Summer Nights
Grease - You're the One That I Want
Hairspray - You Can't Stop the Beat
Hairspray - Good Morning Baltimore
Chicago - All That Jazz
Chicago - Cell Block Tango
Cabaret - Cabaret
Cabaret - Willkommen
West Side Story - America
West Side Story - Tonight
West Side Story - Somewhere
The Sound of Music - My Favorite Things
The Sound of Music - Do-Re-Mi
The Sound of Music - Climb Ev'ry Mountain
My Fair Lady - I Could Have Danced All Night
Fiddler on the Roof - If I Were a Rich Man
Fiddler on the Roof - Tradition
Oklahoma! - Oh, What a Beautiful Mornin'
Oklahoma! - Oklahoma!
Annie - Tomorrow
Annie - It's the Hard Knock Life
Mamma Mia! - Mamma Mia
Mamma Mia! - Dancing Queen
Jesus Christ Superstar - Superstar
Jesus Christ Superstar - Gethsemane
Evita - Don't Cry for Me Argentina
Cats - Memory
Joseph and the Amazing Technicolor Dreamcoat - Any Dream Will Do
Sweeney Todd - The Worst Pies in London
Sweeney Todd - A Little Priest
Into the Woods - Into the Woods
Into the Woods - Agony
Company - Being Alive
Sunday in the Park with George - Move On
Spring Awakening - Mama Who Bore Me
Next to Normal - I'm Alive
In the Heights - In the Heights
In the Heights - 96,000
Beetlejuice - Say My Name
Beetlejuice - Dead Mom
Waitress - She Used to Be Mine
Kinky Boots - Raise You Up
The Lion King (Broadway) - Circle of Life
Aladdin (Broadway) - Friend Like Me
Frozen (Broadway) - Monster
The Greatest Showman - This Is Me
The Greatest Showman - A Million Dreams
La La Land - City of Stars
Moulin Rouge! - Lady Marmalade
Moulin Rouge! - Come What May
Moulin Rouge! - Elephant Love Medley
Singin' in the Rain - Singin' in the Rain
The Wizard of Oz - Over the Rainbow
The Wizard of Oz - We're Off to See the Wizard
Mary Poppins - Supercalifragilisticexpialidocious
Willy Wonka & the Chocolate Factory - Pure Imagination
Chitty Chitty Bang Bang - Chitty Chitty Bang Bang
Newsies - Seize the Day
Newsies - Santa Fe
High School Musical - Breaking Free
High School Musical - We're All in This Together
High School Musical 2 - Bet on It
Camp Rock - This Is Me
Teen Beach Movie - Surf Crazy
Descendants - Rotten to the Core
Repo! The Genetic Opera - Zydrate Anatomy
Dr. Horrible's Sing-Along Blog - Brand New Day
Galavant - Galavant
Encanto - The Family Madrigal
Tick, Tick... Boom! - 30/90
Matilda - Revolting Children
Matilda - Naughty
Bat Out of Hell - Bat Out of Hell
Starlight Express - Starlight Express
Footloose (Broadway) - Holding Out for a Hero
""")

YT2["tvthemes"] = ("TV drama, game show and classic TV themes", "theme song intro", """
Game of Thrones
Breaking Bad
Stranger Things
The X-Files
Twin Peaks
The Sopranos | The Sopranos opening Woke Up This Morning
Mad Men
Westworld
The Twilight Zone
Star Trek: The Next Generation
Star Trek (1966)
Doctor Who
Battlestar Galactica (2004)
Lost
House | House MD theme Teardrop
Grey's Anatomy
ER
CSI: Miami | CSI Miami Won't Get Fooled Again
Law & Order
NCIS
Dexter
The Walking Dead
True Detective
Succession
Severance
The Mandalorian
The Last of Us (TV)
Wednesday
Squid Game
Narcos
Peaky Blinders | Peaky Blinders Red Right Hand opening
Sherlock
Downton Abbey
The Crown
Buffy the Vampire Slayer
Charmed
Smallville
Supernatural | Supernatural Carry On Wayward Son
Dawson's Creek
One Tree Hill
The O.C.
Gilmore Girls
Friday Night Lights
Veronica Mars
Gossip Girl
Glee
Hannah Montana
Miami Vice
Knight Rider
The A-Team
MacGyver
Magnum, P.I.
The Dukes of Hazzard
Airwolf
Baywatch
Walker, Texas Ranger
CHiPs
Hawaii Five-O
Mission: Impossible (TV)
Batman (1966)
The Addams Family
The Munsters
The Beverly Hillbillies
Green Acres
Gilligan's Island
Cops | Cops Bad Boys theme
Unsolved Mysteries
America's Funniest Home Videos
Jeopardy! | Jeopardy think music
Wheel of Fortune
The Price Is Right
Family Feud
Who Wants to Be a Millionaire
Deal or No Deal
Double Dare
Legends of the Hidden Temple
Guts | Nickelodeon Guts intro
Are You Afraid of the Dark?
Goosebumps (TV)
Power Rangers | Mighty Morphin Power Rangers theme
VR Troopers
Big Time Rush
Victorious
Zoey 101
Even Stevens
Lizzie McGuire
Sonny with a Chance
Phil of the Future
The Suite Life on Deck
Wizards of Waverly Place
Good Luck Charlie
iCarly
Drake & Josh
Kenan & Kel
All That
The Amanda Show
Ned's Declassified School Survival Guide
Unfabulous
Boy Meets World
Sabrina the Teenage Witch
Saved by the Bell
Full House
Family Matters
Step by Step
Sister, Sister
Smart Guy
The Wonder Years
Malcolm in the Middle
Everybody Hates Chris
Arthur
Bill Nye the Science Guy
Mister Rogers' Neighborhood
Barney & Friends
Wishbone
Reading Rainbow
Zoom (1999)
Lamb Chop's Play-Along
Pee-wee's Playhouse
Teletubbies
""")

YEARS2 = """
Game of Thrones=2011|Breaking Bad=2008|Stranger Things=2016|The X-Files=1993|Twin Peaks=1990|The Sopranos=1999|Mad Men=2007|Westworld=2016
The Twilight Zone=1959|Star Trek: The Next Generation=1987|Star Trek (1966)=1966|Doctor Who=1963|Battlestar Galactica (2004)=2004|Lost=2004|House=2004
Grey's Anatomy=2005|ER=1994|CSI: Miami=2002|Law & Order=1990|NCIS=2003|Dexter=2006|The Walking Dead=2010|True Detective=2014|Succession=2018
Severance=2022|The Mandalorian=2019|The Last of Us (TV)=2023|Wednesday=2022|Squid Game=2021|Narcos=2015|Peaky Blinders=2013|Sherlock=2010
Downton Abbey=2010|The Crown=2016|Buffy the Vampire Slayer=1997|Charmed=1998|Smallville=2001|Supernatural=2005|Dawson's Creek=1998|One Tree Hill=2003
The O.C.=2003|Gilmore Girls=2000|Friday Night Lights=2006|Veronica Mars=2004|Gossip Girl=2007|Glee=2009|Miami Vice=1984|Knight Rider=1982
The A-Team=1983|MacGyver=1985|Magnum, P.I.=1980|The Dukes of Hazzard=1979|Airwolf=1984|Baywatch=1989|Walker, Texas Ranger=1993|CHiPs=1977
Hawaii Five-O=1968|Mission: Impossible (TV)=1966|Batman (1966)=1966|The Addams Family=1964|The Beverly Hillbillies=1962|Green Acres=1965
Cops=1989|Unsolved Mysteries=1987|America's Funniest Home Videos=1989|Jeopardy!=1984|Wheel of Fortune=1975|The Price Is Right=1972|Family Feud=1976
Who Wants to Be a Millionaire=1999|Deal or No Deal=2005|Double Dare=1986|Legends of the Hidden Temple=1993|Guts=1992|Are You Afraid of the Dark?=1990
Goosebumps (TV)=1995|Power Rangers=1993|VR Troopers=1994|Big Time Rush=2009|Victorious=2010|Zoey 101=2005|Even Stevens=2000|Sonny with a Chance=2009
Phil of the Future=2004|The Suite Life on Deck=2008|Good Luck Charlie=2010|All That=1994|The Amanda Show=1999|Ned's Declassified School Survival Guide=2004
Unfabulous=2004|Smart Guy=1997|The Wonder Years=1988|Everybody Hates Chris=2005|Lamb Chop's Play-Along=1992|Pee-wee's Playhouse=1986
Toy Story=1995|Toy Story 2=1999|Toy Story 3=2010|Cars=2006|Monsters, Inc.=2001|Inside Out=2015|Finding Nemo=2003|WALL-E=2008|Brave=2012|Luca=2021
Turning Red=2022|Elemental=2023|Big Hero 6=2014|Wreck-It Ralph=2012|Bolt=2008|Treasure Planet=2002|Atlantis: The Lost Empire=2001|Shrek the Third=2007
Madagascar=2005|How to Train Your Dragon 2=2014|Spirit: Stallion of the Cimarron=2002|The Prince of Egypt=1998|The Road to El Dorado=2000|Trolls=2016
Sing=2016|Bee Movie=2007|Despicable Me 2=2013|Despicable Me=2010|Minions=2015|Ice Age=2002|Rio=2011|Happy Feet=2006|Anastasia=1997|Quest for Camelot=1998
The Swan Princess=1994|Thumbelina=1994|An American Tail=1986|The Land Before Time=1988|All Dogs Go to Heaven=1989|Space Jam=1996|The Iron Giant=1999
Spider-Man: Into the Spider-Verse=2018|KPop Demon Hunters=2025|Over the Hedge=2006|Hotel Transylvania=2012|Megamind=2010|The SpongeBob SquarePants Movie=2004
Flashdance=1983|Fame=1980|Rocky IV=1985|The Karate Kid=1984|Ferris Bueller's Day Off=1986|Purple Rain=1984|Pretty in Pink=1986|Say Anything=1989
The NeverEnding Story=1984|Labyrinth=1986|Ghostbusters II=1989|The Bodyguard=1992|Armageddon=1998|Wild Wild West=1999|Robin Hood: Prince of Thieves=1991
Wayne's World=1992|Pulp Fiction=1994|Reservoir Dogs=1992|Clueless=1995|10 Things I Hate About You=1999|Romeo + Juliet=1996|Coyote Ugly=2000
Mission: Impossible 2=2000|Spider-Man=2002|Batman Forever=1995|8 Mile=2002|Hustle & Flow=2005|Twilight=2008|Fast & Furious=2006|Furious 7=2015
Skyfall=2012|Goldfinger=1964|Live and Let Die=1973|A View to a Kill=1985|GoldenEye=1995|No Time to Die=2021|Fifty Shades of Grey=2015|A Star Is Born=2018
The Greatest Showman=2017|La La Land=2016|Guardians of the Galaxy Vol. 2=2017|Suicide Squad=2016|Barbie=2023|Top Gun: Maverick=2022|Wicked (2024)=2024|Wicked=2003
Saturday Night Fever=1977|Grease=1978|Selena=1997|Jerry Maguire=1996|The Graduate=1967|Easy Rider=1969|Butch Cassidy and the Sundance Kid=1969
Breakfast at Tiffany's=1961|The Wizard of Oz=1939|Ghost=1990|Sleepless in Seattle=1993|Hamilton=2015|Les Misérables=1985|The Phantom of the Opera=1986
Rent=1996|Dear Evan Hansen=2016|Hadestown=2019|Six=2017|Heathers=2014|Be More Chill=2015|Mean Girls=2018|The Book of Mormon=2011|Avenue Q=2003
Little Shop of Horrors=1982|The Rocky Horror Picture Show=1975|Hairspray=2002|Chicago=1975|Cabaret=1966|West Side Story=1957|The Sound of Music=1959
My Fair Lady=1956|Fiddler on the Roof=1964|Oklahoma!=1943|Annie=1977|Mamma Mia!=1999|Jesus Christ Superstar=1970|Evita=1978|Cats=1981
Joseph and the Amazing Technicolor Dreamcoat=1982|Sweeney Todd=1979|Into the Woods=1987|Company=1970|Sunday in the Park with George=1984
Spring Awakening=2006|Next to Normal=2008|In the Heights=2008|Beetlejuice=2019|Waitress=2016|Kinky Boots=2013|The Lion King (Broadway)=1997
Aladdin (Broadway)=2014|Frozen (Broadway)=2018|Moulin Rouge!=2001|Singin' in the Rain=1952|Willy Wonka & the Chocolate Factory=1971
Chitty Chitty Bang Bang=1968|Newsies=1992|High School Musical=2006|High School Musical 2=2007|Camp Rock=2008|Teen Beach Movie=2013
Repo! The Genetic Opera=2008|Dr. Horrible's Sing-Along Blog=2008|Galavant=2015|Tick, Tick... Boom!=2021|Matilda=2010|Bat Out of Hell=2017
Starlight Express=1984|Footloose (Broadway)=1998|Final Fantasy XVI=2023|Chrono Cross=1999|Xenogears=1998|Persona 3=2006|Silent Hill 2=2001
Resident Evil 4=2005|Metal Gear Solid 3=2004|Metal Gear Solid 2=2001|Mass Effect 2=2010|Morrowind=2002|Fallout 4=2015|The Witcher 3=2015
Red Dead Redemption 2=2018|Journey=2012|Shadow of the Colossus=2005|Ico=2001|Okami=2006|Uncharted 2=2009|Bioshock Infinite=2013|Portal 2=2011
Half-Life 2=2004|Team Fortress 2=2007|Terraria=2011|Hotline Miami=2012|Katana Zero=2019|DOOM (2016)=2016|Furi=2016|Nier: Automata=2017|Nier=2010
Dark Souls III=2016|Devil May Cry 5=2019|Bayonetta=2009|Sonic Adventure=1998|Sonic Generations=2011|Sonic Mania=2017|Jak and Daxter=2001
Ratchet & Clank=2002|Street Fighter III=1997|Tekken 3=1997|Guilty Gear Strive=2021|Street Fighter 6=2023|Tony Hawk's Pro Skater 2=2000
Jet Set Radio=2000|Need for Speed Most Wanted=2005|Grand Theft Auto IV=2008|Grand Theft Auto San Andreas=2004|Castlevania=1986|Contra=1987|Pac-Man=1980
League of Legends=2009|Genshin Impact=2020|Octopath Traveler=2018|Elden Ring=2022|Final Fantasy XV=2016|Kingdom Hearts=2002|Kingdom Hearts II=2005
Final Fantasy VII=1997|Final Fantasy VIII=1999|Final Fantasy IX=2000|Final Fantasy X=2001|Final Fantasy XIV=2013|Chrono Trigger=1995|Persona 4=2008
Persona 5=2016|Halo=2001|Halo 3=2007|Skyrim=2011|Oblivion=2006|God of War (2018)=2018|The Last of Us=2013|Minecraft=2011|Stardew Valley=2016
Celeste=2018|Hollow Knight=2017|Hades=2020|Cuphead=2017|Undertale=2015|Deltarune=2018|DOOM Eternal=2020|Bloodborne=2015|Sekiro=2019
Sonic Adventure 2=2001|Crash Bandicoot=1996|Spyro the Dragon=1998|Street Fighter II=1991|Mortal Kombat=1992|Castlevania: Symphony of the Night=1997
Mega Man 2=1988|Mega Man X=1993|Tetris=1984|Overwatch=2016|Coco=2017|Up=2009|Ratatouille=2007|The Incredibles=2004|Encanto=2021|Moana=2016
Frozen II=2019|Tangled=2010|Zootopia=2016|Wish=2023|Lilo & Stitch=2002|Shrek=2001|Shrek 2=2004|Kung Fu Panda=2008|How to Train Your Dragon=2010
The Super Mario Bros. Movie=2023|The Emperor's New Groove=2000|Top Gun=1986|Footloose=1984|Ghostbusters=1984|Rocky III=1982|The Breakfast Club=1985
Back to the Future=1985|Dirty Dancing=1987|Beverly Hills Cop=1984|Titanic=1997|Men in Black=1997|The Matrix=1999|Pocahontas=1995|Frozen=2013
Guardians of the Galaxy=2014|Black Panther=2018|The Lion King=1994|Forrest Gump=1994|Mary Poppins=1964|Descendants=2015|Hannah Montana=2006
Lizzie McGuire=2001|The Suite Life of Zack & Cody=2005|Wizards of Waverly Place=2007|iCarly=2007|Drake & Josh=2004|Kenan & Kel=1996
Boy Meets World=1993|Sabrina the Teenage Witch=1996|Saved by the Bell=1989|Full House=1987|Family Matters=1989|Step by Step=1991|Sister, Sister=1994
Malcolm in the Middle=2000|Arthur=1996|Bill Nye the Science Guy=1993|Mister Rogers' Neighborhood=1968|Barney & Friends=1992|Wishbone=1995
Reading Rainbow=1983|Zoom (1999)=1999|Teletubbies=1997|Gilligan's Island=1964|The Munsters=1964|Mission: Impossible=1966
"""

def years2():
    out = {}
    for line in YEARS2.strip().splitlines():
        for part in line.split("|"):
            if "=" in part:
                k, v = part.rsplit("=", 1)
                out[k.strip()] = int(v)
    return out


CATS2 = [
    ("anime-everything", "Anime openings and endings: everything", "Big brackets", "anime", {"pool": "all"}),
    ("cartoons-every", "Every cartoon intro", "Big brackets", "union", {"of": ["cartoon80s", "cartoon90s", "cartoon00s", "nick", "cn", "disney", "saturday", "superhero", "dub", "toonami", "adult", "pbs"]}),
    ("games-all", "Video game music: everything", "Big brackets", "union", {"of": ["vgthemes", "gamesmore", "finalboss", "nintendo", "pokebattle"]}),
    ("animated-all", "Disney and animated movie songs: everything", "Big brackets", "union", {"of": ["disneysongs", "villains", "renaissance", "pixar"]}),
    ("movies-all", "Movie music: everything", "Big brackets", "union", {"of": ["movies", "moviesongs", "musicals"]}),
    ("tv-all", "TV themes: everything", "Big brackets", "union", {"of": ["sitcom", "tvthemes"]}),
    ("everything", "Everything", "Big brackets", "union", {"anime": ["ops", "eds"], "of": "*"}),
    ("gamesmore", None, "Games", "yt", {}),
    ("pixar", None, "Disney and movies", "yt", {}),
    ("moviesongs", None, "Disney and movies", "yt", {}),
    ("musicals", None, "Disney and movies", "yt", {}),
    ("tvthemes", None, "TV and more", "yt", {}),
]
