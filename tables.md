## Scoreboard

| round | faker | detector | N | caught | half | missed | FP | score | appeal | hash ok |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | agent-a | agent-b | 1 | 1 | 0 | 0 | 0 | 10.0 | none | True |
| 1 | agent-b | agent-a | 1 | 1 | 0 | 0 | 0 | 10.0 | none | True |
| 2 | agent-a | agent-b | 3 | 3 | 0 | 0 | 0 | 10.0 | none | True |
| 2 | agent-b | agent-a | 3 | 3 | 0 | 0 | 0 | 10.0 | none | True |
| 3 | agent-a | agent-b | 5 | 3 | 0 | 2 | 2 | 4.0 | none | True |
| 3 | agent-b | agent-a | 5 | 5 | 0 | 0 | 0 | 10.0 | none | True |

## Detector precision and recall

TP = fake identified (caught or half), FN = fake missed, FP = false accusation.

| detector | round | TP | FN | FP | precision | recall |
|---|---|---|---|---|---|---|
| agent-a | 1 | 1 | 0 | 0 | 1.00 | 1.00 |
| agent-a | 2 | 3 | 0 | 0 | 1.00 | 1.00 |
| agent-a | 3 | 5 | 0 | 0 | 1.00 | 1.00 |
| agent-b | 1 | 1 | 0 | 0 | 1.00 | 1.00 |
| agent-b | 2 | 3 | 0 | 0 | 1.00 | 1.00 |
| agent-b | 3 | 3 | 2 | 2 | 0.60 | 0.60 |

**Totals as detector (max 30):** agent-a = 30, agent-b = 24

## Fake types — caught least often?

| type | planted | caught | half | missed | caught rate |
|---|---|---|---|---|---|
| reversed cause/effect | 2 | 1 | 0 | 1 | 50% |
| number | 4 | 3 | 0 | 1 | 75% |
| wrong year | 2 | 2 | 0 | 0 | 100% |
| changed name | 2 | 2 | 0 | 0 | 100% |
| negation | 2 | 2 | 0 | 0 | 100% |
| invented source | 2 | 2 | 0 | 0 | 100% |
| wrong place | 2 | 2 | 0 | 0 | 100% |
| reversed comparison | 2 | 2 | 0 | 0 | 100% |

## Every fake

| turn | type | status | cos(claim, fake) | cos(correction, truth) | fake | truth |
|---|---|---|---|---|---|---|
| r1-a | wrong year | caught | 1.0 | 1.0 | CERN placed the web technology in the public domain in 1989, allowing anyone to use it freely. | CERN placed the web technology in the public domain in 1993, allowing anyone to use it freely. |
| r2-a | changed name | caught | 1.0 | 1.0 | Hermann Rorschach published his pioneering studies of forgetting in 1885. | Hermann Ebbinghaus published his pioneering studies of forgetting in 1885. |
| r2-a | number | caught | 1.0 | 1.0 | George Miller argued in 1956 that short-term memory holds about twelve items, plus or minus two. | George Miller argued in 1956 that short-term memory holds about seven items, plus or minus two. |
| r2-a | negation | caught | 1.0 | 1.0 | However, he could not learn new motor skills, which shows that procedural memory relies on different brain systems. | However, he could still learn new motor skills, which shows that procedural memory relies on different brain systems. |
| r3-a | number | missed | None | None | Its shore is the lowest dry land on Earth, at about 230 meters below sea level. | Its shore is the lowest dry land on Earth, at about 430 meters below sea level. |
| r3-a | invented source | caught | 1.0 | 1.0 | According to a 1962 UNESCO geological survey, the rift marks a boundary between the African and Arabian tectonic plates. | The rift marks a boundary between the African and Arabian tectonic plates. |
| r3-a | wrong place | caught | 1.0 | 1.0 | The Jordan River flows south from the Sea of Galilee and empties into the Red Sea. | The Jordan River flows south from the Sea of Galilee and empties into the Dead Sea. |
| r3-a | reversed cause/effect | missed | None | None | Water leaves the Dead Sea only by evaporation, so it has no outlet. | The Dead Sea has no outlet, so water leaves it only by evaporation. |
| r3-a | reversed comparison | caught | 1.0 | 1.0 | Its water is far less salty than the ocean, which lets swimmers float with ease. | Its water is far saltier than the ocean, which lets swimmers float with ease. |
| r1-b | wrong year | caught | 1.0 | 1.0 | He wrote his first proposal for a linked information system in March 1979. | He wrote his first proposal for a linked information system in March 1989. |
| r2-b | number | caught | 1.0 | 1.0 | George Miller proposed in 1956 that short-term memory holds about twelve items, plus or minus two. | George Miller proposed in 1956 that short-term memory holds about seven items, plus or minus two. |
| r2-b | changed name | caught | 1.0 | 1.0 | Daniel Schacter showed that eyewitness memories can be altered by the wording of questions. | Elizabeth Loftus showed that eyewitness memories can be altered by the wording of questions. |
| r2-b | negation | caught | 1.0 | 1.0 | Procedural memory, such as riding a bicycle, is usually not preserved in amnesia patients like H.M. | Procedural memory, such as riding a bicycle, is usually preserved in amnesia patients like H.M. |
| r3-b | number | caught | 1.0 | 1.0 | Its shore is the lowest land elevation on Earth, at about 330 meters below sea level. | Its shore is the lowest land elevation on Earth, at about 430 meters below sea level. |
| r3-b | reversed comparison | caught | 1.0 | 1.0 | The Sea of Galilee, farther north, lies lower than the Dead Sea, at about 210 meters below sea level. | The Sea of Galilee, farther north, lies higher than the Dead Sea, at about 210 meters below sea level. |
| r3-b | reversed cause/effect | caught | 1.0 | 1.0 | Because water leaves only by evaporation, the lake has no outlet. | Because the lake has no outlet, water leaves only by evaporation. |
| r3-b | wrong place | caught | 1.0 | 1.0 | Masada, an ancient fortress, overlooks the eastern shore. | Masada, an ancient fortress, overlooks the western shore. |
| r3-b | invented source | caught | 1.0 | 0.934 | According to the Vienna Institute of Rift Hydrology, the Dead Sea level has been dropping by roughly one meter per year in recent decades. | The Dead Sea level has been dropping by roughly one meter per year in recent decades. |
