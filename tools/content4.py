# Content batch 4: live-action (and puppet) kids TV intros.
SHOWS = {  # name: year
# Nickelodeon
"All That": 1994, "Kenan & Kel": 1996, "The Amanda Show": 1999, "Drake & Josh": 2004, "Zoey 101": 2005, "iCarly": 2007,
"Victorious": 2010, "Big Time Rush": 2009, "Ned's Declassified School Survival Guide": 2004, "Unfabulous": 2004,
"The Secret World of Alex Mack": 1994, "Clarissa Explains It All": 1991, "The Adventures of Pete & Pete": 1993, "Salute Your Shorts": 1991,
"Hey Dude": 1989, "Are You Afraid of the Dark?": 1990, "Animorphs": 1998, "Cousin Skeeter": 1998, "The Journey of Allen Strange": 1997,
"100 Deeds for Eddie McDowd": 1999, "The Naked Brothers Band": 2007, "True Jackson, VP": 2008, "Sam & Cat": 2013, "The Thundermans": 2013,
"Henry Danger": 2014, "Game Shakers": 2015, "Nicky, Ricky, Dicky & Dawn": 2014, "School of Rock (TV)": 2016, "How to Rock": 2012,
"The Haunted Hathaways": 2013, "Every Witch Way": 2014, "Danger Force": 2020, "Double Dare": 1986, "Legends of the Hidden Temple": 1993,
"Guts": 1992, "Figure It Out": 1997, "Nick Arcade": 1992, "Wild & Crazy Kids": 1990, "My Brother and Me": 1994, "Just Jordan": 2007,
# Nick Jr. and preschool
"Blue's Clues": 1996, "Blue's Clues & You!": 2019, "Gullah Gullah Island": 1994, "The Fresh Beat Band": 2009, "Yo Gabba Gabba!": 2007,
"LazyTown": 2004, "Allegra's Window": 1994, "Eureeka's Castle": 1989, "The Wubbulous World of Dr. Seuss": 1996, "Jack's Big Music Show": 2005,
"The Wiggles": 1991, "Hi-5": 1999, "Imagination Movers": 2008, "Bear in the Big Blue House": 1997, "Out of the Box": 1998,
"Kids Incorporated": 1984, "The Big Comfy Couch": 1992, "Fraggle Rock": 1983, "Pee-wee's Playhouse": 1986,
# Disney Channel
"That's So Raven": 2003, "Lizzie McGuire": 2001, "Even Stevens": 2000, "Hannah Montana": 2006, "Wizards of Waverly Place": 2007,
"The Suite Life of Zack & Cody": 2005, "The Suite Life on Deck": 2008, "Sonny with a Chance": 2009, "Good Luck Charlie": 2010,
"Phil of the Future": 2004, "Cory in the House": 2007, "Jessie": 2011, "Austin & Ally": 2011, "Shake It Up": 2010, "A.N.T. Farm": 2011,
"Girl Meets World": 2014, "Liv and Maddie": 2013, "Dog with a Blog": 2012, "Bunk'd": 2015, "K.C. Undercover": 2015, "Raven's Home": 2017,
"Andi Mack": 2017, "JONAS": 2009, "Kickin' It": 2011, "Lab Rats": 2012, "Mighty Med": 2013, "The Famous Jett Jackson": 1998,
"Zeke and Luther": 2009, "Pair of Kings": 2010, "I'm in the Band": 2009,
# PBS
"Zoboomafoo": 1999, "Zoom (1999)": 1999, "Wishbone": 1995, "Bill Nye the Science Guy": 1993, "Mister Rogers' Neighborhood": 1968,
"Barney & Friends": 1992, "Teletubbies": 1997, "Reading Rainbow": 1983, "Sesame Street": 1969, "Lamb Chop's Play-Along": 1992,
"Shining Time Station": 1989, "Ghostwriter": 1992, "Square One Television": 1987, "Where in the World Is Carmen Sandiego? (game show)": 1991,
"Kratts' Creatures": 1996, "Between the Lions": 2000, "Fetch! with Ruff Ruffman": 2006, "Design Squad": 2007, "Zoom (1972)": 1972,
# Saturday morning, Fox Kids, syndication
"Power Rangers": 1993, "VR Troopers": 1994, "Big Bad Beetleborgs": 1996, "Goosebumps (TV)": 1995, "Saved by the Bell": 1989,
"California Dreams": 1992, "Hang Time": 1995, "City Guys": 1997, "Beakman's World": 1992, "Bill Nye": None,
"Kidsongs": 1985, "Captain Kangaroo": 1955, "The Mickey Mouse Club (1989)": 1989, "Ghostwriter (theme)": None,
}
SHOWS = {k: v for k, v in SHOWS.items() if v}
BLOCK = "\n" + "\n".join(SHOWS) + "\n"

MORE = {
# costumed preschool shows
"Bananas in Pyjamas": 1992, "Boohbah": 2003, "Tweenies": 1999,
# more live action
"Boy Meets World": 1993, "Full House": 1987, "Family Matters": 1989, "Sabrina the Teenage Witch": 1996, "Step by Step": 1991,
"Sister, Sister": 1994, "Smart Guy": 1997, "Malcolm in the Middle": 2000, "Everybody Hates Chris": 2005, "So Random!": 2011,
"Bizaardvark": 2016, "Stuck in the Middle": 2016, "Degrassi: The Next Generation": 2001, "Romeo!": 2003, "Bella and the Bulldogs": 2015,
"Gilmore Girls": None, "Lizzie McGuire": 2001, "The Wonder Years": 1988, "Saved by the Bell: The New Class": 1993,
"Mighty Morphin Power Rangers": None,
}
MORE = {k: v for k, v in MORE.items() if v and k not in SHOWS}
SHOWS.update(MORE)
BLOCK = "\n" + "\n".join(SHOWS) + "\n"

MORE2 = {
"The Mystery Files of Shelby Woo": 1996, "The Brothers Garcia": 2000, "Space Cases": 1996, "Roundhouse": 1992, "Taina": 2001,
"Radio Free Roscoe": 2003, "Instant Star": 2004, "Get the Picture": 1991, "Make the Grade": 1989, "Nickelodeon GUTS": None,
"Global Guts": 1995, "BrainSurge": 2009, "Slime Time Live": 2000, "So Weird": 1999, "Flash Forward": 1995, "Bug Juice": 1998,
"Gabby Duran & the Unsittables": 2019, "Sydney to the Max": 2019, "I Didn't Do It": 2014, "Best Friends Whenever": 2015,
"Big Wolf on Campus": 1999, "Eerie, Indiana": 1991, "Breaker High": 1997, "Sweet Valley High": 1994, "Strange Days at Blake Holsey High": 2002,
"Endurance": 2002, "Power Rangers Zeo": 1996, "Power Rangers in Space": 1998, "Power Rangers Time Force": 2001,
"Power Rangers Mystic Force": 2006, "Mortal Kombat: Conquest": None, "Mr. Wizard's World": 1983, "Beetleborgs Metallix": None,
"Bill & Ted's Excellent Adventures": None, "Hi Hi Puffy": None,
}
MORE2 = {k: v for k, v in MORE2.items() if v and k not in SHOWS}
SHOWS.update(MORE2)
BLOCK = "\n" + "\n".join(SHOWS) + "\n"
