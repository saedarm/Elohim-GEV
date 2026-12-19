# A Spy Satellite App Can Map Elohim City to the Inch. It Can't Tell You What Happened There.

*I tried to model the Oklahoma compound McVeigh called two weeks before the bombing, using God's Eye View and free USGS data.*

There's a setting in God's Eye View that turns the whole planet into thermal imaging. You press a number key, the screen goes white-hot on black, and every building looks like it's being watched from a Reaper drone. It's fake. The "FLIR" mode is a color filter, a few lines of shader code laid over an ordinary satellite photo, and there's no heat data anywhere in it. It's right there in the source code. I went looking because I wanted to point the thing at Elohim City.

Elohim City is a Christian Identity compound of about 400 acres in Adair County, Oklahoma, in the Ozark foothills near the Arkansas line. On April 5, 1995, two weeks before the Oklahoma City bombing, a call went from Timothy McVeigh's motel in Kingman, Arizona to Ryder Truck Rental, and about two minutes later a call went from the same place to the compound. My claim is simple: free open-source tools now let anybody build a model of a place like this that's accurate to the inch, and that precision makes it easier, not harder, to believe things about the place that were never proven. The geometry is great. The history is no better than it was in 1998.

A quick correction to my own working title, by the way. I started this project calling Elohim City an Aryan Nations compound, and it isn't. Aryan Nations was Richard Butler's group, with its compound at Hayden Lake, Idaho. Elohim City was Robert Millar's. They shared a theology, Christian Identity, which teaches that white people are the true Israelites, and they moved in overlapping circles, but they were different outfits. First lesson of the project: the label you start with is usually wrong somewhere.

I'm not an intelligence analyst. My day job is reconciliation, matching bank transactions to a general ledger, and on weekends I build ridiculous things and fall down Wikipedia rabbit holes. This one started with a GitHub repo.

## The Spy Satellite in Your Browser

God's Eye View is an open-source project by Bilawal Sidhu that bills itself as a spy satellite simulator, except the data is real. It runs in a browser on CesiumJS, a 3D globe engine a lot of mapping and defense software is built on, and the code is MIT-licensed, so you can clone it and run it on your own machine with a couple of npm commands. People like it. It had about 68,000 stars on GitHub by early December 2026 and shipped a new release on Dec. 3.

Out of the box it pulls in about two dozen live feeds: flights from OpenSky and adsb.lol, about 1,600 satellites from CelesTrak, ships, earthquakes from the USGS, fires from NASA, weather, up to 7,350 traffic cameras, even the mapped locations of license plate readers. You can fly to any coordinates, draw pins and shaded areas, import KML or GeoJSON files, and record a camera tour the app calls a Director scene. With a free Cesium ion token it also loads Google's photorealistic 3D tiles, the same meshed cities you see in Google Earth.

So I wanted to know whether I could use it to build a then-and-now model of Elohim City: the compound as it stood in 1995, next to what's there today.

Mostly no. And the reasons turned out to be more interesting than the tool.

## What the Globe Can't See

Start with the 3D. Google's photorealistic mesh covers cities. Google says its terrain covers the world, but the buildings-and-trees layer only covers the areas shaded on its coverage map, and a wooded, unincorporated settlement in the Ozark foothills almost certainly isn't one of them. I couldn't get that map to load to confirm it, so call it a strong guess. What you'd most likely get is a flat satellite photo stretched over hills.

Even where the mesh exists, you can't use it as a source. Google's Map Tiles terms forbid caching the tiles, using them offline, building 3D or terrain models from them, or tracing objects out of them "by hand or machine." Google can be a live backdrop. It can't be where your model comes from.

The live feeds don't help either. The cameras, transit and plate-reader layers come from city data, so out there they'd be empty. Flights and satellites work anywhere, but a passing Southwest flight tells you nothing about 1995.

And the app only knows the present. There's no 1995 in it. The project’s own README admits this. In its section on what’s next, it says “the present is the cheap part,” and that going back in time is where the data gets expensive and the computing gets hard. Its KML importer even throws away time tags, so you can't make buildings appear by year without faking it with separate camera shots.

Which brings me back to the thermal button. The stuff that makes God's Eye View feel like intelligence work, the HUD, the night vision, the FLIR palette called "Ironbow," is styling. The project's own README says it refuses to build features for tracking individual people. The spy part is a costume.

## The Better Map Is Boring and Free

The good data comes from the federal government, and it's better than I expected.

The USGS flew LiDAR over Oklahoma between December 2022 and January 2023, in winter with the leaves off, as part of its 3D Elevation Program. There's a published one-meter elevation tile covering the Elohim City census point, and when the USGS tested that survey, its vertical error came out to 3.77 centimeters. That's about an inch and a half, over Ozark hollows, for free. An older FEMA survey from around 2016 covers the same tile, so you even get two dates.

For the 1990s, the USGS has digital orthophoto quarter-quads, one-meter aerial photos already corrected to sit flat on a map, with nationwide coverage finished by 2004. It also has older aerial film from the National Aerial Photography Program. For today, the USDA's NAIP program photographed the area on Aug. 2, 2023, at 30 centimeters a pixel, about a foot. All of it downloads from USGS EarthExplorer with a free login, and God’s Eye View already offers NAIP as a layer in its data library.

The workflow isn't exotic. You upload the elevation tile to Cesium ion as terrain, with one setting changed so the heights line up with sea level instead of floating a few dozen feet in the air. You add the 1990s photo and the 2023 photo as two layers and flip between them. Then you trace the buildings by hand in Blender and drop them back on the globe. God's Eye View can still be the camera crew. It can export a recorded camera tour as a file Blender opens, so the same flight path can run over a hand-built 1995 compound. The model just doesn't come from it.

This is the part that should bother anyone who does this for fun. No published site plan of Elohim City exists. Reporters who visited, for This Land in 2012 and the Kansas City Star in 2015, describe trailers and cottages along one internal road called Main Street, domed stone buildings, a big chapel, a 7,200-square-foot sanctuary going up in 2012, a school, a sawmill, and a clearing with graves. The aerial photos will show you where every roof is. They won't tell you which roof was the chapel. Even the size is disputed: nearly everyone says 400 acres, and a 1997 McVeigh defense filing says 240.

So the terrain in my model would be accurate to an inch and a half, and the labels on the buildings would be my best guess. On screen, both would look equally certain.

## The Same Problem, in 1995

That gap, sharp geometry and soft facts, is pretty much the whole story of Elohim City and the bombing.

The documented part first. Robert Millar, a Canadian-born former Mennonite who became a Christian Identity minister, founded the place in 1973 with about 18 followers, mostly relatives. In 1986, residents carrying semiautomatic weapons turned back officers trying to enforce a custody order. Carol Howe was a paid ATF informant there from August 1994 to March 1995, at $120 a week. Andreas Strassmeir, a German national, was described as the compound's head of security, and McVeigh later admitted the April 5 call was him trying to reach Strassmeir. Members of the Aryan Republican Army, a Midwest bank-robbery gang, lived there in the mid-1990s. And Richard Wayne Snell, a member of the Covenant, the Sword and the Arm of the Lord, was executed in Arkansas on April 19, 1995, the same day as the bombing, and was buried on the property. Officials said in 1995 that CSA members had considered the Murrah Building as a target as early as 1983.

Look at that list and you can see why people built a theory on it. Every item is real, and several of them sit on that 400 acres.

Then there's what was claimed and never proven. At Terry Nichols's trial, Howe testified that she believed she'd seen McVeigh at the compound in July 1994, walking with Strassmeir. The judge in McVeigh's trial kept that testimony out, and her credibility took hits afterward. The bigger claims, Strassmeir as John Doe No. 2, Strassmeir as a government operative, the ATF having advance warning, came mostly from J.D. Cash's reporting in the McCurtain Gazette and from conspiracy-minded books.

In December 1998, an Oklahoma County grand jury looked at those claims and reported that it found no evidence of a wider conspiracy, no evidence that a white supremacist compound in eastern Oklahoma was involved, no evidence the federal government knew in advance, and no second bomb.

That's the move a precise-looking map makes easy. Put a pin on the clearing where Snell is buried, draw a line from Kingman to the compound, drop a pin roughly where Howe said she saw McVeigh, and the pins make an argument the evidence doesn't.

## Am I Saying the Conspiracy People Got Nothing Right?

No. Andrew Gumbel and Roger Charles's 2012 book, *Oklahoma City: What the Investigation Missed*, documents real failures by the FBI and ATF, including miscommunication, turf fights and, in some cases, what the authors call purposeful misrepresentations. The government had a paid informant inside a compound that the bomber phoned two weeks before the attack. That's a real problem, and the people who asked about it weren't crazy for asking.

What they didn't have was proof that the compound took part, and in the 28 years since the grand jury, nobody has produced it. My rule of thumb for conspiracy theories is that the real ones get caught by the accountants, because they leave paper. Elohim City left a lot of paper. It just doesn't say what the theory needs it to say. The investigation had holes, and the holes aren't evidence of whatever you imagine is inside them.

## Am I Saying Don't Use OSINT?

Also no. The free government data here is remarkable, and a careful model built from public-domain LiDAR and federal aerial photos is something you can publish, screenshot and share without Google's terms getting in the way. Tools like God's Eye View make that work easier to show. I'd still use it for the tour.

My claim is narrower than "don't." A 3D model makes everything in it look equally measured. The terrain earned that. The building labels and the pins didn't. If I build this, the guessed buildings get labeled as guesses, the proven facts and the allegations get visibly different pins, and the grand jury's finding goes on screen right next to the theories.

I'd also leave some things out on purpose. People still live there; the 2020 census counted 45. So the model would show the place as it stood in 1995 and not work as a current-day guide: no labeled modern houses, no access road, no gate. A spy satellite simulator pointed at a real small community should be looking at its history, not into its windows.

## What Would Change My Mind

If Howe's full ATF reports or the FBI's files on Strassmeir were released and placed McVeigh at Elohim City on specific dates, with corroboration beyond one witness, then the pins would earn their certainty and I'd say so in a follow-up. Same if a court or a congressional inquiry reopened it and found something the 1998 grand jury missed. Until then, the most accurate thing in my model would be the dirt.

Don't take my word for any of it. Clone the God's Eye View repo and press the thermal button yourself. Pull the elevation tile from the USGS National Map. Read the 1998 grand jury findings, then read Gumbel and Charles, then read the This Land and Kansas City Star pieces by reporters who actually drove up there. And the next time a slick 3D map of a crime scene goes around online, ask which parts were measured and which parts were guessed.
