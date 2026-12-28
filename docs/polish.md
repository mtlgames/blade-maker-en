# Polish list

Every Minor finding of the reviews, with its decision on the line below it: `fixed` (the line was rewritten after that
review) or `waived: reason`. `tools/settle.py minors` files new findings here and ticks the ones whose line changed; an
open one needs an edit, or a tick and a reason by hand. Decisions already here stay when a review is repeated.

## Findings
- [x] 11310:0f31, 11310:0f59 - Save records display the date and money on hand - The currency formatting differs from Reuter's report and the glossary. - Insert a space before `G` in both formats.
  waived: fixed columns of the save list; a space would push the G off its place
- [x] 11380:024e - The trader heartily invites Alef to stock up on fuel and minerals - "Buy as much as you please!" sounds unusually genteel for Grad. - "Fuel and minerals, eh? We've got just about everything. Stock up!"
  fixed (01_01_system_shop_and_town_menus, first pass)
- [x] 11400:0297 - The bookseller has no management books in stock - "Books on management" misses the opportunity to echo the actual menu titles, "Business 1" through "Business 4." - "Business books? None in just now... Do come again another time."
  fixed (01_01_system_shop_and_town_menus, first pass)
- [x] 11400:0347 - The bookseller thanks a returning customer and invites him back - The wording departs from the glossary's fixed merchant farewell. - "Thanks, come again!"
  fixed (01_01_system_shop_and_town_menus, first pass)
- [x] 19010:01b9 - Ortega politely asks Alef to return when the armor is ready - "Days I'll need: {D1}" sounds like a menu label and breaks his relaxed conversational rhythm. - "{I1}? How many days will I need? {D1}. Do come back then."
  fixed (01_01_system_shop_and_town_menus, first pass)
- [x] 19995:800c4654 - No applicable merchandise - "No sales" suggests a lack of transactions rather than an empty selection. - "No matching items."
  waived: an empty row of the best-seller list, so "No sales" is what it means
- [x] 12000:124c, 12000:12b2 - Alef recalls dodging Aroa's question and the guilt that remained - The narration slips into present and present perfect amid an otherwise past-tense recollection. - "I couldn't quite remember what I'd told her. I'd probably made something up to dodge the question." / "All I remembered clearly was that pang of guilt."
  fixed (02_02_prologue_and_the_debt, first pass)
- [x] 12010:1405, 12100:107b - Alef asks whether they have a way to repay the debt - "Is there any prospect of paying it back?" sounds more like Reuter than Alef. - "That's Dad for you. So, have we got any way to pay it back?"
  fixed (02_02_prologue_and_the_debt, first pass)
- [x] 12030:11ff - The abandoned swordsman drops his formal register in bewilderment - "What in the world was all that about..." barely distinguishes his closing aside from his earlier lofty speech, weakening the punchline - "What the hell was that all about..."
  fixed (03_03_around_town, first pass)
- [x] 12050:0efc - Eimie cheekily delivers the merchant's customary farewell after winning the negotiation - The stretched spelling and period depart from the fixed phrase used again by the bookshop owner at 12070:19eb - "Thanks, come again!"
  fixed (03_03_around_town, first pass)
- [x] 12060:14ad - Crave explicitly says he'll see Alef tomorrow - "See ya around!" drops the specific farewell. The Japanese itself differs from his tentative plan to visit the shop the day after tomorrow at 12060:1404, but the two meetings need not be the same - "To get geared up for work, what else? Well, see ya tomorrow!"
  superseded: the line is now "see ya then"; the reason is in docs/review-rejected.tsv
- [x] 12080:0eee - Lasting impatiently tells Reuter to quit pestering him - "You are persistent, Reuter" sounds almost complimentary after two increasingly curt refusals - "Enough, Reuter."
  fixed (03_03_around_town, first pass)
- [x] 12330:0846 - Crave promises Alef his lifelong patronage - "I'll be your loyal customer for the rest of my life" sounds unusually formal for his desperate, boyish bargaining - "Please, Alef. Give him a job and I'll buy my gear from ya for the rest of my life! So c'mon..."
  fixed (04_04_opening_day_and_new_staff, first pass)
- [x] 12340:0ad2 - Velda calls out Alef for foisting the test on her - "Then why pass it to me?" loses some of the bite of her comeback to his professed concern for her health - "Then why are you trying to make me the guinea pig!?"
  fixed (04_04_opening_day_and_new_staff, first pass)
- [x] 12340:13ab - Alef decides to suspend Althea's experiments - The present-tense conclusion slips out of the retrospective narration established in the preceding message - "I'd better keep Althea from developing any new medicines for a while, I figured..."
  fixed (04_04_opening_day_and_new_staff, first pass)
- [x] 12350:05dd - Fia explains that Aroa needs daily practice - "You won't get any better" momentarily sounds as though Fia is telling Alef to practice Charm - "Of course. She won't get any better unless she practices every day."
  fixed (04_04_opening_day_and_new_staff, first pass)
- [x] 12370:065a - Velda marvels at Alef's newfound pride in the shop - "So you can say things like that now" is a little stiff for her affectionate teasing - "Well, listen to you! Never thought I'd hear you say that."
  fixed (04_04_opening_day_and_new_staff, first pass)
- [x] 12390:32b8 / 12400:1b9d - Alef is struck by how loudly his normally quiet sister calls after him - "Such a big voice" sounds childlike in his reflective narration. - "She was shouting. I hardly ever heard her raise her voice like that."
  fixed (05_05_the_end_of_may_and_the_tower, first pass)
- [x] 12440:0c9d - Lasting reluctantly accepts that he must defend himself - "When trouble comes at me, I must drive it off" sounds cumbersome for his terse, weary delivery. - "Still, I must defend myself."
  fixed (05_05_the_end_of_may_and_the_tower, first pass)
- [x] 12450:1097 / 12450:2dca - Crave and Lasting echo Eimie's earlier resignation about legends at 12450:08c4 - The three different English constructions make the recurring observation about legend, truth and reality less audible. - "Aw, man. Guess that's the truth for ya. And here I was hoping I'd get to fight a dragon or something..." / "The treasure was only a legend, after all. Well, that is reality for you."
  fixed (05_05_the_end_of_may_and_the_tower, first pass)
- [x] 12510:0a77 - A little girl recognizes the young man from the weapon shop - "The Onii-chan" sounds unnatural as a descriptive noun in English - "Oh! Onii-chan, you work at the weapon shop, right?"
  fixed (06_06_town_talk, first pass)
- [x] 12510:1e0b - An adventurer is getting more jobs involving bloodshed - "Unsavory jobs" softens the mounting violence that makes him consider quitting in 12510:1e8d - "A lot more of my jobs involve bloodshed these days. Is that another sign of trouble brewing?"
  fixed (06_06_town_talk, first pass)
- [x] 12530:0665, 12530:0955 - Grad promotes newly arrived goods - Both follow greetings already ending in "eh?", making his characteristic speech pattern sound mechanical - "Got some new goods in too, so take your time and have a look." / "Got some new goods in. Why not buy some and give 'em a try?"
  fixed (06_06_town_talk, second pass)
- [x] 12540:0d9c - The old man has heard about Alef's enormous debt - "Landed yourself" suggests Alef personally incurred the debt, weakening the established circumstances of his inheritance - "Hey, Alef! I hear you're up to your ears in debt."
  fixed (06_06_town_talk, first pass)
- [x] 12600:579a - Monday and avoiding mistakes - "Mon-ey" relies entirely on spelling and makes the old man's spoken pun difficult to hear. - "Another Monday? More like Moan-day!"
  fixed (07_07_shop_chat_and_the_big_customers, first pass)
- [x] 12600:5940 / 12600:595b - Shiranui doubles as a denial of knowledge - "Sure wish I knew it!" is an awkward answer to whether the sword belongs to him. - "Whose sword is this?" / "Shiranui? Sure wish I knew!"
  fixed (07_07_shop_chat_and_the_big_customers, first pass)
- [x] 12610:3ff2 - Sail desperately wants a particular item - "At any cost" implies willingness to pay any price, slightly undermining his subsequent refusal over unfavorable terms at 12610:4187. - "There is something I simply must have. I wonder whether this shop carries it..."
  fixed (07_07_shop_chat_and_the_big_customers, first pass)
- [x] 13040:072c / 13040:0765 - Velda questions Alef's opinion, and he repeats her wording back to her - The English loses the dry verbal echo - "Is that how it works?" / "That's how it works."
  fixed (08_08_anita_in_the_shop_the_bandits, second pass)
- [x] 13510:152f - The ghost sputters through his familiar excuse about disliking conflict - The broken sentence could echo his earlier refrain more closely for a sharper punchline - "Urk! Wh-What are you saying? As I told you, I am simply not fond of... well..."
  fixed (08_08_anita_in_the_shop_the_bandits, first pass)
- [x] 13510:2971 - Anita privately hopes she never meets the ghost again - "All things considered" sounds unusually formal for her - "Meet again, he says... Yeah, I think I'll pass."
  fixed (08_08_anita_in_the_shop_the_bandits, first pass)
- [x] 13510:10c7 / 13520:0e31 - Anita repeats the same expression about defending herself when trouble comes her way - The callback survives, but "trouble came at me" sounds awkward in both scenes - "Wh-Wh-What!? I didn't do anything to get cursed for! They came after me, so I fought back! That's all!" / "Fine. You come after me, I fight back."
  fixed (08_08_anita_in_the_shop_the_bandits, first pass)
- [x] 13530:0365 - Anita questions the merchant's delivery method - "I'd think bringing it in like that would be more efficient" sounds unusually businesslike for Anita. - "You're a merchant. Wouldn't it make more sense to bring the whole lot at once?"
  fixed (09_09_anita_the_eloping_couple_and_the_dragon, first pass)
- [x] 13530:2cb3 - Anita indignantly rejects Leda's demand for Katua - "Quit talking nonsense" sounds a little prim for her temper. - "Are you kidding me!?"
  fixed (09_09_anita_the_eloping_couple_and_the_dragon, first pass)
- [x] 13550:04de - Anita insists on stopping the war at any cost - The passive phrasing weakens the callback to her personal vow at 13540:2197 and the man's immediate objection that she cannot do it alone. - "That's right. I've gotta stop this war, whatever it takes."
  fixed (09_09_anita_the_eloping_couple_and_the_dragon, first pass)
- [x] 13550:1dc6 - Anita shakes off her doubts and sets out - "Dithering in a place like this" sounds unusually fussy after her frantic pep talk. - "Right, let's go! I haven't got time to stand around second-guessing myself!"
  fixed (09_09_anita_the_eloping_couple_and_the_dragon, first pass)
- [x] 13560:2478 - The dragon questions Anita's reversal of their roles - The generic objection misses some of the dry humor in Anita offering to help him after putting a collar on him. - "Have we not got that backwards?"
  fixed (09_09_anita_the_eloping_couple_and_the_dragon, first pass)
- [x] 14520:19a5 - Ylis suggests Edge might regain his human form - "Make you human again" slightly undercuts her insistence that he is already human regardless of his vessel - "You mustn't give up on yourself. There may yet be a way to restore your human form."
  fixed (10_10_ylis, first pass)
- [x] 14540:21da - Jakob regrets being unable to keep his promise - "I have done you wrong" suggests a stronger moral reckoning than his otherwise unrepentant characterization supports - "It seems I won't be able to keep my promise to you. I'm sorry to have let you down."
  fixed (10_10_ylis, first pass)
- [x] 14560:0d1f, 14560:0fd2 - Bezel recognizes his sister, and Ylis begs to hear him call her that again - "Sis...ter" sounds unusually formal between siblings. A familiar address would make the callback more intimate - "...S... Sis?" / "Please, open your eyes. Like you did just now. I want to hear you call me 'Sis' one more time..."
  fixed (10_10_ylis, first pass)
- [x] 15530:0887 - Eimie chides the dragon for chirping cheerfully when threatened with being sold - "Awww" sounds affectionate and cute where the joke calls for exasperated deadpan - "Hey, don't sound so happy about it."
  fixed (11_11_eimie, first pass)
- [x] 15530:0a55 - Eimie grumbles about being spotted by the troublesome cultist - "Getting caught by this pain" sounds unnatural and blunts her familiar irritation with him - "Tch. Just my luck. Look who spotted me..."
  fixed (11_11_eimie, first pass)
- [x] 15560:03bd - Eimie realizes the dragon's sacrifice served no purpose - "What was that little guy even sacrificed for" is slightly detached for the immediate return of her grief - "Then what did that little guy have to die for...?"
  fixed (11_11_eimie, first pass)
- [x] 15560:11e1, 15560:1230 - Eimie introduces her ambition before the world domination punchline - "I've got this ambition" sounds stiff for her otherwise casual delivery - "I want you to help me fulfill a little ambition of mine." / "What ambition?"
  fixed (11_11_eimie, first pass)
- [x] 16530:13af - Crave laments the impostor throwing away his handsome disguise - "What a waste of a handsome guy" makes the self-flattering joke less immediate. - "Aw, man. And ya had such a handsome face, too!"
  fixed (12_12_crave, first pass)
- [x] 16550:0b21, 16550:212e - Gaia describes Zelphis falling under the spell of his own power - Capitalized 'Power' and "possessed" together suggest an external supernatural entity, muddying Gaia's subsequent explanation of human weakness and the danger Crave himself faces. - "The place where you first fell under the spell of 'power'." / "He fell under its spell. The spell of 'power'."
  fixed (12_12_crave, first pass)
- [x] 17500:197f - The tavern owner desperately repeats his daughter's name as he begs Lasting to save her - "Please, Rita..." briefly sounds as though he's addressing Rita herself. - "They're at the church! Please, save Rita! Save Rita!!"
  fixed (13_13_lasting, first pass)
- [x] 17500:25ce - Douglas concludes that Lasting is the last killer they can send after him - "The last of the assassins" can suggest that Lasting belongs to the guild, despite his earlier emphatic denial. - "So you're the last man they can send after me."
  fixed (13_13_lasting, first pass)
- [x] 17560:136f - The Tower turns Lasting's rejection of the royal house into a rejection of the whole world - "Of no use to you" slightly obscures the mirrored wording of Lasting's realization at 17560:0beb. - "You have no need of a world that does not need you."
  fixed (13_13_lasting, first pass)
- [x] 18000:0479, 18010:0ae8, 18020:086e, 18030:0cb8, 18040:05dc, 18060:0681 - Ford gushes over a bargain - The dangling "To let me have it so cheaply" makes his recurring outburst awkward for such an articulate speaker. - "Thank you so much! You're a lifesaver, letting me have it at such a price!!"
  fixed (14_14_ford, first pass)
- [x] 18500:1384 - Ford politely prefers immediate cash to uncertain future earnings - The cumbersome phrasing blunts his quick comeback and the setup for the enemy's subsequent remark about his "type." - "My apologies, but I'm the type who prefers cash in hand to money I might see someday."
  fixed (14_14_ford, first pass)
- [x] 18540:0a72 - Fia agrees and asks Ford to take care - The added repetition in "All right, all right" sounds impatient just as her genuine concern starts showing. Her second warning at 18540:0b5d should deepen that concern. - "All right. But don't push yourself too hard, will you?"
  fixed (14_14_ford, first pass)
- [x] 18560:06a0 - Ash acknowledges that someone in Daland finally recognized Ford's talent - "I took you for no knight" sounds stilted and weakens the callback to his earlier judgment of Daland's court. - "I never imagined they'd send you. I didn't think you were a knight, but it seems someone in Daland has an eye for talent after all."
  fixed (14_14_ford, first pass)
- [x] 10000:0135 - 「一日あたりの来客数はもっとも多かった時で」 Peak daily attendance - “The most customers we had ... was” sounds grammatically awkward for Reuter's precise report. - “Our highest daily customer count was {#70}{H093}{#10}.”
  fixed (b001)
- [x] 11100:0359 - 「でも仕方ないか、背に腹かえられないし…」 Necessity outweighs the expense - “Guess I've got no choice” compresses both clauses and loses the customer's reluctant justification. - “Whaaat? Why's it cost so much... Oh well, I can't do without it...”
  fixed (b001)
- [x] 11100:0412 - 「え～っ、そうなんだ…」 Drawn-out disappointment - The ellipsis marking the disappointed pause is missing. - “Aww, you are?... Oh well, I'll come back another time.”
  fixed (b001)
- [x] 11330:03c5 - 「あと{D1}日くらいかかりますね」 Polite estimate - “Let's see, days still to go” sounds like a menu label intruding into Ortega's speech. - “How many more days for {I1}? Oh, about {D1}, I'd say.”
  fixed (b001)
- [x] 11330:0533 - 「あと{D2}日くらいだな」 Casual estimate - “Days left” makes Gaia sound mechanical. - “{I2}? How many more days? About {D2}.”
  fixed (b001)
- [x] 11340:02ee - 「やめるんですか？」 Asking whether the customer has reconsidered - “You're stopping?” sounds as though Alef has already begun making something. - “Ohh, you've changed your mind?”
  fixed (b001)
- [x] 11340:0536 - 「あと{D5}日くらいかしら」 Fia wondering how much longer it will take - The stock “Days left” construction weakens her languid, speculative delivery. - “{I5} isn't done yet. How many more days, I wonder... Oh, about {D5}.”
  fixed (b001)
- [x] 11350:024e - 「孫と散歩じゃ」 An elderly speaker out walking with a grandchild - “Me grandchild, I am” imposes a conspicuous regional dialect on a simple old-man ending. - “Just out for a stroll with my grandchild.”
  fixed (b001)
- [x] 12000:057b - 「幼い頃を思い出させた故郷からの便り」 A letter that brought childhood memories back - “Bringing back my childhood” sounds unnatural. - “I looked back at the letter. I'd read it over and over. Word from home that brought back memories of my childhood.”
  fixed (b001)
- [x] 12000:06ac - 「突然の不幸と、俺の帰郷を懇願する言葉」 News of a sudden death and pleas to come home - “Was all sudden tragedy” sounds oddly dismissive at this emotional beat. - “The first letter I'd had from home in six years told of Dad's sudden death and begged me to come home.”
  fixed (b001)
- [x] 12000:0c4d - 「半ば睡魔に犯された意識の片隅に」 Memories surfacing as Alef dozes - The nested phrasing closely follows Japanese syntax and makes the narration cumbersome. - “The steady rhythm and sway of the wheels had me half asleep. Old memories began to surface.”
  fixed (b001)
- [x] 12000:1681 - 「大きなドアの前で足が止まった」 Alef stops at the door - “My feet stopped” is a literal rendering that reads awkwardly in English. - “I stopped in front of the big door. I may have been born here, but I'd practically run away from home and hadn't sent a word since. It felt pretty awkward.”
  fixed (b001)
- [x] 12000:1a78 - 「全く見覚えのない顔」 means a face Alef doesn't recognize at all - "I'd never seen before" establishes more than Alef knows at this point. - `The face in front of me wasn't the least bit familiar.`
  fixed (b002)
- [x] 12000:1efb - 「俺の声は彼女の耳に届いてないらしい」 means she apparently isn't hearing him - "My voice didn't seem to be reaching her ears" is overly literal and slows the joke. - `Apparently she couldn't hear a word I said. Still, I couldn't stand there listening to apologies that plainly meant 'Hurry up and go home.'`
  fixed (b002)
- [x] 12000:20a8 - 「６年という歳月は、ずいぶん人の姿を変えてしまうものらしい」 reflects on how much six years can change someone - Present-tense narration slips out of Alef's established past tense. - `Apparently, six years could really change the way a person looked.`
  fixed (b002)
- [x] 12000:20fa - 「僅かに昔日の面影が残る顔には眼鏡が掛かっている」 means Aroa wears glasses and barely resembles her younger self - "Her face ... now wore glasses" is awkwardly personified. - `My tiny little sister had grown almost beyond recognition. She wore glasses now, and I could barely see the little girl I remembered in her face.`
  fixed (b002)
- [x] 12000:2259 - 「店を取り仕切っている執事のロイター」 identifies Reuter as the steward managing the shop - Stacked appositives make the sentence cumbersome, and "runs" breaks the narrative tense. - `The old man behind Aroa bowed his head courteously. It was Reuter, the steward who ran the shop.`
  fixed (b002)
- [x] 12000:2536 - 「何となく気恥ずかしいものがある」 conveys mild mutual awkwardness - "It was somehow embarrassing" reads like a calque. - `Velda and I gave each other a little bow. I felt a little awkward about the whole thing.`
  fixed (b002)
- [x] 12010:0742 - 「それで義理は果たせるしな」 means Alef can fulfill his filial obligation by visiting the grave - "Square things with him" suggests settling a personal dispute or debt. - `Well, at least I'll have done my duty.`
  fixed (b002)
- [x] 12010:0bc2 - 「ちょっと顔を拝んでおこうかと思ってね」 is Barth's mock-courteous excuse to size up the heir - "Have a little look at his face" is unnecessarily literal. - `So I hear the heir's come home. Thought I'd drop by and see him for myself.`
  fixed (b002)
- [x] 12010:15e1 - 「借金を返す力がある」 refers to the shop's ability to generate enough money for repayment - "Has the power to repay" sounds unnatural in a financial discussion. - `Barth believes the shop can earn enough to repay the debt.`
  fixed (b002)
- [x] 12010:1821 - 「まだ１１才」 means only eleven years old - The glossary reserves digits for numbers above twelve. - `Aroa-sama is only eleven. She is far too young to manage a shop.`
  fixed (b002)
- [x] 12010:1ed6 - 「聞いちゃったのじゃないだろっ！」 angrily throws Aroa's words back at her - The English quotes only part of her phrase, making the retort clumsy. - `Don't give me that 'You heard about that'! There's no telling what'd happen to you with a guy like him!`
  fixed (b002)
- [x] 12010:263a - 「お前が犠牲になるのを黙って見てるわけにもいかない」 means Alef can't let Aroa bear the consequences - "Watch you be sacrificed" sounds unusually literal and melodramatic for his reluctant concession. - `...Well, I can't just stand by and let you pay the price.`
  fixed (b002)
- [x] 12010:26d1 - 「夜逃げっていう手もある」 jokes about fleeing their creditors under cover of darkness - "There's always skipping town by night" makes the punchline stilted. - `We could always skip town after dark.`
  fixed (b002)
- [x] 12010:2a92 - 「………そうか。」 is Alef's subdued response to learning that Cliff kept his room untouched - "Did he." sounds like a question with missing punctuation. - `...I see.`
  fixed (b002)
- [x] 12020:03ba - 「『お兄ちゃんが店を継ぐんだよ』」 quotes Aroa. The double quotation marks conflict with the glossary's punctuation mapping for 『』. - "Well, you are, aren't you? Aroa told me. 'Onii-chan's going to take over the shop,' she said."
  fixed (b003)
- [x] 12020:04e2 - 「なんて呼ぶのがいいかなぁ」 means Velda is wondering what to call him. "What would be a good thing to call you?" sounds unnecessarily cumbersome. - "Now, what should I call you?"
  fixed (b003)
- [x] 12020:0748 - 「ちょっと呼びづらいんだけど…」 conveys discomfort addressing him as Master. "Hard to say" can suggest a pronunciation problem. - "I'd feel kind of funny calling you that..."
  fixed (b003)
- [x] 12020:0934 - 「顔を出しておいた方がいいわよ」 is friendly advice to visit the trader. "Show your face" sounds unnecessarily reproachful. - "You should stop by the trader's. We count on them for all sorts of things, like getting materials and selling weapons."
  fixed (b003)
- [x] 12020:09be - 「明日からは店を開ける」 means the shop reopens tomorrow. "Opening up again from tomorrow" is awkward American English. - "Grandpa says we're reopening tomorrow. Things are sure to get busy, so now's your chance to take it easy!"
  fixed (b003)
- [x] 12020:1348 - 「ウソがつけねえんだから」 is Mash's blunt excuse. "I ain't able to lie" sounds labored. - "Can't help it. I ain't much of a liar. Ya think I don't know this shop's about to go under?"
  fixed (b003)
- [x] 12020:17cf - 「明日から忙しくなるけど」 means things will get busy starting tomorrow. "It'll be busy from tomorrow" reads like a calque. - "Ahaha, maybe not! But now it looks like we can open the shop properly. Things'll get busy tomorrow. Think you can handle it?"
  fixed (b003)
- [x] 12020:1926 - 「ガキの頃から店の手伝いをやらされてた」 describes being obliged to help as a kid. The passive construction with "ever since" is awkward given his six-year absence. - "I'll be fine. I had to help out in the shop when I was a kid. I'm a bit out of practice, but I'll manage somehow."
  fixed (b003)
- [x] 12020:19d9 - 「ま、そうでないと困るけどね」 is a teasing reminder that they need him to be dependable. "Not that we could do with anything less" is stiff for Velda. - "Well, don't you sound dependable! Good thing, too, or we'd be in trouble."
  fixed (b003)
- [x] 12030:02ad - 「女に続けられる仕事ではない」 claims a woman cannot keep doing the job. "No job for a woman to stick at" sounds awkward and weakens the speaker's stern delivery. - "If you do not wish to be looked down on, it is high time you gave up adventuring. No woman can last in this profession."
  fixed (b003)
- [x] 12030:07df - 「あんたの馬鹿にしてる女ってのがどこまでやれるか」 is Anita's personal challenge. "One of these women you look down on" makes the taunt unnecessarily wordy. - "I'll show you what this woman you're looking down on can do!"
  fixed (b003)
- [x] 12030:0afc - 「あんたとは関係ないが」 distinguishes Anita from her equipment. "You, nothing" and "cause some incident with our goods" sound translated. - "You? Nothing. But that armor and sword are my business. If you get into trouble with our gear, it makes trouble for us, too."
  fixed (b003)
- [x] 12030:0c1e - 「昨日からまた関係者になった」 means Alef became involved with the shop again yesterday. "As of yesterday, I do again" is an awkward continuation of "I've had nothing to do with it." - "I was away from the shop for about six years. As of yesterday, I'm back."
  fixed (b003)
- [x] 12030:0e1b - 「いろいろ世話になってたんだ」 means the shop has helped Anita a lot. "Doing me all kinds of good turns" sounds dated for her breezy voice. - "You guys have helped me out a lot since last year. When Cliff died, I wondered what'd happen to the shop. Glad to hear you're keeping it open!"
  fixed (b003)
- [x] 12040:0454 - 「普通に教会に入ってくる」 gently teases Alef about entering church normally for once. "Like a normal person" makes the priest sound more insulting than intended. - "My, my. It's rare to see you come into church so calmly."
  fixed (b003)
- [x] 12040:0294 - 「召された者への礼儀」 means showing proper respect to the deceased. "A courtesy owed to the one who was called" sounds impersonal and cumbersome even for the priest. - "Please return Bezel-san's body to the earth as soon as you can. It is a way of honoring the departed, and it is for your sake as well."
  fixed (b003)
- [x] 12040:0fe6 - 「自分の気持ちに整理がつくまでは」 means until she sorts out her feelings. "Settle my own feelings" sounds unnatural. Suggested EN "Yes, until I find a way... No, I intend to go on until I can sort out my feelings."
  fixed (b004)
- [x] 12040:162b - 「はぁ…」 is a hesitant acknowledgment. "Uh... right..." adds a second pause and sounds more dismissive. Suggested EN "Uh-huh..."
  waived: the doubtful pause is Alef humoring the priest, who answers it with "you'll come to see before long"
- [x] 12050:045f - 「いろいろ迷惑かけることになると思うんでよろしくな」 is a courteous request for help. "You'd likely be a lot of bother" makes Reuter sound personally disparaging. Suggested EN "Reuter-san was in here earlier and told me about you. Said you folks might be asking a few favors of me and to look out for ya."
  fixed (b004)
- [x] 12050:0e31 - 「どうせ３倍くらいの値札つけるんだから」 means he'll put it up for roughly triple the price anyway. "You'll only stick a price tag on it for three times that" is cumbersome. Suggested EN "That's still a bargain. You'll put it up for three times that anyway."
  fixed (b004)
- [x] 12050:11ec - 「発掘ぅ？」 draws out the word in mock disbelief. The English loses some of Grad's teasing delivery. Suggested EN "Excavaaate? Tomb robbing, you mean!"
  fixed (b004)
- [x] 12050:1238 - 「口は災いの元って知ってる？」 invokes a familiar proverb as a veiled warning. "Ever heard that loose lips cause trouble?" sounds like a half-remembered proverb. Suggested EN "You know what they say about loose lips?"
  fixed (b004)
- [x] 12050:135a - 「旧文明のやつか？」 asks whether the ruins date from the old civilization. "Old civilization ruins" is an awkward noun cluster. Suggested EN "Say, are these ruins from the old civilization?"
  fixed (b004)
- [x] 12050:14db - 「１０００年以上も昔」 means over 1,000 years ago. Spellings of numbers above twelve must use digits. Suggested EN "Do you mind not making me sound like a crook? Sure, I don't have permission. But how am I supposed to get it from people who died over 1,000 years ago?"
  fixed (b004)
- [x] 12060:01e1 - 「俺だよ、俺。」 is excited, emphatic repetition. "It's me, me!" sounds unnatural in English. Suggested EN "Alef, it's me! It's me! Don't ya remember?"
  fixed (b004)
- [x] 12060:0b28 - 「そういうしょーも無いことだけ思い出してどうするんだよ。」 is an indignant complaint about Alef remembering only embarrassing incidents. "What good's it do to remember" sounds overly literal. Suggested EN "Aw, why'd ya have to remember dumb stuff like that of all things!?"
  fixed (b004)
- [x] 12070:0590 - 「昔より本の数は増えてるぞ」 means the bookseller has more books now. "I've more books" sounds unusually British for the American English style. - "I've got more books than I used to. Books on management, books for smiths... Come browse whenever you like."
  fixed (b005)
- [x] 12070:0686 - 「最近、結構珍しい本を売りに来てくれる常連がいてな」 introduces a regular who brings in rare books. "Lately I've a regular" is awkward. - "But lately one of my regulars has been bringing in some pretty rare books to sell."
  fixed (b005)
- [x] 12070:095a - 「１０００ぐらいでいいかい？」 offers roughly a thousand. The number lacks the glossary's thousands separator. - "Let's see, would 1,000 do?"
  fixed (b005)
- [x] 12070:1514 - 「背に腹は代えられませんからね」 means Ford has little choice given his circumstances. "Needs must when the devil drives" sounds archaic even for Ford. - "Well, yes... They're from the library my late father left me, so I'd rather not sell them. But I do need the money. I'm afraid I have little choice."
  fixed (b005)
- [x] 12080:015c - 「昔はもっとものものしかった」 recalls a more heavily guarded, tense atmosphere. "More imposing" suggests the castle's appearance. - "Huh, it's quiet here. The guards used to be out in force. I guess that's what peace does."
  fixed (b005)
- [x] 12080:092d - 「もう、後には引けんぞ…」 is a close variant of the glossary's fixed phrase. - "There's no turning back now..."
  fixed (b005)
- [x] 12080:1ad1 - 「明日からはきちんと店を開けることができます」 means they can officially open tomorrow. "Open the shop for proper business" sounds unnatural. - "You have been formally recognized as the heir, Alef-sama. Starting tomorrow, we may officially open for business."
  fixed (b005)
- [x] 12081:0361 - 「あんまり話しかけないでくれ」 is a blunt request to stop bothering the guard. "Don't talk to me so much, please" sounds awkwardly meek. - "Give the chatter a rest, will you?"
  fixed (b005)
- [x] 12090:01f6 - 「素直に聞く」 means listening without objection. "Like a good boy" adds a patronizing note. - "Hear him out"
  fixed (b005)
- [x] 12090:0447 - 「限りある日数で効率よく稼ぐためには」 means making the most of the little time available to earn money. "Earn efficiently in the limited days" reads like a literal translation. - "To make the most of the time we have left, we must attract some big customers."
  fixed (b005)
- [x] 12090:04d1 - 「小口の客相手にちまちま稼いでたら」 means earning a little at a time from small orders. "Small sales to small customers" is repetitive and slightly ambiguous. - "Makes sense. If we're scraping by on little orders, we'll never have enough time."
  fixed (b005)
- [x] 12090:0797 - 「こっちの思惑通りに活躍してくれる」 means achieving the exploits the shop is counting on. "Make a name" feels incomplete here. - "But are there really that many adventurers who'll make a name for themselves just like we're hoping?"
  fixed (b005)
- [x] 12090:0e20 - 「そういえばそうでしたな。では、お客様の応対については」 acknowledges Alef's reminder and moves on - "That is so. Then, as for attending to customers" sounds mechanically translated even for Reuter - "Ah, so it was. Please ask Velda how to attend to customers. Now, Velda, I leave it to you."
  fixed (b006)
- [x] 12090:123a - 「せっかくいいとこに来てくれたんだし」 makes Anita's arrival an opportunity to practice - "She's come at such a good time, after all" is stiff for Velda's brisk patter - "Serving a customer, silly. We've got the perfect chance! Besides, Anita's one of the six adventurers, so you'll be seeing plenty of her."
  fixed (b006)
- [x] 12090:1ad2 - 「今度は安くしてよ」 asks for a better price next time - "Go cheaper" is awkward bargaining language - "Hmm, well, I guess that's about right. I'll be back, so give me a better price next time!"
  fixed (b006)
- [x] 12090:22ef - 「ガキの頃からやってたせいか」 recalls childhood experience - "I've done it since I was a kid" implies uninterrupted practice despite the six-year absence - "I guess so. I started when I was a kid, so it all sort of comes back to me."
  fixed (b006)
- [x] 12090:23ab - 「張り切っていこーか」 is a cheerful rallying cry - "Get fired up and keep it going" feels wordy and ends flatly - "Well, we're off to a good start! Let's keep it up!"
  fixed (b006)
- [x] 12090:2767 - 「カタナのアカギが切れてる」 identifies the katana that's out of stock - "Akagi, the katana" is an awkward appositive - "We're out of Akagi katanas. Could you go ask Mash to make some? I've got cleaning to do, so..."
  fixed (b006)
- [x] 12090:2edf - 「荷物をぶちまけちゃって」 means Althea scattered her belongings everywhere - "Spilled her luggage" is unnatural English - "Oh, you could hear it all the way in the smithy? This girl went and dropped her things all over the floor..."
  fixed (b006)
- [x] 12090:3377 - 「う゛ぅぅ…」 is a tearful sound as Althea thanks Velda - "Uuugh" risks sounding disgusted - "Sniff... Thank you so much."
  fixed (b006)
- [x] 12090:3ce6 - 「職人の紹介を頼んだら」 means asking Glinda to recommend a crafter - "Refer a crafter to you" sounds bureaucratic for Alef - "So you asked this Glinda to recommend a crafter, and this is who showed up."
  fixed (b006)
- [x] 12090:43c5 - 「仕事場の方でも見せてやって」 casually asks Velda to show Althea her workplace - "Or something" makes Alef sound unnecessarily dismissive - "Velda, why don't you show her the workroom?"
  fixed (b006)
- [x] 12090:4afe - 「どうせなら武器職人を雇って欲しかったぜ」 expresses Mash's preference given the decision to hire - "If you're gonna hire, I wish you'd got" mixes tenses awkwardly - "If you were gonna hire someone, I wish you'd hired a weaponsmith. Then I could take it easy."
  fixed (b006)
- [x] 12090:4c71 - 「やっと使う機会が来たってわけ」 means they finally have a chance to use the room. The passive construction is cumbersome for Velda. - "Well, they make different things. Besides, Cliff-san set this room aside for an item workshop, and now we finally get to use it!"
  fixed (b007)
- [x] 12100:0bc2 - 「貸し………」 is Alef's stunned echo of the loan. "Lent him..." sounds incomplete in an awkward way. - "A loan..."
  fixed (b007)
- [x] 12100:22bf - 「とは言ったものの、あの莫大な金額をどうやって返済したものか…」 shifts into present tense in Alef's reflective narration. - "That's what I'd told her, but how was I supposed to pay back a fortune like that..."
  fixed (b007)
- [x] 12300:042f - 「アレフ様に会って頂こうと思ってな」 is Reuter explaining why he brought Ortega along. "Have him meet" is stiff and indirect. - "Yes, I thought I would introduce him to Alef-sama."
  fixed (b007)
- [x] 12300:0563 - 「いろいろとあってこっちに出てきたそうです」 is a discreet explanation that Ortega subsequently picks up on. The current wording is labored. - "He was a weaponsmith in the town of Fin, but one thing led to another, and here he is."
  fixed (b007)
- [x] 12300:062f - 「いろいろ…まぁ店がなくなっちまったんですけどね」 echoes Reuter and says the shop is gone. "Went under" specifies financial failure without clear support. - "One thing led to another... Well, the shop's gone, for one thing. Still, a man needs money to get by, so I came all the way out to Daland."
  fixed (b007)
- [x] 12300:084e - 「三十年以上」 means over 30 years. The glossary requires digits above twelve. - "That's about it. I don't mean to brag, but I've made my living as a weaponsmith for over 30 years now, so I do know my trade."
  fixed (b007)
- [x] 12300:0cfe - 「今までの仕事で得た顧客」 means an established clientele. "Won through his work until now" is awkward. - "He has built up a clientele of his own over the years. Once they learn he is working here, they may well become our customers."
  fixed (b007)
- [x] 12300:0e36 - 「ロイターがそこまでいうんなら」 refers to Reuter's emphatic endorsement. "Go that far for him" sounds like a personal favor. - "All right. If you think that highly of him, Reuter, he can work for us."
  fixed (b007)
- [x] 12300:10f6 - 「きっとすごい職人さんなんだよ、あの人」 has a conversational Japanese afterthought that reads awkwardly as "that man!" in English. - "If Grandpa's singing his praises like that, he must be one amazing smith!"
  fixed (b007)
- [x] 12310:0bd3 - 「いやあ、助かったよ、よくきてくれた」 is Marcus shamelessly pretending he expected Alef. "Man, am I saved!" sounds translated. - "Boy, am I glad to see you, pal! You got here just in time!"
  fixed (b007)
- [x] 12310:12cb - 「話が分かる人だな、あんたは！」 expresses delighted approval. "You're a guy who listens to sense, you are!" is clunky for Marcus. - "You mean it!? Now there's a guy who knows a good deal, pal!"
  fixed (b007)
- [x] 12320:06df - 「明日からでも店に来るといいよ」 offers Fia a start as early as tomorrow. "Come by the shop from tomorrow" is unnatural American English. - "Well, if it means that much to you, she can work here. You can start tomorrow if you like."
  fixed (b007)
- [x] 12330:047e - 「ろくでもない仕事をやらされとった」 Gaia has been forced to do lousy work. "I've been made to do no-good work" is stiff and unnatural for his dry, plain voice. - "They've had me doing lousy work long enough. I'd like some decent work for a change."
  fixed (b008)
- [x] 12330:04ef - 「厚かましいことこのうえないが」 Gaia acknowledges his considerable nerve in showing up unannounced. "I know it's a lot of nerve" is awkward. - "I know I've got some nerve turning up out of the blue like this, but would you give this old wreck a try for a while?"
  fixed (b008)
- [x] 12330:0623 - 「何を頼むのかと思ったらこういうことか」 Alef finally understands what Crave came to ask. "And this is what it is" sounds mechanical. - "So that's what you came bursting in here to ask me."
  fixed (b008)
- [x] 12330:09b4 - 「明日からよろしくお願いします」 Alef politely welcomes Gaia aboard. "From tomorrow" is unnatural in American English. - "Yeah. We'll be counting on you starting tomorrow, Gaia-san."
  fixed (b008)
- [x] 12330:0a1d - 「こちらこそよろしく頼む」 Gaia reciprocates the greeting. "And I on you" sounds excessively formal for him. - "Likewise."
  fixed (b008)
- [x] 12340:0495 - 「ひどい疲れも一発でふっとびますよ」 Althea excitedly promises instant relief from exhaustion. "Even terrible fatigue will be blown away in one go" is a cumbersome calque. - "That's right! Drink this and it'll heal any injury! Even if you're exhausted, you'll feel better in a flash!"
  fixed (b008)
- [x] 12340:0871 - 「薬って苦手なの」 Velda dislikes taking medicine. "I'm no good with medicine" could suggest a lack of medical expertise. - "I hate taking medicine. Sorry!"
  fixed (b008)
- [x] 12340:09e9 - 「アレフが飲むのがスジってもんでしょ」 Velda insists Alef should be the one to drink it. "By rights" sounds unusually stiff for her. - "H-hey, what's gotten into you!? You're the one who's supposed to drink it, Alef!"
  fixed (b008)
- [x] 12340:0fed - 「ふにゃ～～～。」 Aroa gives a woozy, incoherent moan. "Funyaaaaah" reads like untranslated Japanese. - "Nyaaaaah..."
  fixed (b008)
- [x] 12360:02ed - 「うひゃひゃひゃひゃひゃひゃひゃ。」 Velda cackles uncontrollably. "Uhyahyahyahyahyahyahya!" is difficult to recognize as laughter in English. - "Wahahahahahaha!"
  fixed (b008)
- [x] 12360:05f2 - 「せっかくの休みになにをやってるんだか…」 Alef ruefully reflects on wasting his day off. "Use a precious day off" sounds translated. - "In the end, I spent the whole day looking after Velda. So much for my day off..."
  fixed (b008)
- [x] 12370:03c0 - 「積もったらいいなぁ。」 Velda hopes the snow accumulates. "Sticks" is more idiomatic in American English. - "I hope it sticks."
  fixed (b008)
- [x] 12370:051f - 「仕事先でこの雪を見てるのかなぁって。」 Velda wonders whether the adventurers are watching the snow wherever their jobs have taken them. "Where they work" sounds like a fixed workplace. - "I was wondering if they're seeing this snow wherever they are."
  fixed (b008)
- [x] 12370:06d8 - 「ここに戻ってきたときは嫌がってたのにね、この仕事。」 Velda recalls Alef's initial reluctance to run the shop. The detached "This work" awkwardly copies the Japanese word order. - "You hated this job when you first came back, didn't you?"
  fixed (b008)
- [x] 12370:08b5 - 「みんな、頑張ってるかな…」 The emphasis is on everyone's efforts. "Doing all right" leans toward their welfare. - "I wonder if everyone's still giving it their all..."
  fixed (b009)
- [x] 12380:0050 - 「やけにはっきりと目覚めている」 "Deep asleep" and "strangely, clearly awake" sound awkward together. - "I hated that feeling. I was sound asleep, yet part of my mind was strangely wide awake."
  fixed (b009)
- [x] 12380:0177 - 「やたらと鮮明なあの時の夢。」 The repeated "that" makes the fragment clumsy. - "That dream of the accident, all too vivid."
  fixed (b009)
- [x] 12390:01c9 - 「ワシの目に狂いはなかったようだ」 "My eye didn't fail me" sounds translated. Barth is congratulating himself on his judgment. - "Oho, I see I was right about you. You're quite the businessman."
  fixed (b009)
- [x] 12390:0e28 - 「いってらっしゃーい。」 Stretching the final consonant in "laterrr" sounds like a growl. - "See you laaater!"
  fixed (b009)
- [x] 12390:113d - 「他所でもおまえさんとこの商品は受けがいい」 "Go down well" is less natural in American English for merchandise. - "I'll bet it is. Your goods are a hit in other towns too."
  fixed (b009)
- [x] 12390:1385 - 「二時間経過。」 A conventional time card would give the joke a cleaner landing. - "Two hours later."
  fixed (b009)
- [x] 12390:173b - 「おめでとー！！！」 Stretching the final s in "Congratulationsss" suggests a hiss. - "Congratulaaations!!!"
  fixed (b009)
- [x] 12390:18a0 - 「見事に借金を返しきったお祝いですよ。」 "Your paying off the debt so splendidly" is stiff even for Reuter. - "To celebrate your remarkable success in paying off the entire debt."
  fixed (b009)
- [x] 12390:2458 - 「無茶するなよ。」 The English sounds like a formal reprimand during a tender exchange. - "Don't push yourself like that."
  fixed (b009)
- [x] 12390:24c2 - 「アロアにこんなに心配かけちまったんだからな。」 "I made you worry this much" is a calque. - "No, I'm the one who should apologize. I've put you through a lot, Aroa."
  fixed (b009)
- [x] 12390:278e - 「明日からまた頑張ろうね。」 "Do our best again from tomorrow" is unnatural English. - "Then let's get back to work tomorrow and give it our best!"
  fixed (b009)
- [x] 12390:3171 - 「励ましの言葉に手を振って応える。」 "Waved back at her words of encouragement" is overly literal. - "I waved back as she called out to me. But I couldn't hear Aroa's voice."
  fixed (b009)
- [x] 12390:32b8 - 「大きな声。」 "A loud voice" reads like a stage direction and loses Alef's surprise. - "So loud. I hardly ever heard her raise her voice like that."
  fixed (b009)
- [x] 12390:33b0 - 「俺の帰るべき場所はそこにあり」 "The home I had to return to was there" is cumbersome and suggests obligation more than belonging. - "I didn't need to turn around. I knew where I belonged, and someone was waiting for me there."
  fixed (b009)
- [x] 12400:0661 - 「ちゃんと言わなきゃだめだよ」 means Velda wants Alef to make sure he tells Aroa. "Tell Aroa properly" sounds translated. - "But make sure you talk it over with Aroa, okay? She's the one who worries about you the most, Alef."
  fixed (b010)
- [x] 12400:0d4d - 「無茶するなよ」 is a worried admonition immediately after Aroa falls. The English sounds unusually formal for Alef. - "Don't push yourself like that."
  fixed (b010)
- [x] 12400:1132 - 「材料の仕入れにでも行ってくるよ」 means going out to stock up on materials. "Buy in some materials" is awkward in American English. - "Well, now that that's settled, I'll go stock up on materials."
  fixed (b010)
- [x] 12400:1a5a - 「励ましの言葉に手を振って応える」 describes waving in response to encouragement. "Waved back at her words" is stiff. - "I waved back as she called out to me. But I couldn't hear Aroa's voice."
  fixed (b010)
- [x] 12410:0223 - 「さぁ、考えてないよ」 conveys Alef's defeated uncertainty. "Who knows. I haven't thought." sounds incomplete. - "I don't know. I haven't thought about it."
  fixed (b010)
- [x] 12420:00de - 「さみしい思いさせるのもあと少し」 carries Ylis's tenderness and sense of responsibility for Bezel's loneliness. "You'll only have to be lonely" sounds detached. - "I won't leave you lonely much longer. Soon we'll be able to live together again."
  fixed (b010)
- [x] 12420:01d5 - 「これも神様が決めたことなんだから」 is Bezel's gentle acceptance of divine will. The English is rather mechanical. - "Don't cry, Sis. This is God's will, too."
  fixed (b010)
- [x] 12420:06c3 - 「姉さんをおいていかないで」 means begging Bezel not to leave his sister behind. "Don't go without your big sister" sounds too much like an ordinary outing. - "Please, I'm begging you, don't leave me alone. Don't leave your big sister behind."
  fixed (b010)
- [x] 12430:0230 - 「客商売」 means a business dealing directly with customers. "The customer trade" is unidiomatic. - "Don't pull that face. You'll never make it in business if you treat your customers like that."
  fixed (b010)
- [x] 12430:06b3 - 「まだ開拓の手が一切入っていない場所」 means completely undeveloped territory. "No settler has ever set a hand to" is a strained calque. - "The area is still entirely undeveloped. I'd say it's well worth investigating."
  fixed (b010)
- [x] 12430:0a15 - 「人選はお前さんにまかせるよ」 entrusts Alef with selecting the adventurers. "The choice of people" is unnecessarily cumbersome. - "Exactly. I'll leave the selection to you."
  fixed (b010)
- [x] 12430:1679 - 「それを確かめるために調査してもらうんだろ」 is a straightforward reminder of the expedition's purpose. The English repeats itself awkwardly. - "That's what we're sending them to find out, isn't it?"
  fixed (b010)
- [x] 12440:0785 - 「護ってって言ったのにぃ」 echoes Ylis's earlier request to Bezel. Repeating "watch over" would strengthen the comic callback. - "But I asked you to watch over meee..."
  fixed (b010)
- [x] 12440:08c0 - 「あなたが護ってくれているおかげよ」 completes the same callback. "It's because you are protecting me" feels stiff for Ylis speaking tenderly to Bezel. - "Phew, I managed to drive them off somehow. Thank you, Bezel. I knew you were watching over me."
  fixed (b010)
- [x] 12450:020c - 「まだお宝を見つけたと決まったわけじゃない」 means the others may not have found the treasure yet. "Nobody says" awkwardly implies a report from someone else. - "But that doesn't mean they've found the treasure yet. If I hurry, I might still get my hands on something!"
  fixed (b010)
- [x] 12450:113a - 「このもって行き場のない気持ち」 conveys Crave's pent-up frustration after expecting a big fight. "All these feelings" makes him sound unexpectedly introspective. - "What am I s'posed to do with all this pent-up energy now? Sheesh..."
  fixed (b010)
- [x] 12450:17cd - 「長い間、人の望みを叶えてきたが」 means the Tower has granted people's wishes for a long time. "Long have I granted the wishes of men" sounds archaic against its formal modern voice. - "I have granted people's wishes for many years, but you are the first to wish for such a thing."
  fixed (b011)
- [x] 12450:2057 - 「仕方がないよ、事実なんだし」 is a matter-of-fact dismissal. "That's the facts" sounds awkward even for Eimie. - "Can't help it. Those are the facts."
  fixed (b011)
- [x] 12450:255c - 「なにか証拠の品さえ持って帰らんとな」 specifies bringing back an object as proof. "Some proof" loses that concrete detail, and "the fee is paid" sounds stiff even for Lasting. - "We'll be paid for finding the Tower. We must bring back something to prove it."
  fixed (b011)
- [x] 12510:08b8 - 「一時はどうなることかと思ったけどねぇ」 expresses worry about how things would turn out. "What would become of them" risks referring to the bandits in the preceding message. - "Thank goodness. For a while there, I didn't know how things would turn out. Even adventurers come in handy now and then."
  fixed (b011)
- [x] 12510:1cc4 - 「つまんなーい！」 is a drawn-out complaint of boredom. "No faaair!" adds an accusation. - "I'm boooored!"
  fixed (b011)
- [x] 12510:1e0b - 「以前に比べて、最近は生臭い依頼が多くなった」 says unsavory jobs are becoming more frequent. "Compared to before ... lately" is cumbersome, and "too" attaches to the wrong thought. - "I've been getting a lot more dirty jobs lately. Is that another sign of all the trouble brewing in the world?"
  fixed (b011)
- [x] 12510:21e6 - 「やっとのおもいでそこの発掘権を手に入れたというのに」 emphasizes the effort spent obtaining excavation rights. The English opening makes diplomatic relations sound like the result of that effort. - "I finally secured the excavation rights there after considerable trouble. But relations between Daland and Despina have grown strained lately, and I can hardly begin work now."
  fixed (b011)
- [x] 12530:0665 - 「いくつか新しいのも入ってるから」 - "New things are in" sounds generic and loses some of Grad's hearty sales patter. - "Got some new goods in too, so take your time and have a look, eh?"
  fixed (b012)
- [x] 12530:0955 - 「新しい商品を入れてみたんだ」 - "I've put in some new stock" is an awkward retail expression. - "I've got some new stock in. Why not try some, eh?"
  fixed (b012)
- [x] 12540:0be8 - 「俺のところは商売あがったりだよ」 - "The ruin of my trade" sounds stiff for the tavern keeper. - "You might make a tidy profit, but I'd be out of business."
  fixed (b012)
- [x] 12540:0d9c - 「おう、アレフ」「すごい借金」 - "Oho" and "some frightful debt" sound overly theatrical for this casual greeting. - "Hey, Alef! I hear you're up to your ears in debt."
  fixed (b012)
- [x] 12540:102d - 「まだまだ駆け出しだから」 - The comma splice weakens the worried delivery. - "I wonder if she'll be all right. She's still so green. She really ought to stay away from dangerous jobs."
  fixed (b012)
- [x] 12540:10d2 - 「ゾンビやファントムなんかのアンデッドの怪物」 - "Your zombie or your phantom" is an unnatural way to introduce examples. - "Undead monsters like zombies and phantoms are a real pain to fight, but with a weapon made just for killing them, it's a breeze."
  fixed (b012)
- [x] 12540:1505 - 「今、懐が寂しいのだ」 - A conventional expression for being short of money. "My purse is feeling lonely" reads like a literal translation. - "Sorry, Alef. Could you stand me a drink? My purse is rather light just now."
  fixed (b012)
- [x] 12540:15fa - 「世が世なら」 - Here the speaker imagines Ford's prospects had his family escaped ruin. "In other times" suggests a different historical era. - "Seems his dad got caught up in a power struggle and the family was ruined. If things had gone differently, he'd be a knight by now."
  fixed (b012)
- [x] 12540:1939 - 「とりかえしのつかない罪」 - "Crimes past mending" is an awkward collocation. - "Most just lost their livelihood when the war ended, but some were ruined in power struggles, and others were stripped of their rank for unforgivable crimes."
  fixed (b012)
- [x] 12540:1c72 - 「魔法の宿った武器」「高くてなかなか手が出ない」 - The English switches from a singular weapon to plural "they." - "That's why enchanted weapons come in handy, but they're so expensive I can hardly afford one..."
  fixed (b012)
- [x] 12540:216a - 「ドラゴン専用の武器」 - "Weapons made just for dragons" could mean weapons for dragons to wield. Make their purpose explicit. - "And once folk started making weapons just for hunting dragons, they were gone before you knew it..."
  fixed (b012)
- [x] 12540:2561 - 「幻の存在になっちまった」 - "They're next to a legend" is unidiomatic. - "Humans killed so many of 'em, they're practically a legend now. I'd sure like to see one, just once, before I die."
  fixed (b012)
- [x] 12540:2847 - 「おとぎ話って夢を信じていられた」 - "Believe in the dreams in fairy tales" is cumbersome. Preserve the dream motif for the following line. - "When I was a kid, I could dream about fairy tales coming true, but at my age..."
  fixed (b012)
- [x] 12560:0590 - 「あんまり話しかけないでくれ」 - "Don't talk to me so much" sounds like a personal complaint. The guard is worried about being caught chatting. - "Keep it short, will you?"
  fixed (b012)
- [x] 12560:0a8a - 「こうも重たい物を毎日身につけてたんじゃ疲れて仕方がないよ」 - The introductory participial phrase makes the complaint sound stilted. - "Wearing something this heavy every day wears me right out."
  fixed (b012)
- [x] 12560:0c04 - 「今や冒険者の独壇場だな」 - "Now it all belongs to adventurers" is vague. - "Hunting monsters and thieves used to be a knight's job. These days, adventurers have it all to themselves."
  fixed (b012)
- [x] 12560:1202 - 「バスク様が治めているフィンの街」 - "The town of Bask-sama" conveys his role as ruler awkwardly. - "I hear former knights are gathering in Fin. That's the town ruled by Bask-sama, His Majesty's brother."
  fixed (b012)
- [x] 12560:135b - 浮かばれないモンスター refers to monsters unable to rest in peace. "Restless monsters" can sound merely agitated, and the opening sentence reads awkwardly. - "That's because so many monsters used to haunt the battlefields. With things this peaceful, though, that treatment's no use."
  fixed (b013)
- [x] 12560:1517 - ふぅ expresses a weary sigh about an unwelcome posting. "Phew" suggests relief. - "Haah... They're shipping me off to a border fort next month."
  fixed (b013)
- [x] 12560:19cb - 戦争の火種 means something that could spark a war. "Turns into the spark for a war" is cumbersome. - "It hasn't caused any serious trouble yet, but if this sparks a war..."
  fixed (b013)
- [x] 12560:1a58 - 同盟が結ばれる means forming an alliance. "Sign a full alliance" is an awkward collocation. - "They say Despina and Daland will form a full alliance soon. You think it's true?"
  fixed (b013)
- [x] 12600:0406 - 作れるアイテムは…増えていく means the range of craftable items expands. "Make more items" could suggest increased production volume. - "Buy books on weapons and items at the old bookshop, and our craftsmen will learn to make new things."
  fixed (b013)
- [x] 12600:0d93 - 作っておいて損は無い means it's worth making some in advance. "Keep some made" sounds unnatural and loses Velda's conversational recommendation. - "Items earn us less than weapons, but lots of people want them, so I think it's worth making a few ahead of time."
  fixed (b013)
- [x] 12600:0e10 - なるべく切らさない means to avoid running out whenever possible. "Try not to ever run out" is clunky. - "Everybody needs medicine, so try to keep it in stock!"
  fixed (b013)
- [x] 12600:0f45 - お客さんが入ってきやすい店造り means creating a welcoming shop. "An easy place to walk into" sounds like physical accessibility. - "Want to bring in customers? Stock good products. Sell them at fair prices. And make the shop look inviting!"
  fixed (b013)
- [x] 12600:1f15 - 普段以上の売り上げ means higher sales than usual. "Rise above the usual" reads awkwardly. - "If you succeed in making a popular product, you can expect higher sales than usual."
  fixed (b013)
- [x] 12600:1ff4 - 力のあるものもあります specifies that some pictures and plants attract customers. The English makes the effect sound uncertain for any decoration. - "Certain pictures and potted plants sold by the trader can also attract customers."
  fixed (b013)
- [x] 12600:2713 - 「できれば…ありがたいのですがね」 expresses a courteous hope. The two conditional phrases make Reuter sound unnecessarily repetitive. - "I would be most grateful if this peace could last forever."
  fixed (b014)
- [x] 12600:2949 - 「『塔』の存在を確かめる」 means to ascertain whether the Tower exists. "Prove that the Tower exists" implies greater certainty about Cliff's starting assumption. - "It seems Cliff-sama was so keen to explore the ruins because he wished to learn whether the Tower truly existed."
  fixed (b014)
- [x] 12600:2bf4 - 「自信をもっていいのではないですかな」 gently encourages Alef. "You may have confidence in yourself" sounds like permission. - "I daresay you have every reason to be confident."
  fixed (b014)
- [x] 12600:3058 - 「今後の経営の参考に」 means as a reference for managing the shop. The comma and "from now on" make the suggestion cumbersome. - "Why not buy it as a guide to running the shop?"
  fixed (b014)
- [x] 12600:33b3 - 「それで身体を壊しちゃって」 explicitly links Father's illness to overwork. "And then he ruined his health" sounds more detached than Aroa's worried recollection. - "Father worked much too hard after we got into debt. That's how he got sick..."
  fixed (b014)
- [x] 12600:3f41 - 「古代アメリカ遺跡」 means the ruins of ancient America. "The ancient America ruins" is awkward English. - "I dug up this very tome exploring the ruins of ancient America in the Great Sand Sea!"
  fixed (b014)
- [x] 12600:4691 - 「ギブアップさせてやるぞ」 is a boast about making Alef surrender. "Make you give up with even better material" is clumsy. - "You win this time, but my next joke will have you crying uncle!"
  fixed (b014)
- [x] 12600:564c - 「メガネにはメガネーんです！」 means he can't resist glasses. The English pun works but drops his fondness for them. - "I can't resist glasses! They're spec-tacular!"
  fixed (b014)
- [x] 12610:0438 - 「あこぎな店だな」 condemns the shop's unscrupulous pricing. "What a grasping shop" sounds unnatural even for Radish's formal register. - "What outrageous prices. I shall take my leave."
  fixed (b014)
- [x] 12610:0dee - 「失礼な店ね」 expresses indignation at the service. “What a rude shop” sounds translated. - “How rude!”
  fixed (b015)
- [x] 12610:0f6e - 「良い商品を揃えておいてね」 asks for worthwhile merchandise. “Good products” sounds corporate for Sigourney's conversational register. - “Have some good merchandise in stock for me by then.”
  fixed (b015)
- [x] 12610:1b37 - 「随分と若い主人だな」 expresses surprise at the owner's youth. “You're a very young owner” is stiff even for Todd. - “... You're awfully young to be running a shop.”
  fixed (b015)
- [x] 12610:1d41 - 「冗談は相手を見て言うことだな」 is a pointed warning. “Choose who you joke with” lacks menace. - “Watch who you joke with. At the wrong time and place, it could cost you your life.”
  fixed (b015)
- [x] 12610:1f33 - 「いいのがあれば買わせて貰うぞ」 makes the purchase conditional on finding something good. “If it's good, I'll buy” has a vague antecedent and an abrupt ending. - “I'll be back at the end of May. If you've got anything good, I'll buy it.”
  fixed (b015)
- [x] 12610:232c - 「これからも引き続きよろしくお願いしますよ」 politely requests an ongoing business relationship. “Continue the same way” is awkward. - “Cliff-san and I were on very good terms. I trust you and I will get along just as well.”
  fixed (b015)
- [x] 12610:2474 - 「確かに受け取りました」 confirms receipt. “Received with thanks” sounds like written correspondence. - “Everything's in order, thank you. I'll call again if you have anything else of interest.”
  fixed (b015)
- [x] 12610:301a - 「客の質ってもんをちゃんと見てからやらんと」 warns Alef to recognize a valuable customer. “Judge their quality first” sounds clinical and loses Cayenne's gruff familiarity. - “Well, picking your customers may be one way to do business, but you'd better know a good customer when you see one, or you'll regret it someday.”
  fixed (b015)
- [x] 12610:3196 - 「今日はあきらめるよ」 means giving up for the day. “I'll give up today” sounds unnatural. - “Ah well. I'll call it a day.”
  fixed (b015)
- [x] 12610:36a9 - 「あんたが主人になっても」 indicates continuity through the change of ownership. “Even with you in charge” suggests an unintended slight. - “Now that you've taken over, I plan to keep doing business here. Good to meet you.”
  fixed (b015)
- [x] 12610:40e7 - 「機会があればまた使わせてもらうよ」 means Sail will patronize the shop again. “I will use it again” is an awkward literal rendering. - “You have quite a fine selection, I see. I will gladly shop here again if I have the chance.”
  fixed (b015)
- [x] 13010:03b8 - 「今じゃこそこそ逃げ回る賞金首か」 emphasizes that Radil is now on the run. “A skulking wanted man” is clumsy and weakens that contrast. - “Once, even the kingdom couldn't touch that bandit chief. Now he's on the run with a bounty on his head.”
  fixed (b015)
- [x] 13010:07ac - 「滅びてもらわんと困るよな」 is Alef's dry agreement that Radil deserves his downfall. “He'd better fall, or we're all in trouble” sounds overly literal and adds a collective threat. - “Yeah, I guess so. After all the stealing and killing he's gotten away with, it's about time he went down.”
  fixed (b015)
- [x] 13010:09b2 - 「心配してくれてありがとね」 is a warm acknowledgment of Alef's concern. “Thanks for worrying” sounds slightly awkward. - “If it looks like too much, I'll just run for it, so I'll be fine. Thanks for looking out for me.”
  fixed (b015)
- [x] 13020:0a31 - 「お言葉通りにしておこうかね」 means she'll follow his advice. - "Take you up on that advice" mixes two English idioms. - "Well, I guess I'll take your advice, then."
  fixed (b016)
- [x] 13030:0266 - 「朝っぱらから元気だな」 expresses surprise at her energy so early in the morning. - "You're lively, this early on" sounds awkward. - "You're awfully lively for this early in the morning."
  fixed (b016)
- [x] 13030:044f - 「危ないとこだからこそ、あたしに仕事が回って来る」 means the danger is precisely why she gets the job. - The nested "it's because it's ... that" construction slows Anita's breezy delivery. - "Yep, they sure are. But I guess that's why I got the job. It's dangerous out there!"
  fixed (b016)
- [x] 13030:0822 - 「心配して言ってるんだけどな」 is Alef's mildly wounded protest. - "I'm saying it out of concern" sounds overly formal. - "Hey, I'm just worried about you."
  fixed (b016)
- [x] 13030:08dc - 「心からの言葉なのになぁ」 continues Alef's mock-wounded protest. - "I meant it sincerely" is stiff and loses some comic timing. - "And here I was speaking from the heart."
  fixed (b016)
- [x] 13040:0886 - 「相当な奴だろうな、その男って」 means the man must be quite capable. - The trailing "that guy" reads like copied Japanese word order. - "If he pulled that off, he must be quite a guy."
  fixed (b016)
- [x] 13040:09cc - 「絶対にあったと思うわ」 conveys Velda's certainty that something started the rumor. - The English ends in a comma splice. - "I don't think it's all true, but something must've started that rumor. I'm sure of it!"
  fixed (b016)
- [x] 13040:0cac - 「これから仕事か、ご苦労さん」 acknowledges Anita's hard work. - "Good on you" sounds more like congratulations than a casual acknowledgment. - "Welcome. Off to work again? You sure keep busy."
  fixed (b016)
- [x] 13060:02c7 - 「眉唾もんの塔捜し」 means searching for a Tower whose existence is doubtful. - "Some far-fetched Tower" awkwardly applies the adjective to the structure itself. - "You think so? Sure, the pay's good, but you've gotta go all that way looking for a Tower that might not even exist."
  fixed (b016)
- [x] 13060:08d0 - 「やる気を削がないでよ」 is Anita's playful complaint that Alef is discouraging her. - "Don't kill my motivation" sounds clinical for Anita. - "Heeey! I'm about to go look for it! Don't take the wind out of my sails!"
  fixed (b016)
- [x] 13060:0a59 - 「いろいろと迷惑した」 means Dad's behavior caused Alef plenty of trouble. - "I got put through all kinds of trouble" is cumbersome. - "Yeah, and it caused me no end of trouble."
  fixed (b016)
- [x] 13060:0e8f - 「お宝を期待しててね」 is Anita's cheerful promise of treasure. - "Look forward to treasure!" sounds like a literal translation. - "Well, get ready for all that treasure!"
  fixed (b016)
- [x] 13070:02d1 - 「え、あ、そうだったのか」 is Alef's awkward realization that the job went badly. - "It went like that..." is unnatural without a stated outcome. - "Huh? Oh... That bad, huh?"
  fixed (b016)
- [x] 13500:08f6 - 「廃坑になった鉱山」 means an abandoned mine - "The old closed mine" sounds awkward - "Hmm... Well, y'see, about two months back, a shady-looking bunch settled in up around the abandoned mine."
  fixed (b017)
- [x] 13500:19b6 - 「武鉄鉱っていう鉱石だ」 identifies the ore - "An ore called Black Ore" is unnecessarily repetitive in English - "It's called Black Ore. There's a vein of it here."
  fixed (b017)
- [x] 13500:1c49 - 「大変だぁ！！！」 is a drawn-out shout of alarm - "Troubllle" stretches a consonant and looks like a typo - "We're in biiig trouble!!!"
  fixed (b017)
- [x] 13500:252f - 「一人でそこまでやるとは」 expresses amazement that Anita accomplished so much alone - "Go that far" can suggest she went to excessive lengths - "Aye, but I never thought you'd pull it off all on your own."
  fixed (b017)
- [x] 13510:0560 - 「確かめてみないとね、山賊がいるかどうか」 means checking whether the bandits are there - "Make sure whether" is awkward and wordy for Anita - "Well, I doubt that. Anyway, I'd better see for myself if there are any bandits there."
  fixed (b017)
- [x] 13510:0d44 - 「こういう予感は当たるのね…」 is Anita's rueful observation that bad feelings come true - "Why are these always right" has a vague referent and reads awkwardly - "Why do my bad feelings always come true..."
  fixed (b017)
- [x] 13510:0e8a - 「思ったより簡単に片づいた」 means the fight was easier than expected - "Easier to clean up" sounds like housekeeping - "Phew. That was easier than I thought."
  fixed (b017)
- [x] 13510:10c7 - 「ふりかかる火の粉を払っただけ」 is an idiom for defending oneself - "Trouble came at me and I swatted it away" sounds like a literal translation and distracts from Anita's panicked protest - "Wh-Wh-What!? I didn't do anything to deserve a curse! I was just defending myself, that's all!"
  fixed (b017)
- [x] 13510:2053 - 「やるのなら今しかないな」 means this is the only opportunity - "If you mean to do it, it is now" is stiff even for the ghost - "If you mean to act, it is now or never."
  fixed (b017)
- [x] 13510:2188 - 「賞金になって貰うよ！」 playfully treats Radil as money waiting to be collected - "You're my bounty now!" loses some of Anita's mercenary wit - "Radil, I'm cashing you in!"
  fixed (b017)
- [x] 13510:24a2 - 「報酬ってもんを払うのが常識なんだけど」 The passive "and it gets done" makes Anita's demand unnecessarily wordy. Keep the "normal" setup for the ghost's comeback. - "Look, when an adventurer does a job for you, it's only normal to pay up, you know."
  fixed (b018)
- [x] 13510:2cdf - 「あなたの首を獲ることが条件になるでしょうけど」 "Taking your head will be the condition" sounds bureaucratic for Leda's casual threat. - "Thanks to you, the title of chief will fall right into my lap. Though I expect I'll have to take your head first."
  fixed (b018)
- [x] 13520:0371 - 「心が安らぐよ」 "It's so soothing" sounds unusually sedate for Anita. - "Ahh, there's nothing like being back in town. Now I can relax."
  fixed (b018)
- [x] 13520:0fba - 「今日のところはこれくらいで勘弁してあげるわ」 "Let you off with this much for today" is a calque that blunts Leda's sputtering attempt to save face. - "I-I'll let you off easy this time. You should be grateful!"
  fixed (b018)
- [x] 13530:1700 - 「あの / ……… / これなら」 One hesitation has become two consecutive ellipses. - "I don't have any money with me, but, um... Would this do?"
  fixed (b018)
- [x] 13530:19b2 - 「ち、挑発してどうすんのよ…」 "Provoking them" sounds stiff for a flustered Anita. - "Wh-Why are you egging them on...?"
  fixed (b018)
- [x] 13530:1ac2 - 「よろしくって、ちょっとぉ…」 The drawn-out protest is lost. - "In my hands? Heeey, wait a minute..."
  fixed (b018)
- [x] 13530:1d4f - 「あの剣筋からしてどっかで訓練した連中なんだろうな」 "Those guys were trained somewhere" sounds awkward and undersells Anita's recognition of trained swordsmanship. - "Phew, that was close! The way those guys handled their swords, they must've had some real training."
  fixed (b018)
- [x] 13530:1e79 - 「ありがとうございました。」 The glossary fixes this phrase with an exclamation mark. - "Thank you very much!"
  fixed (b018)
- [x] 13530:2563 - 「体力ないにも程があるよ」 "There's such a thing as being too out of shape" is an awkward rendering of Anita's exasperation. - "Again? Geez, how can you be this out of shape?"
  fixed (b018)
- [x] 13530:3b1b - 「いい加減に気付いてくれない」 - "Could you two notice me already?" reads literally and weakens the payoff to Anita's increasingly desperate interruptions. - "Heyyy! Remember me, you two?"
  fixed (b019)
- [x] 13530:40d2 - 「なりからして二人ともいいとこの育ちみたいだけど」 - "Just from your clothes, you both look like you come from good families" is wordy for Anita. - "What's the deal with you two? Judging by those clothes, you both come from money."
  fixed (b019)
- [x] 13530:4467 - 「うん、がんばんなよ」 - "Give it all you've got" sounds like encouragement before a contest rather than a warm farewell to the eloping couple. - "Yeah. You two take care, okay?"
  fixed (b019)
- [x] 13540:152d - 「こともあろうに、使者としてやってきたダーラントの騎士に惚れちまった」 - The placement of "of all things" awkwardly attaches it to the girl instead of her outrageous choice of lover. - "And who should she fall for but a knight of Daland who'd come as an envoy?"
  fixed (b019)
- [x] 13540:17bc - 「和平に反対している連中」 - "The bunch that's against the peace" is unnatural English. - "So the other buyer's that lot who're against the peace treaty?"
  fixed (b019)
- [x] 13540:19b5 - 「できれば戦争になった方が私らは仕事がやり易くなるんだけど」 - "If possible, I'd prefer a war" sounds bureaucratic and misses Leda's casual, self-serving amusement. - "Personally, I'm hoping for a war. It'd make our work so much easier."
  fixed (b019)
- [x] 13540:1b16 - 「あんなんじゃ案山子立てとくほうがましだよ」 - The cumbersome comparison blunts Anita's scarecrow joke. - "Get yourself some better lookouts. A scarecrow would've done a better job than that lot."
  fixed (b019)
- [x] 13540:20fa - 「楽しみね、あなたのしたことが戦争の引き金を引くかもしれないなんて」 - "How delightful, that what you've done may pull the trigger on a war" is an awkward literal rendering of Leda's dying taunt. - "There will be, once they find out where she is. How delightful... You may have just started a war."
  fixed (b019)
- [x] 13540:21f1 - 「たかが一人の冒険者になにが出来るっていうの？」 - "One mere adventurer" sounds stilted even for Leda. - "How amusing. What could a single adventurer possibly do?"
  fixed (b019)
- [x] 13550:0715 - 「十五年くらい前」 Numbers above twelve take digits under the glossary rules. - "It was about 15 years back, I think."
  fixed (b020)
- [x] 13550:0dd9 - 「どうする気なんだ、アニタの奴」 The trailing "that Anita" sounds like a literal rendering of the Japanese word order. - "...What's Anita up to? She can't seriously mean to..."
  fixed (b020)
- [x] 13550:11ab - 「十五年前」 Use digits. - "Hmm, dragons, eh? The last one to appear was 15 years ago..."
  fixed (b020)
- [x] 13550:1267 - 「その十五年前の時以来」 Use digits and smooth out "since that time fifteen years ago." - "I see... The trouble is, there's been no recorded sighting in the 15 years since."
  fixed (b020)
- [x] 13550:130f - 「十五年前のが最後の個体」 Use digits. - "It may be that the dragon from 15 years ago was the last of its kind."
  fixed (b020)
- [x] 13550:1479 - 「もともとそう個体数の多い生き物ではない」 "Never very numerous creatures to begin with" is stiff and redundant. - "There were never very many dragons to begin with, so one may still be living quietly somewhere."
  fixed (b020)
- [x] 13560:0186 - 「１０…いや５………せめて１匹でも」 Spell out numbers through twelve and retain Anita's dwindling hopes. - "There's gotta be ten... no, five... At least one."
  fixed (b020)
- [x] 13560:08c0 - 「あんたなんかに横取りされてたまるもんか！」 "Like I'd let the likes of you" is an awkward repetition. - "No way I'm letting someone like you steal my dragon!"
  fixed (b020)
- [x] 13560:15ad - 「たまには空を飛ぶのも悪くない」 The stacked hedges make the dragon's dry concession unnecessarily cumbersome. - "I thought I might enjoy taking to the skies for a change."
  fixed (b020)
- [x] 13560:19e1 - 「わしが行くからといって、かならず止められるとは限らんぞ」 The passive construction obscures the dragon's straightforward warning. - "...Even with my help, there is no guarantee you can stop the war."
  fixed (b020)
- [x] 13560:259f - 「これからも頑張っていこーね！！」 is Anita's exuberant invitation to keep going together. "Keep up the good wooork" sounds like a supervisor praising an employee. - "Heh heh, yes! Let's keep it up together, okaaay!!"
  fixed (b021)
- [x] 13570:01cd - 「気分を切り替えないと」 means she needs to shake off her disappointment. "Time for a change of mood" is stiff for Anita. - "Oh well, we all have days like this... Can't stay down in the dumps forever. Gotta shake it off..."
  fixed (b021)
- [x] 14000:03a2 - 「冒険者のみんなに頑張ってもらわないとね」 is Velda's brisk assessment of what the shop needs. "For that, we need all our adventurers to do their best" reads mechanically. - "Then our adventurers had better get busy! We won't get any customers unless they spread the word about us."
  fixed (b021)
- [x] 14000:0e98 - 「兄弟のために何かしてあげられるなんて」 expresses Ylis's wistful envy of being able to help a sibling. "Your brother or sister" sounds oddly generic when discussing Aroa. - "I envy you. To be able to do something for your little sister..."
  fixed (b021)
- [x] 14010:03b3 - 「手伝わされてましたからね」 carries Alef's dry complaint about being made to help as a child. The passive construction is cumbersome. - "I'm used to it now. They had me helping out with all sorts of things when I was little."
  fixed (b021)
- [x] 14010:0418 - 「身体の方が商売のやり方を覚えてる」 jokes that running the shop is ingrained in him. "My body seems to remember how to run the business" is overly literal. - "Sad to say, running the shop still comes as second nature to me."
  fixed (b021)
- [x] 14010:058d - 「喜ぶと言うよりは、ほくそ笑む」 suggests Cliff would be secretly pleased with himself. "Smirking more than glad" is an awkward comparison that weakens Alef's joke. - "Glad? I think he'd be chuckling to himself. Seems Dad wanted me to take over all along."
  fixed (b021)
- [x] 14030:0606 - 「思うように物事がいかないとなかなか…」 trails off as Ylis admits that setbacks take their toll. "It does rather..." sounds awkward in American English. - "Well... I do not find the work itself difficult, but when things do not go as I hoped, it can be a little..."
  fixed (b021)
- [x] 14030:06f4 - 「そう簡単にへばってるわけにはいかない」 conveys quiet determination to keep going. "I cannot let myself be worn out that easily" is stiff and weakens the resolve. - "Yes... But I will be all right. I have a goal, and I cannot let a little exhaustion stop me."
  fixed (b021)
- [x] 14040:0648 - 「今までの仕事の中では一番大変なことになりそうです」 This looks like her hardest assignment yet. "The hardest of all the jobs I've done so far" awkwardly includes an upcoming job among completed ones. - "Yes. It looks as though this will be the hardest job I've ever taken on."
  fixed (b022)
- [x] 14040:090c - 「本当に困っているときは相談に乗って下さいね」 She asks to be able to turn to Alef for advice. "Please do let me talk to you" sounds like a request for permission to speak. - "If I ever really am in trouble, may I come to you for advice?"
  fixed (b022)
- [x] 14060:0331 - 「気をつけて行ってきます」 A straightforward reassurance. "Take good care on the way" is unidiomatic. - "Yes. I'll be careful."
  fixed (b022)
- [x] 14060:03f3 - 「こんな眉唾ものの仕事」 Alef doubts the story behind the assignment. "Dubious job" can suggest morally questionable work instead. - "Well, I never thought you'd take a job based on a tall tale, Ylis-san."
  fixed (b022)
- [x] 14060:054e - 「いい仕事を紹介してくれたから」 Alef found her a good assignment. "Introduced me to a good job" is a calque. - "Since you found me such a good job, I'll be buying quite a few things today."
  fixed (b022)
- [x] 14500:072b - 「財産全てをなげうって、今回の発掘に賭けた」 He risked his entire fortune on the excavation. "Threw in my whole fortune and staked it" is redundant and blunts his outburst. - "And after I staked my entire fortune on this dig!"
  fixed (b022)
- [x] 14500:08d3 - 「仕事場はここを奥に行った洞窟の中の神殿だ」 Directions to the temple inside the cave farther ahead. "Your workplace" and "further in that way" sound unnatural. - "... Head farther in and you'll find a cave. You'll be working in the temple inside."
  fixed (b022)
- [x] 14500:1045 - 「お掃除を始めましょうか」 Ylis playfully calls clearing out monsters cleaning. "Start the cleaning" makes the joke stiff. - "Well then, shall we do a little housecleaning?"
  fixed (b022)
- [x] 14510:021b - 「やっとあなただけが来てくれたわけなんですが」 Only Ylis finally answered their request. "Dear" adds an unsupported familiarity to the speaker's polite address. - "We asked several adventurers for help, but no one would come. At last you came, but..."
  fixed (b022)
- [x] 14510:0f5d - 「私がリュナちゃんの代わりにお父さんを捜してあげるから」 Ylis offers to take over the search. "Look for your father for you" is awkwardly repetitive. - "But it's very, very dangerous here. I'll find your father for you, Ryuna-chan, so let's go back to town together."
  fixed (b023)
- [x] 14510:17b4 - 「私が送っていってあげるから一緒に帰りましょう」 Ylis offers to escort Ryuna home. "I'll take you, so we can go home together" sounds mechanical. - "Yes, let's go back together. I'll see you home."
  fixed (b023)
- [x] 14510:1934 - 「あれは魔導の力で生まれて来るもの…」 Zombies are created through magic. "Those are things born from the power of sorcery" is cumbersome. - "Why did so many zombies appear, I wonder? Zombies are born of magic..."
  fixed (b023)
- [x] 14510:1b41 - 「やはりゾンビでは肉体の強度に問題があるな」 The researcher finds zombie bodies insufficiently durable. The English follows Japanese syntax too closely. - "Hmm. As I thought, zombie bodies simply aren't strong enough. I must investigate further..."
  fixed (b023)
- [x] 14520:03bf - 「そうやって油断させといて」 The monster is getting them to lower their guard. "It's lullin' us" sounds unfinished. - "Don't talk rot! It's waitin' for us to let our guard down, then it'll go after somebody else!"
  fixed (b023)
- [x] 14520:0630 - 「奴を倒して戻ってきたら」 Payment follows the monster's defeat. "Beat it and come back" can sound like an order to leave. - "Kill the thing and come back, and we'll pay you what we promised."
  fixed (b023)
- [x] 14520:0a21 - 「もう覚悟はできている」 Edge has resigned himself to death. "I'm good and ready for it" sounds rather jaunty. - "Go on, kill me. I've made my peace with it."
  fixed (b023)
- [x] 14520:1a2a - 「いい加減なこと言わないでくれ」 Edge resents being offered unfounded hope. "Don't gimme empty talk" is unnatural. - "Don't go givin' me false hope."
  fixed (b023)
- [x] 14520:24e0 - 「元の姿に戻ったとき」 Edge specifically means regaining his appearance. "When I've got my old self back" is awkward and blurs the scene's distinction between body and identity. - "When I look like I used to, I want you there at our front door to say, \"Welcome home.\""
  fixed (b023)
- [x] 14530:0120 - 「まだきちんと確かめたわけではないのだけれど」 Ylis has yet to confirm her discovery. "I haven't made properly sure of it yet" is unnatural, particularly in her tender conversation with Bezel. - "I'm still not sure, but I might be able to find a way to call your soul back."
  fixed (b023)
- [x] 14530:01a0 - 「ちょっと手がかりみたいなものを掴んだの」 Ylis tentatively describes finding a lead. "Got hold of something like a clue" is a calque. - "On that job the other day, I found what might be a clue."
  fixed (b023)
- [x] 14530:0728 - 「一体どういう依頼なんです？ こんな場所に呼び出して。」 Ylis wonders what job warrants meeting here. The repeated "this" and dangling infinitive make the question awkward. - "What sort of job could require us to meet in a place like this?"
  fixed (b023)
- [x] 14530:0a30 - 「あんたしか思いつかなかったんだ」 Edge could think of nobody else to ask. "You were all I could think of" unintentionally suggests romantic preoccupation. - "I know it's a lot to ask, but you're the only one I could think of."
  fixed (b023)
- [x] 14530:13bf - 「慎重に行こうぜ」 urges caution. "Let's take it careful" sounds awkward even in Edge's rough register. - "He's down beneath these ruins. More of my kind might show up, so let's watch our step."
  fixed (b024)
- [x] 14530:1891 - 「エッジさんと同じ様な方々」 wonders whether the creatures were people like Edge. "People in the same state as Edge-san" is unnecessarily clinical for Ylis's troubled reflection. - "I wonder if they were people like Edge-san, too..."
  fixed (b024)
- [x] 14530:20f7 - 「以来ずっとその研究をしている」 means Jakob has pursued that research ever since. "I have been at that research" is unidiomatic. - "I have devoted myself to it ever since."
  fixed (b024)
- [x] 14530:2582 - 「本来なら人の身体に移すべきなのだろうが」 describes the ideal transfer. "Properly, one ought to move them" is stiff and introduces an unclear plural object before Ylis asks what is transferred. - "Ideally, I suppose, the transfer should be into a human body. But I have no wish to experiment on living humans."
  fixed (b024)
- [x] 14530:2711 - 「『魂』」 emphasizes the term using the glossary's single-quote punctuation. The English uses double quotes. - "To put it simply, the 'soul.'"
  fixed (b024)
- [x] 14530:297a - 「元の姿で」 specifically refers to returning in one's original form. "Just as they used to be" leaves the physical distinction less clear before Jakob explains the new body. - "Do you mean they would come back to life in their original form?"
  fixed (b024)
- [x] 14530:2c7c - 「エッジなどに協力して、ちょっかいを出されるのは困る」 objects to Ylis helping Edge interfere. "Helping Edge and the like and meddling with me" is cumbersome. - "I would find it rather inconvenient if you were to help the likes of Edge interfere with my work."
  fixed (b024)
- [x] 14540:00bd - 「あなたへの冒涜」 asks whether her wish constitutes blasphemy. The countable "a blasphemy" sounds strained in this prayer. - "O God, is it blasphemy against You to wish for what I do?"
  fixed (b024)
- [x] 14540:0340 - 「自分が望んでいることがどのようなものなのか」 expresses Ylis's resolve to confront what her wish entails. "What kind of thing it is that I am wishing for" buries the emotional beat in a calque. - "There, where those ghastly experiments are taking place, I want to see once more what my wish truly entails."
  fixed (b024)
- [x] 14540:0a8d - 「こっちの方に移しておいた」 means Jakob had already transferred his memories here. "Over to this side" is vague and unnatural. - "Fortunately, I had already transferred my memories here. That is how I can still speak to you."
  fixed (b024)
- [x] 14540:0de8 - 「失敗の後始末」 means dealing with the consequences of his mistake. "Clean up that failure" is an awkward collocation. - "I would like you to clean up the mess I made."
  fixed (b024)
- [x] 14540:1089 - 「なにも始まらん」 means he cannot make further progress. "Nothing can begin" is overly literal. - "But I can do nothing until that failure is disposed of. Could you see to it for me?"
  fixed (b024)
- [x] 14540:170b - 「大したものだな、あれを倒せるとは」 expresses impressed admiration. "It is quite something that you could defeat that" sounds labored. - "Well done. I must say, I'm impressed you managed to defeat that thing."
  fixed (b024)
- [x] 14540:1f88 - 「興味が湧いたのと、後始末をしてもらった礼だ」 Two reasons for telling her. The English coordinates a noun with an adverbial phrase awkwardly. - "Partly out of curiosity, partly to thank you for cleaning up after me."
  fixed (b025)
- [x] 14550:048b - 「塔の所在について書かれた本はないのですか？」 A courteous inquiry. "Have you no books" sounds unnecessarily reproachful. - "Do you have any books that say where the Tower is?"
  fixed (b025)
- [x] 14550:088a - 「あんたもこんな話しを信じるのはやめることだな」 The bookseller advises her against believing the tale. The trailing "either" sits awkwardly after describing adventurers who *did* believe it. - "Take my advice and don't go believing a tale like that."
  fixed (b025)
- [x] 14550:0c88 - 「いいカンしてるね」 Eimie's casual acknowledgment of Ylis's instincts. The inverted English sounds oddly quaint for her. - "You've got good instincts."
  fixed (b025)
- [x] 14550:0eb3 - 「いったいなんのつもりです」 Ylis demands an explanation. "What exactly do you intend?" is stiff even for her. - "What exactly are you after?"
  fixed (b025)
- [x] 14550:10ee - 「図星みたいだね」 Eimie's cocky satisfaction at guessing correctly. The English word order feels forced. - "Looks like I nailed it."
  fixed (b025)
- [x] 14560:036b - 「拒絶されているんじゃない／むしろ、引き寄せられるような」 The sensation of being drawn in rather than repelled. "Being refused" suggests a request being denied. - "What is this feeling? It doesn't feel like I'm being pushed away. If anything, I'm being drawn in..."
  fixed (b025)
- [x] 14560:093e - 「弟を、ベゼルを生き返らせて下さい」 Ylis hesitates and names her brother. The repeated "bring" between commas makes the plea stumble unnaturally. - "Please bring my brother--bring Bezel back to life."
  fixed (b025)
- [x] 14560:0b20 - 「僅かな間だけなら、この者を蘇生させることができる」 The Tower can grant only a brief resurrection. The abstract English construction is cumbersome. - "I can grant this one only a brief resurrection. But what will become of the body afterward, once it is an empty shell..."
  fixed (b025)
- [x] 14560:0ba8 - 「汝にとってつらい結果が待っているだろう」 A grave warning of the painful outcome. "An outcome that is painful to you will be waiting" reads like a literal calque. - "What awaits you will be painful."
  fixed (b025)
- [x] 14560:1906 - 「もうずっといっしょよ、ずっと…」 Ylis repeats her assurance of eternal togetherness. "Always now, always" is awkwardly ordered. - "Now we'll always be together. Always..."
  fixed (b025)
- [x] 14560:1954 - 「もう、ねえさんをおいていかないでね…」 She begs him never to leave her again. "Anymore" weakens the sense of a repeated loss. - "Let's stay together like this, always. Don't leave your sister behind again, all right...?"
  fixed (b025)
- [x] 14570:05ac - 「なんとかやってもらえないか」 A desperate appeal. "Somehow" makes the plea sound like a question about practical feasibility. - "I'll pay whatever you ask. Please, won't you do this for me?"
  fixed (b025)
- [x] 14570:0845 - 「頼む、なんとか仇を討ってくれないか」 The same pleading register. "Avenge them somehow" sounds unnatural. - "I'm begging you. Please avenge them. If you leave now, you should still be able to catch her."
  fixed (b025)
- [x] 14570:0a82 - 「詳しい道のりを教えよう」 He offers detailed directions. "Tell you the way ... in detail" is cumbersome. - "You will? Thank you. Then let me give you detailed directions to the Elnia Mountains."
  fixed (b025)
- [x] 15000:06c8 - 「気長に行こうよ」 encourages patience while waiting for customers. "Take it slow" suggests deliberately slowing their efforts. - "Well, let's give it time."
  fixed (b026)
- [x] 15000:07ad - 「これといって感想も思いつかないよ」 means nothing particular comes to mind. "Formed any opinion of it" sounds overly formal for Alef. - "It all went by so fast, I don't really know what to say."
  fixed (b026)
- [x] 15000:121f - 「へぇ、余裕だね」 is a teasing observation about Alef's confidence. "Aren't you relaxed" sounds stiff. - "Huh. Pretty confident, aren't you?"
  fixed (b026)
- [x] 15000:155b - 「品切れかぁ…」 uses the fixed phrase "Sold out, huh?" Preserve its question mark alongside the trailing hesitation. - "Sold out, huh?... Oh well. These things happen."
  waived: the trailing pause carries the question; the repeat of the line at 15040:0bf9 reads the same
- [x] 15000:16b9 - 「当たりとハズレの差が大きいからあんまり割のいい商売とはいえないね」 means the returns vary too much to make the work particularly worthwhile. The current wording is wordy and overly measured for Eimie. - "Well... You either hit it big or get nothing. Hardly worth the trouble."
  fixed (b026)
- [x] 15000:18ab - 「メシの種はそう簡単に教えられないよ」 means she won't readily reveal how she makes her living. "Give away my meal ticket" suggests surrendering her livelihood. - "You think I'd just tell you where I make my money?"
  fixed (b026)
- [x] 15010:07e2 - 「実はそれを見たくて」 refers to the prospect of finding something interesting. "I wanted to see it" has an unclear antecedent. - "They say the ruins are untouched, so there could be. Truth is, I took the job to find out."
  fixed (b026)
- [x] 15020:0919 - 「商売人失格」 is a quick jab that Alef isn't cut out for business. "You're a failure as a merchant" sounds oddly formal for Eimie. - "Can't lie? You're in the wrong business."
  fixed (b026)
- [x] 15030:073f - 「ここ最近大きくなってきた」 means the cult has grown recently. "Gotten big just lately" is awkward. - "I hear they've really grown lately."
  fixed (b026)
- [x] 15030:081e - 「殺してまで排除しようとする」 means they're willing to kill intruders. "Kill you to get rid of you" is redundant and blunts the threat. - "They're ruthless. Set foot in their ruins and they'll kill you if they have to. They've got to be nuts."
  fixed (b026)
- [x] 15060:061d - 「エルニア山脈って危険な土地なんだろ」 asks whether the Elnia Mountains are dangerous - The intervening relative clause makes Alef's sales pitch cumbersome - "They say the Tower's in the Elnia Mountains, right? That's dangerous country. You'll need the right gear."
  fixed (b027)
- [x] 15500:07b4 - 「発掘屋じゃないみたいだけど」 infers that the intruder wasn't a digger - "It doesn't look like a digger" has an unclear referent - "But nothing's been disturbed, and the items are still here. Guess it wasn't a digger."
  fixed (b027)
- [x] 15500:1023 - 「先人の使いより罰を受けるがいい」 invokes the messenger of the cult's forebears - "The messenger of the forebears" sounds stilted even for the masked man's grand register - "Fool... Let the messenger of our forebears punish you."
  fixed (b027)
- [x] 15510:0a13 - 「盗掘されてたり、状態がよくなかったり」 describes the usual condition of other ruins - "But they've been robbed" momentarily suggests these particular ruins have been robbed - "Most have been looted or are in bad shape. You hardly ever see Old Age ruins this well preserved."
  fixed (b027)
- [x] 15510:0bed - 「旧世紀に巨大な塔が建てられたことは確かなんだ」 asserts that the Tower was definitely built during the Old Age - "A giant Tower definitely got built" is awkward - "It's no fairy tale. I don't know if there's a god shut up in it, but they definitely built a huge Tower back in the Old Age."
  fixed (b027)
- [x] 15510:176f - 「ダーラントの武器商は優秀だときいていたが」 praises the weapons merchant in Daland - The plural "weapon dealers" leaves Eimie's following "he" without a clear antecedent - "I'd heard the weapons merchant in Daland was good, but I never knew he made anything this precise..."
  fixed (b027)
- [x] 15520:03b0 - 「最近見つかった遺跡なんだが」 means the ruins were recently discovered. "It's some ruins that got found just lately" is awkward even in casual speech. - "I'll take you there. They only just found these ruins. There might still be some metal called Orihalcon down below, and I want you to go get it."
  fixed (b028)
- [x] 15520:09bc - 「期待して行こうっと」 expresses renewed anticipation. "I'll get my hopes up" sounds oddly deliberate. - "But that means there might be something good in here. Now I'm looking forward to this."
  fixed (b028)
- [x] 15520:0bf8 - 「一体どこにあるんだろ、ヒイロカネって」 asks where the Orihalcon is. The English retains an unnatural Japanese afterthought construction. - "Where the heck is this Orihalcon? I'm beat."
  fixed (b028)
- [x] 15520:14a8 - 「返事はいいんだけどなぁ」 suggests the dragon sounds eager enough, though Eimie doubts it understands. "You do give a nice answer" sounds overly literal. - "Hmmm, you sure sound eager. It's times like this I wish we spoke the same language."
  fixed (b028)
- [x] 15530:00db - 「ここの地下に仕事をしに行く」 means going underground to work. "Go do a job down under this place" is cumbersome. - "I've got a job to do underground, and you're gonna help me, got it?"
  fixed (b028)
- [x] 15530:0720 - 「そういうアイテムでも埋まってるといいんだけど」 wishes for an item that would let them communicate. "An item for that" sounds mechanical. - "Maybe there's something buried here that'd let us talk."
  fixed (b028)
- [x] 15530:0887 - 「お気楽に鳴くなよぉ」 is a drawn-out complaint at the dragon's carefree response. The English makes it a sharper command. - "Oh, come ooon. What's with the happy chirping?"
  fixed (b028)
- [x] 15530:0a55 - 「面倒なのに見つかったなぁ」 expresses annoyance at being spotted by this particular nuisance. "Of all the pains to get caught by" is unidiomatic. - "Tch. Just my luck to get spotted by this guy..."
  fixed (b028)
- [x] 15530:1680 - 「こんなとこがあったんだ」 expresses surprise at discovering the hidden area. "So there was a place like this" reads like a calque. - "Ohhh, I didn't know this was here. Looks untouched, too. Might be all kinds of good stuff in here."
  fixed (b028)
- [x] 15540:068c - 「せっかくドラゴンとして生まれてきたんだから」 emphasizes the good fortune of being born a dragon. "You got to be born a dragon" is awkward. - "You were lucky enough to be born a dragon. You can't hang around with some human forever."
  fixed (b028)
- [x] 15540:152c - 「崇高な存在だったら」 mockingly echoes the cultist's lofty language. "If he were so sublime" sounds unusually literary for Eimie. - "If he's so high and mighty, why would he bother with worms like you?"
  fixed (b028)
- [x] 15540:17b3 - 「お、おのれ、言わせておけば」 conveys the cultist losing patience after letting Eimie run her mouth. The comma and trailing period dilute his outburst. - "C-Curse you! I've heard enough!"
  fixed (b028)
- [x] 15540:295e - 「そこまで行けば」 means once they get that far. "That far, there's no way" is awkward. - "Let's go a little deeper. Once we're that far in, there's no way they can follow us."
  fixed (b029)
- [x] 15550:0366 - 「手をつけようにも、つけられない場所だ」 means the region is practically impossible to explore or develop. "Nobody could touch it" preserves the verbal echo but sounds oddly literal. - "And good luck trying to explore it."
  waived: keeps the echo of "practically untouched" in the line before, as the Japanese does
- [x] 15550:130a, 15550:1473 - 「やられてたまるもんか」「やられるわけにはいかないんだ」 convey defiance and then desperation. Repeating "let myself get beaten" sounds cumbersome and understates the danger. - "You've gotta be kidding. No way I'm going down here!" / "I can't go down now. I just can't..."
  fixed (b029)
- [x] 15560:03bd - 「いったいなんのために犠牲になっちゃったんだろ、あの子…」 mourns the apparent pointlessness of the dragon's death. "Get sacrificed" sounds awkwardly detached. - "Then what did that little guy even die for..."
  fixed (b029)
- [x] 15560:0476 - 「あいつらが一番悔しがるような」 means revenge that will frustrate them most. "Gall them" sounds unusually literary for Eimie. - "I'll get my revenge, I swear. Right where it hurts them most."
  fixed (b029)
- [x] 15560:06dd - 「ためしになにか言ってみるかな」 means she'll try making a wish to see what happens. "Maybe I'll try telling it something" sounds stiff. - "...Gross. Well, if it's asking, might as well give it a shot."
  fixed (b029)
- [x] 15560:0899 - 「勝手に頭の中にやきつけられる」 means the information is automatically imprinted on her mind. "Having all the information burned into my head on its own" is cumbersome. - "I get it. The Tower itself is an item from the old civilization. Pretty handy. It burns everything right into my brain without me lifting a finger."
  fixed (b029)
- [x] 15560:0937 - 「古代文明の叡智の結晶が全て」 refers to the civilization's greatest intellectual achievements. "Everything the wisdom of the ancient civilization ever produced" is a heavy calque. - "No wonder they want it. All the greatest achievements of the ancient civilization are right here in the Tower. Get your hands on it and you could even become the god of this world..."
  fixed (b029)
- [x] 15560:11e1, 15560:1230 - 「野望の手伝い」「やぼうって？」 set up the deadpan world-domination joke. "Help me with my ambition" is unnatural English. - "I've got big plans, and I want your help." / "Big plans?"
  waived: the first line was rewritten; "Ambition?" then echoes it
- [x] 15560:1439 - 「古代文明のアイテムを作り、広く世界に流通させなきゃいけない」 concerns manufacturing and distributing goods commercially. "Make ancient civilization items" reads like an inventory label. - "To do that, I've got to make the same things they did and get them on the market all over the world."
  fixed (b029)
- [x] 15560:16c6 - 「大陸中の人間の命を握る」 means controlling everyone's lives. "Hold the life of everybody" is awkward. - "In other words, we'd hold the lives of everyone on the continent in our hands. You know what that means, right?"
  fixed (b029)
- [x] 15560:1951 - 「そんなヨタ話に首を突っ込む気はないな」 means Alef wants no part in her ridiculous scheme. "Sticking my neck into a tall tale" mixes English idioms. - "I want no part of a crazy scheme like that."
  fixed (b029)
- [x] 15570:03e2 - 「少しは信用できるかもしれないね」 expresses Eimie's tentative acceptance of the evidence. "Maybe you can trust it a little" sounds translated. - "Hmm. If they dug it up here, maybe there's something to it."
  fixed (b029)
- [x] 15570:0459 - 「悪い話しではないはずだぞ」 is a confident sales pitch. "It can't be a bad deal" sounds uncertain. - "So, what do you say? You'll get paid even if you don't find the Tower. Pretty good deal, wouldn't you say?"
  fixed (b029)
- [x] 16000:01bf - 「約束通り来てやったぜ」 Crave makes a show of keeping his promise. "Here I am, as promised" sounds unusually restrained for him. - "Hey! Told ya I'd show up!"
  fixed (b030)
- [x] 16000:17ff - 「なにか見せたい物があるとか言ってたけど」 Velda says Aroa has something to show him. The repeated "something" is awkward. - "Who knows? She said she had something to show you."
  fixed (b030)
- [x] 16000:1f9c - 「見せて貰えるか、その遠見の法っていうの」 Alef asks for a demonstration. The detached English fragment reads awkwardly. - "So, can you show me this Farsight of yours?"
  fixed (b030)
- [x] 16010:0708 - 「無理なものは無理だ」 Alef stubbornly refuses to explain himself. "What's impossible is impossible" sounds translated. - "No reason. I can't, and that's that."
  fixed (b030)
- [x] 16010:07b4 - 「お前一人でどうこうなるほどヤワじゃねーよ」 Alef dismisses the idea that losing Crave's business could hurt the shop. "We're not so flimsy" is unnatural here. - "It'll take more than losing you to sink this shop."
  fixed (b030)
- [x] 16020:081d - 「忘れようにも数が多すぎてな」 There are too many incidents to forget. "I'd try, but there's too many" leaves the plural referent unclear. - "Too many incidents to forget, even if I tried."
  fixed (b030)
- [x] 16030:0465 - 「結構依頼があるんだ」 Crave gets plenty of requests. "There's plenty of requests" has a number-agreement slip. - "Pest control, mostly. Settlers clearing land run into monsters a lot, so I get plenty of jobs."
  fixed (b030)
- [x] 16030:0507 - 「力仕事か」 Alef calls it physically demanding work. "Muscle work" is an awkward calque. - "Takes muscle, huh? Yeah, that's right up your alley."
  fixed (b030)
- [x] 16030:0e6b - 「凄まじい死闘」 describes a ferocious fight to the death. "Death match" sounds like a sporting event. - "They fought tooth and nail for a whole day and night. But the last one standing was Zelphis."
  fixed (b031)
- [x] 16030:145f - 「装備は万全にしておかなきゃな」 is Alef steering the conversation toward a sale. "Perfect gear, to help you get better" is stiff and unnecessarily punctuated. - "Then you'd better make sure you've got the right gear for all that training."
  fixed (b031)
- [x] 16040:0381 - 「悩み事なら聞いてやろうか？」 offers to listen. "Spill" makes Alef sound more demanding than concerned. - "Something bugging you? Wanna talk about it?"
  fixed (b031)
- [x] 16060:0563 - 「装備をきっちり整えていかないとな」 means making sure he's properly equipped before setting out. "Get your gear in perfect shape" suggests equipment maintenance. - "Haah... Then you'd better make sure you're properly equipped to fight a dragon."
  fixed (b031)
- [x] 16070:04a0 - 「これなら今度こそ…」 emphasizes succeeding this time after an earlier failure and trails off. The English completes the thought and drops the explicit contrast with last time. - "With this, maybe this time I'll..."
  fixed (b031)
- [x] 16500:0d89 - 「…ミツケタ。」 has one initial pause and clipped katakana delivery. The additional pause between "FOUND" and "HIM" invents a broken cadence. - "...FOUND HIM."
  fixed (b031)
- [x] 16500:11b0 - 「褒めてくれてありがとよ」 is a casual, pleased acknowledgment. "Thanks for the compliment" is unusually stiff for Crave speaking to a little boy. - "Heh, thanks, kid. Uhh... What's your name?"
  fixed (b031)
- [x] 16500:1646 - 「ちょっとしたことでもいいんだ、思い出せないか？」 gently encourages Rigg to recall even a small detail. "Can't you remember anything?" sounds impatient. - "Even a little thing would help. Can ya remember anything?"
  fixed (b031)
- [x] 16500:1a33 - 「いや、ありがとう。助かるよ」 reassures Rigg that he's already helped. "No, thank you" can read as a refusal. - "Hey, thanks. That helps a lot. First, I'll walk ya back to town."
  fixed (b031)
- [x] 16500:1f4d - 「なにぃ！」 stretches the shocked outburst. The English loses that emphasis. - "Whaaat!?"
  fixed (b031)
- [x] 16500:1f80 - 「人間に邪魔された」 is ordinary speech, unlike the earlier katakana monster line. The missing article introduces an unsupported speech quirk. - "A human got in the way."
  fixed (b031)
- [x] 16500:2877 - 「みんながいっぱいお礼してくれるんだって！」 promises a substantial show of gratitude. "Thank you lots and lots" sounds like repeated verbal thanks, particularly after the preceding exchange. - "Onii-chan, stay a while today, okay? Everybody's got a great big thank-you planned for you!"
  fixed (b032)
- [x] 16510:04bf - 「たいしたもんだな、あんた」 expresses admiration. The doubled "you" sounds affected in American English. - "You're really something, you know that?"
  fixed (b032)
- [x] 16510:0c8d - 「ゼルフィスって、あの有名な？」 conveys surprised recognition of a legendary figure. "The famous one" sounds oddly generic. - "Zelphis? You mean THE Zelphis?"
  fixed (b032)
- [x] 16510:0d95 - 「おっさんも早く逃げな」 is Crave's casual warning to get to safety. "You hurry up and run, too, pops" is stiff and suggests Crave is also fleeing. - "I know when to back off. You'd better get outta here, too, Pops."
  fixed (b032)
- [x] 16510:1821 - 「人の言葉を喋るモンスターが絡んでいる」 connects both incidents through monsters capable of human speech. The delayed relative clause and "speak human language" sound translated. - "First those kidnappings, and now this. Both times, monsters that could talk like people were mixed up in it..."
  fixed (b032)
- [x] 16510:1d2a - 「街を救ってくれたお礼だ」 identifies the offered object as a reward. The English sounds like a standalone expression of thanks. - "It's a little something for saving the town."
  fixed (b032)
- [x] 16510:1eb3 - 「頑張ってゼルフィスみたいな冒険者になってくれよ」 is warm, personal encouragement. "Keep at it, and become" sounds instructional. - "Keep at it, will ya? I'd like to see you become an adventurer like Zelphis."
  fixed (b032)
- [x] 16520:0271 - 「盗賊連中でも、あそこまでむごいやり方はせん」 means even bandits would never be that cruel. "Do things that cruel" is awkward. - "What in the world happened out there? Even bandits wouldn't be that cruel."
  fixed (b032)
- [x] 16520:05f3 - 「仇も奪われた荷物もとってきてやるぜ」 plays on taking revenge and retrieving the cargo. "Get him his revenge" is unnatural. A repeated English verb can preserve the playful confidence. - "You got it. I'll get even for him and get ya your cargo back, too!"
  fixed (b032)
- [x] 16520:0960 - 「人間にしか価値の無いものが、モンスターに襲われる…」 is Crave puzzling over the monsters' motive. "Monsters attacking for something" is awkward. - "Monsters raiding a wagon for something only humans care about..."
  fixed (b032)
- [x] 16520:14b9 - 「どうも気がのらんのだ」 dryly reprises Gaia's earlier refusal. "Can't get in the mood" has an unintended suggestive undertone. - "And when I think of all that precious ore going to waste... Well, I'm just not in the mood."
  fixed (b032)
- [x] 16520:18b0 - 「敵のど真ん中だろうが俺には関係ない」 means Crave doesn't care that he's surrounded by enemies. "Smack in the middle of the enemy" is unidiomatic. - "So what if I'm surrounded? Don't go acting tough just 'cause you're back home."
  fixed (b032)
- [x] 16520:1b88 - 「もう少し剣の特性を生かした戦い方を考えることだ」 advises Crave to exploit his sword's particular strengths. The English is unnecessarily roundabout for Gaia. - "Quite impressive. But there's still a lot of wasted motion. Think about how to make better use of your sword's strengths."
  fixed (b032)
- [x] 16520:2130 - 「それに甘えさせて貰おうか」 means Gaia will accept Crave's generous offer. "Take him up on his kindness" mixes two English idioms. - "Hmm, well. If the man who saved me is offering, I think I'll take him up on it."
  fixed (b032)
- [x] 16530:07ba - 「本物は一人でいい」 is the impostor's mocking challenge. "One real one" sounds clumsy and blunts the threat. - "True. Only one of us needs to be the real thing."
  fixed (b033)
- [x] 16530:0e1d - 「人間の手によって冒険者どもを始末する」 means getting humans themselves to eliminate the adventurers. The repeated "adventurers" and "with their own hands" make the explanation cumbersome. - "I understand, sir. That's precisely why we're using impostors to ruin the adventurers' reputation. Then the humans themselves will finish them off."
  fixed (b033)
- [x] 16530:10ff - 「バチがあたる」 means inviting divine punishment. "Asking to be cursed" sounds unusually literal for Crave's playful bravado. - "The heavens went to all that trouble to set the stage for me. It'd be a sin to let 'em down, right?"
  fixed (b033)
- [x] 16530:11d8 - 「悪事を重ねる以上」 means continuing to do evil. "Keep piling up evil deeds" sounds translated and interrupts Crave's battle cry. - "I dunno what you guys are, but if you're gonna keep this up, I'm gonna cut ya down, no questions asked!"
  fixed (b033)
- [x] 16530:19fa - 「正義の勇者気取りか？」 mocks Crave's heroic pretensions. "Hero of justice" is a calque. - "How brave. Playing the champion of justice, are you?"
  fixed (b033)
- [x] 16540:078f - 「一方的に負けることはあるまい」 means Crave should at least be able to put up a fight. "Lose so one-sidedly" is unnatural. - "With those, you should at least be able to put up a fight."
  fixed (b033)
- [x] 16540:0d1f - 「今のわしに作ることができるかどうか」 is Gaia wondering whether he can surpass his earlier work. "Can I, as I am today" sounds stiff for his private musings. - "Things are getting interesting. I wonder if I've still got it in me to top that set..."
  fixed (b033)
- [x] 16550:01b5 - 「明るいところでお前と会う」 refers to seeing Zeda somewhere well lit. "Met you in a bright place" reads awkwardly. - "This may be the first time I've seen you in the light. So, what did you call me out here for?"
  fixed (b033)
- [x] 16550:0307 - 「もう俺の許に戻ってくる気はないのか」 asks whether Gaia has abandoned any intention of returning. "Have you no mind to" sounds unnecessarily archaic. - "Have you no intention of returning to my side?"
  fixed (b033)
- [x] 16550:0df4 - 「どんなに良い武具を作っても」 refers to the arms and armor Gaia has made throughout this scene. "Arms" alone loses that consistency, and "whether their strength gets drawn out" is cumbersome. - "Well, that depends on you. I can make the finest arms and armor in the world, but it's up to you to bring out their full power."
  fixed (b033)
- [x] 16550:1011 - 「戦ってるんだ、俺は」 emphasizes Crave's personal conviction. The detached "That's me" sounds self-congratulatory during an earnest confession. - "Me, I fight for people in trouble, for anyone who calls for help."
  fixed (b033)
- [x] 16550:1070 - 「救いを求めている人々」 means people in need of help. "People looking to be saved" sounds awkwardly detached for Crave speaking about his hero. - "I wanna be like Zelphis. He always fought for anyone who needed saving."
  fixed (b033)
- [x] 16550:112c - 「操る者の心によってそれを制御し正しく扱わなくてはならん」 stresses the wielder's responsibility. The passive construction makes Gaia's advice sound impersonal. - "A weapon's only a tool. You must keep it under control and let your heart guide you in how you use it."
  fixed (b033)
- [x] 16550:1303 - 「いろいろと奴とは縁があってな」 means Gaia and Zeda share a complicated history. "Go back a ways, for various reasons" is awkward. - "He and I have quite a history. Well, I reckon this'll put an end to it."
  fixed (b034)
- [x] 16550:1a0d - 「ほぉ、古い名前を知っているな」 expresses surprise that Crave knows his former name. The English word order sounds translated. - "Oh? So you know that old name."
  fixed (b034)
- [x] 16550:21b1 - 「その力をふるうための場所と相手」 means somewhere to exercise his power and someone to exercise it against. "A place and an opponent to use it on" awkwardly applies the same preposition to both. - "His own power's got him in its grip. So he's always looking for somewhere to use it and someone to use it on."
  fixed (b034)
- [x] 16550:25af - 「今日はもう休め」 tells Crave to call it a day. "Get some rest for today" is unidiomatic. - "Get some rest. Brooding over it won't change anything."
  fixed (b034)
- [x] 16560:0ad0 - 「いやな空気だな」 describes an ominous atmosphere. "I don't like this air" sounds overly literal. - "I've got a bad feeling about this place... Guess I'm not welcome here."
  fixed (b034)
- [x] 16560:0b27 - 「ろくなもんじゃない」 means the Tower is bad news. "This Tower's nothing good" is unnatural. - "Judging by the feel of this place, the Tower's bad news."
  fixed (b034)
- [x] 16560:0b8a - 「まともなもんじゃねえ」 suggests something is seriously wrong with the supposed god. "Ain't anything decent" sounds strained. - "So I guess Gaia-san was right. There's gotta be something wrong with that god in here, too."
  fixed (b034)
- [x] 16560:19cf - 「俺はあんたのようにはならない」 is Crave's vow to avoid Zelphis's fate. "Become like you" is stiff for him. - "I won't end up like you."
  fixed (b034)
- [x] 16570:042c - 「どんな化けもんがいたっておかしくない」 means no monster would surprise him there. The English is unnecessarily roundabout. - "That wilderness... Well, I wouldn't be surprised to find any kinda monster out there."
  fixed (b034)
- [x] 16570:0549 - 「もってこいだと思わないか？」 asks whether dragon slaying is ideal for building a mercenary's reputation. The English doubles up its rhetorical questions. - "And with Daland and Despina on the brink of war, what better way to make a name for yourself as a mercenary than slaying a dragon?"
  fixed (b034)
- [x] 17000:04cc - 「引き取った武器を冒険者に流して」 means reselling the acquired weapons to adventurers. "Takes in on to" is difficult to parse. - "Grad-san says he's making good money reselling those weapons to adventurers, too."
  fixed (b034)
- [x] 17000:0d16 - 「余計なことに興味をもたずに商売のことだけ考えるべきだな」 is a stern reprimand. The long opening sentence dilutes Lasting's clipped delivery. - "You run a weapon shop. Stick to your trade and leave other matters alone. Idle prying can make people uncomfortable."
  fixed (b034)
- [x] 17000:1201 - 「どろどろ～っとした理由」 suggests a deliciously sordid or complicated backstory. "Some murky, stickyyy reason" sounds physically sticky and loses Velda's gossipy delight. - "Well, I bet there's a story there. You know, some reaaally juicy scandal that folks like us could never understand."
  fixed (b035)
- [x] 17040:02c0 - 「聞いちゃいけませんでしたね」 is a tentative confirmation. The English tag question ends awkwardly with a period. - "And I'm not supposed to ask what kind of work, am I?"
  fixed (b035)
- [x] 17040:0320 - 「余計なことに巻き込まれたくはあるまい」 warns against unnecessary trouble. "Get dragged into something you needn't" feels unfinished. - "That's right. You wouldn't want to get mixed up in trouble by asking."
  fixed (b035)
- [x] 17040:058b - 「そうだな」 agrees with Alef's suggestion. "So we had" is unnatural in American English. - "Indeed."
  fixed (b035)
- [x] 17060:0403 - 「なにより」 emphasizes the chief advantage. "For one thing" makes it merely one consideration. - "I prefer this kind of work. Above all, it doesn't reek of blood."
  fixed (b035)
- [x] 17060:05e7 - 「残りの人生は自分のために使う」 expresses Lasting's decision to live for himself. "What life I have left, I'll use for myself" is stiff. - "I'll live what remains of my life for myself. This job is the first step. You have my thanks for finding it for me."
  fixed (b035)
- [x] 17500:0254 - 「殺していいんだな」 seeks confirmation of permission. The declarative English makes that less clear. - "I'm free to kill him, then?"
  fixed (b035)
- [x] 17500:0888 - 「今やただの消耗品か」 reduces the former elite knight to something disposable. "Just another expendable" is awkward as a noun. - "Once one of the elite, and now he's expendable. Time can be so very cruel..."
  fixed (b035)
- [x] 17500:0e86 - 「動けなくなってから後悔したくないだろ？」 is a direct threat. "You don't want to be regretting it" dilutes Lasting's clipped menace. - "Talk while you still can. You'll regret it once you can't move."
  fixed (b035)
- [x] 17500:197f - 「リタを、リタを助けてくれ！！」 repeats Rita's name in desperation. The English retains the plea but loses the father's verbal stumble. - "They're at the church! Please, save Rita! Save my Rita!!"
  fixed (b035)
- [x] 17500:241b - 「後から必ず行く」 promises to follow Rita. "I'll come after you" can sound threatening in this scene. - "I'll follow you, I promise. So please..."
  fixed (b036)
- [x] 17500:2626 - 「さぁ、どうだかな」 is a dismissive rhetorical question. The period makes the English read oddly. - "Who can say?"
  waived: Lasting's flat delivery: he isn't asking
- [x] 17500:2b1a - 「ダグラスは、ダグラスは…」 is a panicked repetition of an unfinished question. "Where's Douglas?" adds a specific question and loses the hesitation. - "Douglas... What about Douglas...?"
  fixed (b036)
- [x] 17500:2c84 - 「契約外の仕事はせんぞ」 is a firm refusal. "I do no work outside the contract" sounds unnecessarily bureaucratic even for Lasting. - "I won't do anything beyond our contract."
  fixed (b036)
- [x] 17510:0856 - 「自分の手で解決したい」 means Bask wishes to resolve the affair himself. "By his own hand, somehow or other" is cumbersome. - "Right. He's a man with a strong sense of duty. He's determined to settle this affair himself."
  fixed (b036)
- [x] 17510:08de - 「自分の手駒」 means the men at Bask's disposal. "His own pieces" leaves the chess metaphor awkwardly incomplete. - "But the men at his disposal are no use to him in this affair. That's why Bask-sama chose you."
  fixed (b036)
- [x] 17510:1c7d - 「老人は忘れられるものだと思っていた」 is Lasting's dry observation that old men tend to be forgotten. "Were there to be forgotten" suggests that is their purpose. - "I'm honored anyone remembers me. I thought old men were soon forgotten."
  fixed (b036)
- [x] 17510:1f51 - 「更に強固になる」 means the rebels will be stronger. "More solid than ever" sounds awkward in Jerid's formal welcome. - "If that is true, I am delighted. With you at our side, we shall be stronger than ever."
  fixed (b036)
- [x] 17510:2219 - 「祖先の魂に報いる」 means honoring or repaying the debt owed to their forefathers. "Repay the souls" is an unnatural collocation. - "We must rise up. To honor the souls of our forefathers, we must purge this country, and we must do it now!"
  fixed (b036)
- [x] 17510:23c8 - 「つまらぬ意志をもった以上」 contemptuously dismisses Jerid's independent will. "A petty will of your own" sounds unnatural and blunts Lasting's condemnation. - "You've let your own petty ambitions rule you. You're no longer a knight."
  fixed (b036)
- [x] 17520:09ef - 「閣下」 is the formal address "Your Excellency." "My lord" is less specific and loses some of Lasting's ceremonial deference at their introduction. - "My name is Lasting, Your Excellency."
  waived: Bask is "my lord" to Lasting and Bren in the scenes that follow (17530), 閣下 included
- [x] 17520:0b79 - 「何故兄上が捨てたのか、私にはわからんよ」 expresses Bask's apparent sympathy. The inverted English sounds unnecessarily stiff. - “I cannot understand why my brother would cast aside a knight such as you.”
  fixed (b037)
- [x] 17520:0dae - 「宴をあなたは血で汚した」 means Lasting stained the banquet with blood. “You spilled blood” loses the pointed accusation of desecrating the occasion. - “You stained the banquet welcoming the Despinan ambassador to Daland with blood.”
  fixed (b037)
- [x] 17520:1fbd - 「どうやら今日は駄目なようじゃ」 is an elderly nobleman's resigned complaint. “A washout” sounds rather modern and casual alongside his other lines. - “I am tired of hearing that. It seems we shall have no luck today.”
  fixed (b037)
- [x] 17520:23c6 - 「私の力をもってすれば、お前の命なぞ…」 is a contemptuous, unfinished threat. “That life of yours is...” sounds translated. - “With the power I wield, I could have your life as easily as...”
  fixed (b037)
- [x] 17530:019c–01d9 - 「前の仕事の続きだ」「続き？」 is a short exchange about continuing the previous assignment. “A continuation” sounds bureaucratic even for Bask. - “We have more of the same work to do.” / “More?”
  fixed (b037)
- [x] 17530:083c - 「いや、ちょっと気になることがな…」 is Lasting's hesitant admission that something troubles him. “Something is just bothering me a little” is wordy for his clipped voice. - “Nothing. Something troubles me, that's all...”
  fixed (b037)
- [x] 17530:0a2e - 「どこまでも進んでいくしかないんだよ」 means he has no choice but to see it through. “As far as it takes you” is vague and weakens Bren's pressure. - “There's no turning back now. You've got to see it through to the end.”
  fixed (b037)
- [x] 17530:1962 - 「道具としては有能だ」 means Lasting serves Bask well as a tool. “An able tool” is an unnatural collocation. - “Let him. He makes a fine tool. Until I sit upon the throne, I shall get all the use out of him I can.”
  fixed (b037)
- [x] 17540:0422 - 「ただ確かめたいだけです。自分のやっていることがはたして王家のためになっているのか…」 expresses one continuous thought. The detached “Whether” clause reads awkwardly. - “No. I only wish to know whether what I am doing truly serves the royal house...”
  fixed (b037)
- [x] 17540:0b08 - 「おおいに役に立ってくれた」 is Bren's mocking acknowledgment of Lasting's usefulness. “A very great help to Bask-sama's plan” is cumbersome. - “You've done wonders for Bask-sama's plans.”
  fixed (b037)
- [x] 17550:01dc - 「人を殺しすぎた報いか」 means retribution for killing so many people. "Reward" introduces a sarcastic edge into his despair. - "Is this the price I pay for killing so many?"
  fixed (b038)
- [x] 17550:03cf - 「俺はいったい、どこへ行こうとしている…」 is a troubled question about where he is headed. The English cleft construction feels unnecessarily labored. - "Where... where am I trying to go..."
  fixed (b038)
- [x] 17560:0531 - 「何者か、そしてなんのために」 asks who is calling him and why. The repeated "what it is they call me for" is cumbersome for Lasting. - "Who is calling me, and why..."
  fixed (b038)
- [x] 17560:0630 - 「長いな…」 remarks on the seemingly endless corridor. "It's long..." sounds flat in isolation. - "This goes on forever..."
  fixed (b038)
- [x] 17560:0711 - 「そんなもの俺にはもうない」 means he no longer seeks anything. "I have no such thing" sounds as though he lacks a possession. - "What I seek? I seek nothing anymore. I have nothing left."
  fixed (b038)
- [x] 17560:0e60 - 「準備は出来ましたか？」 asks whether preparations are complete. "Are you ready?" sits awkwardly with the following "Yeah, it's ready." - "Is everything ready?"
  fixed (b038)
- [x] 17570:0107 - 「まさかこんな形で再会するとは思っていなかったが」 expresses surprise at the circumstances of their reunion. The standalone "Though" clause reads awkwardly. - "How many years has it been? I never imagined we would meet again like this."
  fixed (b038)
- [x] 17570:02b9 - 「結論から言わせて貰えば」 is a conventional way of getting to the point. "To put the conclusion first" is a literal calque. - "No, nothing like that. To come straight to the point, you will not be put to death."
  fixed (b038)
- [x] 17570:06e4 - 「それくらいの犠牲には目をつむろう」 means Duran is prepared to overlook those casualties. "That much sacrifice" sounds unnatural. - "Whatever the means, we stopped the revolt before it could divide the country, with minimal losses. We can overlook those deaths."
  fixed (b038)
- [x] 17570:097e - 「表向きは病死ということになる」 describes the official account of Bask's death. The future perfect makes an already completed death sound peculiar. - "The official account will be that Bask-sama died of an illness."
  fixed (b038)
- [x] 17570:0ab9 - 「忠誠に一点の曇りもない」 means his loyalty is beyond question. "A single cloud upon your loyalty" sounds translated even in royal speech. - "No one knows better than I that your loyalty is beyond question. Forgive me for being too blind to repay it." Those were his words.
  fixed (b038)
- [x] 18000:0479 - 「こんなに安くしてもらって、本当に助かりますよ！！」 expresses Ford's heartfelt relief at the discount. The opening infinitive makes his thanks awkward. - "Thank you so much! At that price, you're a lifesaver!!"
  fixed (b038)
- [x] 18000:0c02 - 「フォードの後ろ姿に見とれてただろ？」 teases Velda for admiring Ford as he walked away. "Gawking at Ford's back" puts undue emphasis on his anatomy. - "You couldn't take your eyes off Ford as he walked away, could you?"
  fixed (b038)
- [x] 18000:0fd6 - 「髪にみとれちゃってさ」 means she was absorbed in admiring his hair. "Got lost in Ford-san's hair" creates an unintended physical image. - "Haha, sorry. I got carried away admiring Ford-san's hair."
  fixed (b038)
- [x] 18010:03f7 - 「おだてても何も出ないぞ」 is repeated verbatim at 18010:0483. The choice could preserve the same wording and set up Ford's joke more directly. - "Flattery won't get you anything"
  waived: the choice window holds 24 letters; the spoken line at 18010:0483 has the full wording
- [x] 18010:0600 - 「必要経費は少しでも抑えないと」 "Keep my necessary expenses down, even if only by a little" is cumbersome even for Ford. - "There are, shall we say, various family circumstances. I have to economize wherever I can, even on necessities."
  fixed (b039)
- [x] 18010:07db - 「ほんの少しの差…私にとっては結構大きい」 The repeated "margin" construction sounds mathematical and misses Ford's rueful emphasis. - "It's only a small difference. To me, though, it means quite a lot."
  fixed (b039)
- [x] 18020:0400 - 「え、ええ、まぁ」 The English loses Ford's initial stammer. - "W-well, no, I haven't."
  fixed (b039)
- [x] 18020:06ea - 「これからの買い物を安く済ませることができるかどうか」 "Get today's shopping done cheaply" makes Ford's teasing request sound mechanical. - "If anything, I suppose I'm worried about how much today's purchases will cost me."
  fixed (b039)
- [x] 18030:045d - 「そうですね」 Ford considers Alef's offer. "That's true" sounds like agreement with a factual assertion. - "Well, then. Have you ever heard of a witch by the name of Fia?"
  fixed (b039)
- [x] 18030:0b9f - 「今回もまたなにか役に立つ物を売ってほしいです」 "I'd like you to sell me something useful again" is stiff and repetitive. - "Let me see. What you sold me last time proved quite useful. I'd like something just as useful today."
  fixed (b039)
- [x] 18050:0293 - 「いつもと顔つきが違う」 Alef notices Ford's expression. "Something different about your face" suggests a physical change. - "You've got a different look about you today."
  fixed (b039)
- [x] 18050:06d8 - 「今度来たときも安くして下さい」 "Please make it cheap" sounds unusually blunt for Ford. - "Thank you very much! I hope you'll give me a good price next time, too."
  fixed (b039)
- [x] 18060:025a - 「いい仕事を紹介してくれて」 "Introducing me to such a good job" is a calque. - "Yes. I'm most grateful to you for finding me such a fine job. Thank you very much indeed."
  fixed (b039)
- [x] 18060:0496 - 「いい仕事ですよ、これは」 The trailing "this one" sounds forced in Ford's register. - "The pay is fair, considering how dangerous Elnia is. Still, this is an excellent job."
  fixed (b039)
- [x] 18070:05b9 - 「最低ですね、そんなことをするなんて」 "The lowest thing I've ever seen anyone do" adds an absolute judgment that overshoots Ford's restrained reproach. - "How low of you to do such a thing."
  fixed (b039)
- [x] 18500:0293 - 「帝国とは１００年以上もいがみ合ってきた」 "At each other's throats with the empire" awkwardly combines two constructions. - "Who knows? We may be allies now, but the empire and Daland have been at each other's throats for over 100 years."
  fixed (b039)
- [x] 18500:03e5 - 「帝国の奴らは同じやり方で攻め込んできた」 "The empire's lot" sounds unnatural, and "attacked" loses the sense of invasion. - "That's exactly how those bastards from the empire invaded us in the last war. So we've got circumstantial evidence, at least."
  fixed (b039)
- [x] 18500:0a1e - 「砦の人員が減らされてるのは事実だ」 "The fort's numbers have been cut" is vague. - "It is true that our garrison has been reduced."
  fixed (b039)
- [x] 18500:0a58 - 「金で買える消耗品だからな」 The chilling assessment of hired adventurers is weakened by the stilted "expendables, to be bought with money." - "I cannot afford to lose valuable men over this. Adventurers are expendable. We can always hire more. We shall work them for all they are worth."
  fixed (b039)
- [x] 18500:0c89 - 「私は仕事運がないのでしょうか」 "Do I simply have no luck with work?" is awkward for Ford's private lament. - "I thought I'd have this job wrapped up in no time. Apparently I was mistaken. Why do I have such rotten luck with jobs...?"
  fixed (b039)
- [x] 18500:12ac - 「最高のマーケットができる」 presents war as a lucrative opportunity for adventurers. "It'll make the finest market there is" sounds unnatural. - "After all, there's no better market for adventurers than a war."
  fixed (b040)
- [x] 18500:1384 - 「目の前の現金の方に心が動くタイプ」 is Ford's wry preference for immediate payment. The literal heart metaphor and "may turn up who knows when" make the joke cumbersome. - "My apologies, but I'm the type who prefers cash in hand to the promise of money someday."
  fixed (b040)
- [x] 18500:16c2 - 「いくら抵抗しても無駄なことだ」 dismisses resistance. The English ends in a comma splice. - "There are any number of monsters around here. An endless army, you might say. Resist all you like. It's useless."
  fixed (b040)
- [x] 18500:1d91 - 「厄介なことになりそうだな」 anticipates trouble. "This looks to be troublesome" is stiff for a private observation. - "This could get troublesome..."
  fixed (b040)
- [x] 18510:04ea - 「道具が余計なことを考えない方がいい」 contemptuously tells the bandit to stop thinking beyond his orders. "Think about needless things" is awkward. - "A tool would do well to leave the thinking to its master."
  fixed (b040)
- [x] 18510:0526 - 「脳を動かしたところで何も出てこんだろ」 mocks the bandits' intelligence. "Nothing will come out" sounds mechanical. - "All you know is how to steal and kill. What could you possibly come up with, even if you used those brains of yours? A waste of effort."
  fixed (b040)
- [x] 18510:1435 - 「まだ黒幕がいたんですか」 reveals another person directing the plot. "There was still someone behind the scenes" reads awkwardly. - "I see. So someone else was pulling the strings. You may as well surrender, too."
  fixed (b040)
- [x] 18510:14ac - 「観念するのはお前だ」 throws Ford's demand back at him. Mirror the preceding verb for a sharper retort. - "Hmph. You're the one who should surrender."
  fixed (b040)
- [x] 18510:1c8b - 「あの容姿からしてデスピナの人間に間違いない」 identifies the man by his appearance. The English has a comma splice. - "Judging by his appearance, there's no doubt he's a Despinan..."
  fixed (b040)
- [x] 18520:0832 - 「戦争を再開すべき」 means resuming the war. "Reopen the war" is unidiomatic. - "Of late, some have begun to insist we scrap the armistice and resume the war with Despina. The knights and other military men above all."
  fixed (b040)
- [x] 18520:0e89 - 「頼みだなんて、なぜそんな水くさいことを言うんだ！」 is an old friend's affectionate reproach for standing on ceremony. "A request? Why must you be so distant!?" sounds clinical. - "Of course I'd help my best friend out of trouble! What's all this about asking favors!? Since when do we stand on ceremony?" That's what he would say.
  fixed (b040)
- [x] 18520:1a70 - 「死にたいらしいな、若造」 is a knight's contemptuous threat. "Wanna" clashes with "whelp" and echoes the bandit's slang at 18510:06fc. - "You must have a death wish, boy."
  fixed (b040)
- [x] 18520:2015 - 「なんとかあの騎士達を退治してもらえないでしょうか」 is an earnest, polite appeal. "Could you not find some way" sounds reproachful. - "I will guide you to the castle. Could you please find some way to defeat those knights?"
  fixed (b041)
- [x] 18520:233c - 「私と一緒にダーラントに帰っていただきます」 is Ford's firm ultimatum. "I will have you return ... together with me" is cumbersome. - "If you won't do as I say, we'll both be returning to Daland."
  fixed (b041)
- [x] 18520:2723 - 「女の足だ」 dismisses how far a woman can travel on foot. "She is on foot, and a woman" sounds unnaturally segmented. - "A woman on foot cannot get far. We will have her soon enough."
  fixed (b041)
- [x] 18520:278c - 「苦労を無駄にしてほしくない」 refers to wasting their efforts. "See them wasted" has an awkward antecedent in "great pains." - "I do hope so. We went to considerable trouble to abduct her. I would hate to see it all go to waste."
  fixed (b041)
- [x] 18520:2963 - 「次の計画があるのでな」 means another plan awaits them. "There is the next plan to see to" is stiff even for a knight. - "We shall return to Daland, then. We have another plan to attend to."
  fixed (b041)
- [x] 18520:2bbc - 「奴らが動くはずがない」 means the authorities should never have taken action. "They would never move" is vague. - "Impossible. They would never have sent troops."
  fixed (b041)
- [x] 18520:2ce9 - 「無駄なあがきはやめることです」 is a warning against futile resistance. "Cease your futile struggling" sounds translated. - "We already have this place completely surrounded. Resistance is futile."
  fixed (b041)
- [x] 18520:2ee7 - 「嘘がばれないうちに」 is Ford privately acknowledging his bluff. The passive phrasing is unnecessarily formal for his aside. - "Now then, I'd best be off before they see through my bluff."
  fixed (b041)
- [x] 18530:100c - 「折角昔のよしみで薬を作ってやったっていうのに」 is Fia complaining about a favor she did for an old acquaintance. "I kindly make a medicine" is unnatural and loses her conversational rhythm. - "Honestly... The quality of my clientele has really gone downhill. I go to the trouble of making some medicine for old times' sake, they use it for that, and now they want to shut me up?"
  fixed (b041)
- [x] 18530:13e2 - 「あの時預けていた勝負」 recalls their unfinished duel. The opening fragment and "I'll have you accept it" make Ford's challenge sound mechanical. - "We had to put off our duel last time. I must insist you accept my challenge now."
  fixed (b041)
- [x] 18530:165f - 「目のある者がおらぬ」 means nobody at court recognizes talent. "Has eyes to see" leaves the compliment unnecessarily obscure. - "Magnificent. Your skill is wasted on the life of an adventurer. It seems no one at the court of Daland has an eye for talent."
  fixed (b041)
- [x] 18530:1ca4 - 「やっぱりびっくりしたかしら？」 is Fia teasing Ford about his predictable surprise. "Did I surprise you after all?" suggests she had doubted it. - "Bingooo! Hee hee, surprised you, didn't I?"
  fixed (b041)
- [x] 18530:1faa - 「安く作ってやった」 means she gave him a favorable price. "Made it cheap" can suggest inferior workmanship. - "When he placed the order, he told me it was for refining mithril ore. I've known him for ages, so I even gave him a discount, and then he goes and..."
  fixed (b041)
- [x] 18530:2272 - 「デスピナの連中」 refers casually to the Despinans. "One of that Despina lot" sounds awkward. - "Besides, that man you were fighting just now was one of those Despinans, wasn't he?"
  fixed (b041)
- [x] 18540:0263 - 「誤解を招くようなこと言わないで下さい」 is Ford's flustered response to Fia's teasing. "Invite misunderstanding" sounds bureaucratic. - "Please don't say things that might give people the wrong idea. So, do you think we can get the remaining ingredients?"
  fixed (b041)
- [x] 18540:0852 - 「しかも助けを求めているのに」 emphasizes Ford's unwillingness to abandon someone explicitly asking for help. "On top of that" makes their plea sound like another inconvenience. - "That's true. But I simply can't turn my back on someone in trouble, especially when they've asked me for help."
  fixed (b041)
- [x] 18540:0d05 - 「かなり大きいものだな」 expresses surprise at the ruins' size. "This is quite a size" sounds unnatural in American English. - "Ruins of the old civilization... They're quite large."
  fixed (b042)
- [x] 18540:1177 - 「なんとか片づきましたね」 conveys relief at having managed the fight. The English loses the sense of effort. - "Phew, I managed to take care of them."
  fixed (b042)
- [x] 18540:15fa - 「！！」 marks a sudden realization. The added ellipsis introduces an unnecessary pause before the alarm. - "There are more of them this time. !! Here they come!"
  fixed (b042)
- [x] 18540:1c25 - 「私もそれに応えないとね」 means Fia should match Ford's efforts. "Live up to that" is vague, and the boast that follows is awkwardly phrased. - "You've been working so hard, I have to do my part too, don't I? Of course, only I could do it this quickly."
  fixed (b042)
- [x] 18550:05da - 「いや、だからこそなのだろうな」 is Duran correcting himself as he realizes why the attacks are happening now. The repeated "such a time" weighs down the realization. - "Perhaps. At such a crucial time... No, that must be precisely why. But we cannot delay the summit."
  fixed (b042)
- [x] 18550:06c9 - 「私でよければいかようにでもお使い下さい」 is Ford's humble offer of unrestricted service. "If I will do" and "make use of me" sound translated. - "If you think me suitable, Duran-sama, I am entirely at your service." Omit "Duran-sama" here to follow the original's bare address.
  fixed (b042)
- [x] 18560:01d7 - 「これも父上の加護のおかげか…」 wonders whether Ford owes this opportunity to his father's protection. The English drops the connection to his new responsibility. - "Do I owe this to Father watching over me, too...?"
  fixed (b042)
- [x] 18560:06a0 - 「目のある奴がいたらしい」 grudgingly acknowledges someone's ability to recognize talent. "Has eyes to see" is a conspicuous calque. - "I never imagined they would send you. I did not take you for a knight, but it seems someone in Daland can recognize talent after all."
  fixed (b042)
- [x] 18560:0b64 - 「和平などというものは決して許すことのできん愚行なのだ」 is Ash's bitter condemnation of peace. "This thing called peace is a folly that can never be forgiven" sounds detached at the emotional climax. - "What you say is true. But for those of us who lost comrades and family to you men of Daland, making peace is an unforgivable act of folly."
  fixed (b042)
- [x] 18560:0df8 - 「これで終わりにしたいですね。ダーラントとデスピナの人間が戦うのは」 expresses Ford's wish that this be the last such fight. The detached English fragment reads awkwardly. - "I hope this is the last time the people of Daland and Despina have to fight each other."
  fixed (b042)
- [x] 18570:0585 - 「互角以上の戦いが出来る」 means Ford can at least hold his own against Lasting. "Fight him as an equal or better" is awkward. - "Perhaps you could... No, I am certain you will be at least a match for him."
  fixed (b042)
- [x] 19990:00d0 - 「美しささえ感じさせるほど」 describes an edge so fine it is beautiful. "A marvel that even strikes one as beautiful" is unnecessarily cumbersome. - "A katana designed above all for slashing. Its remarkably keen edge is a thing of beauty."
  fixed (b042)
- [x] 19990:0134 - 「アカギに特殊技法を施す」 means modifying an Akagi using a special technique. "A special technique worked upon" is unnatural. - "An Akagi modified with a special technique that lets it cut even the dead."
  fixed (b042)
- [x] 19990:033a - 「切断と刺突を両立させ」 describes a blade equally suited to cutting and thrusting. The inserted "the basics of the sword" interrupts the description. - "A well-balanced, double-edged sword equally suited to cutting and thrusting. It can be wielded with one hand or two."
  fixed (b042)
- [x] 19990:04b2 - 「俗に言うレイピアその物である」 identifies the weapon as a textbook rapier. "The very thing commonly called" is a calque. - "A slender sword made for thrusting. A classic example of a rapier."
  fixed (b042)
- [x] 19990:04f0 - 「このクラスから実戦向き」 means this is the first grade suitable for actual combat. "From this class up" sounds mechanical. - "A sword one size larger than the Slash Tail. This is the first rapier in its class fit for real combat."
  fixed (b042)
- [x] 19990:0676 - 「接近戦と遠距離戦をも可能にした」 describes the spear's versatility at different ranges. "Able to fight" makes the spear itself the combatant. - "An iron spear designed for thrusting at both close and long range. Its simple construction makes it easy to maintain."
  fixed (b042)
- [x] 19990:078e - 「致命的なダメージ」 means potentially fatal injury - "Deal an enemy fatal damage" is awkward. - "Its intricate flame-shaped tip can inflict fatal wounds. It is imbued with fire magic."
  fixed (b043)
- [x] 19990:09d4 - 「通常の斧槍では考えられない」 means extraordinary for a halberd - "Unheard of in its kind" is unidiomatic. - "Its blade is as long as a sword's, unheard of for a halberd. Its blue aura enables lightning magic."
  fixed (b043)
- [x] 19990:0aee - 「雷撃魔法の魔弾」 means bullets imbued with lightning magic - "Magic bullets of lightning" reads awkwardly. - "Just a Vector with a longer barrel and larger magazine for more power. It fires bullets imbued with lightning magic."
  fixed (b043)
- [x] 19990:0ba4 - 「遺跡から発掘された武器を基にして」 describes the gun's design - The dangling introductory phrase makes the bullets sound modeled on an excavated weapon. - "Modeled on a weapon unearthed in ruins, this gun fires much faster, more accurate magic bullets. Its power is immense."
  fixed (b043)
- [x] 19990:0d60 - 「ジャバのウロコで組み合わせて」 means assembled from scales - Singular "from Java Scale" sounds unnatural here. - "Made from Java Scales, this armor is sturdy and very easy to move in. Its weight is a drawback."
  fixed (b043)
- [x] 19990:0e68 - 「騎士の鎧の代名詞的な」 means the quintessential knight's armor - "A byword for knights" misuses the idiom. - "The quintessential knight's armor. Made entirely of joined iron plates, it is heavy but offers solid protection."
  fixed (b043)
- [x] 19990:11a2 - 「心強い守り」 means dependable protection - "A reassuring defense" sounds translated. - "A statue in the shape of a mermaid. Its blessing should grant you reliable protection."
  fixed (b043)
- [x] 19990:12c6 - 「威力はさほどのものではない」 means the bomb is relatively weak - "Its power is nothing much" is clumsy. - "A magic bomb. Its simple design keeps costs down, but it packs little punch."
  fixed (b043)
- [x] 19990:1308 - 「俗に言うステレオ型」 means commonly known as the stereo type - The opening is unnecessarily roundabout. - "A magic bomb commonly known as the stereo type. Its blast covers a wide area."
  fixed (b043)
- [x] 19990:1412 - 「重いという弱点を克服しつつ」 means the excessive weight has been addressed - The nested apposition interrupts the sentence. - "Lighter than the Metal Fist, these gauntlets use magic to boost defense even further."
  fixed (b043)
- [x] 19990:14b2 - 「無駄な動きを抑えてくれる」 means eliminating unnecessary movement - "Curbs its wearer's wasted movements" is stiff. - "A gleaming silver magic ring set with a green gem. It helps the wearer move more efficiently."
  fixed (b043)
- [x] 19990:1704 - 「低予算で作られているだけに強度、魔力は低い」 attributes both weaknesses to inexpensive production - Repeated "low" sounds mechanical. - "A magic alloy made by fusing several minerals with a special technique. Cheap to produce, it lacks strength and magic."
  fixed (b043)
- [x] 19990:17ca - 「本来の合成法に高度な技術を取り入れて」 means improving the original process with advanced techniques - The distinction from the preceding alloys is lost. - "A magic alloy made by refining the original process. Its great hardness and resistance to high-level magic make it highly desirable."
  fixed (b043)
- [x] 19990:18f0 - 「黒く輝く大きな樹木」 describes a large, lustrous black tree - "A great tree of gleaming black" is unnatural. - "A large, glossy black tree from the Great Crinia Forest. Its sturdy wood is used for everything from buildings to weapons."
  fixed (b043)
- [x] 19990:1a20 - 「薬草」 means a medicinal herb - American English normally uses "an herb." - "An herb with spiraling stems and leaves. Those who take it gain extraordinary agility for a short time."
  fixed (b043)
- [x] 19990:1b8a - 「生息地のクァド湖」 identifies Lake Quad as the dinosaur's habitat - The English retains the geographical reference but drops that relationship. - "Bone of a fire-breathing carnivorous dinosaur once common in the volcanic region north of its home, Lake Quad. It holds magic."
  fixed (b043)
- [x] 19990:1c4c - 「非常に危険で獰猛な肉食魔獣」 means an exceptionally dangerous, savage, carnivorous magical beast - The danger and magical nature of the creature are understated. - "The huge claw of the Eshumil, a deadly, savage magic beast. Its magic makes it prized for the finest weapons and armor."
  fixed (b043)
- [x] 19990:1fcc - 「それ故に少々値が張るが」 means its rarity and pedigree command a premium - "A little pricey for that" sounds like a complaint about value. - "A rare metal mentioned even in ancient texts. It commands a premium, but the items made from it are always worth the price."
  fixed (b043)
- [x] 19990:208a - 「剣等に使われるルストニウム」 specifically identifies Lustnium as the sword material - The trailing modifier makes it unclear which alloy is used for swords. - "The ultimate magic alloy for armor, counterpart to the sword alloy Lustnium. Whoever equips both is unrivaled."
  fixed (b043)
- [x] 19990:20f0 - 「不思議な魔力が潜んでいることから」 explains the nickname - "For the strange magic within" is stiff. - "Made from crushed stars that fell from the sky. Its mysterious magic has earned it the name \"Shard of God.\""
  fixed (b043)
- [x] 11300:00cd - The map names the Great Crinia Forest - "Crinia Forest" drops the qualifier retained in 19990:18f0 and the glossary. - "Great Crinia Forest"
  waived: the map menu holds 14 letters a row; the description at 19990:18f0 has the full name
- [x] 19990:1b8a - The dinosaur material is a bone - The description never identifies the skull named in the inventory at exe:8004ef7c. - "The skull of a fiery, flesh-eating dinosaur once common in volcanic lands north of its home, Lake Quad. It holds magic."
  fixed (01_01_system_shop_and_town_menus)
- [x] 19990:1cb0 - A marine mammal's long, spiraling protrusion - "Horn" conflicts with the inventory's Ikkaku Tusk and obscures the distinction from the following Zebul Horn. - "The tusk of a nearly extinct mammal of the Zenopia Sea. Long and spiraled, it holds unfathomable magic."
  fixed (01_01_system_shop_and_town_menus)
- [x] 12000:1867 - Alef slowly begins opening the door - The completed action slightly blunts the interruption that sets up Velda's door gag. - "Then, slowly, I started to pull it open..."
  fixed (02_02_prologue_and_the_debt)
- [x] 12010:238c / 12100:1c92 - Aroa gently reassures Alef about his guilt - "I don't think it's anything you have to feel responsible for" sounds unusually elaborate for Aroa during an intimate exchange. - "Um, please don't worry about my legs. I don't think you should blame yourself, Onii-chan. You don't have to become a doctor just for me."
  fixed (02_02_prologue_and_the_debt)
- [x] 12020:19d9 / 12020:1b8e - Velda assesses whether Alef is dependable - The contrasting branches could echo Mash's earlier dismissal at 12020:10f3 more clearly through shared wording. - "Well, sounds like we can count on you! Good thing, too, or we'd be in trouble." / "You don't sound too sure we can count on you... Come on, have a little faith in yourself!"
  fixed (02_02_prologue_and_the_debt)
- [x] 12030:07df - Anita vows to show what the woman he belittled can do - "This woman you're looking down on" sounds labored in the middle of her furious challenge. - "I'll show you just what a woman can do!"
  fixed (03_03_around_town)
- [x] 12050:1238 - Eimie warns Grad that his mouth will get him into trouble - "Loose lips" suggests indiscretion more than the deadpan threat that makes Grad backpedal. - "Know what a big mouth can get you into?"
  fixed (03_03_around_town)
- [x] 12060:1404 / 12060:14ad - Crave plans to visit the day after tomorrow, then says goodbye until tomorrow - The Japanese itself switches dates, but the English makes the intended visit sound inconsistent. - "To get geared up for work, what else? Well, see ya then!"
  waived: 14ad now says "see ya then", which fits the day after tomorrow
- [x] 12070:14b6 - Alef realizes Ford sold the book to finance his preparations - The trailing "too" can suggest someone else is selling books for the same reason. - "Wait, did you sell that book to pay for your gear?"
  fixed (03_03_around_town)
- [x] 12090:4c2c - Althea works in a separate room from Mash - "Share a room" briefly suggests sleeping arrangements, blurring the transition to Cliff's plans for the workshop - "So she and Mash have separate workshops."
  fixed (04_04_opening_day_and_new_staff)
- [x] 12370:06d8 - Alef was reluctant to take on the job when he returned - "Hated this job" overstates his initial feelings and makes Velda's gentle observation more pointed - "You didn't even want this job when you first came back, did you?"
  fixed (04_04_opening_day_and_new_staff)
- [x] 12370:08b5 - Velda wonders how the adventurers are holding up - "Hard at work" shifts her closing thought toward their industriousness, weakening the quiet concern behind her earlier questions about the snow - "I wonder how everyone's holding up out there..."
  fixed (04_04_opening_day_and_new_staff)
- [x] 12380:0352 - The memory will keep returning unless Alef can heal Aroa - "Until the day I healed Aroa" risks implying that her recovery eventually happened, especially in retrospective narration - "But it would keep coming back. Unless I could heal Aroa..."
  fixed (04_04_opening_day_and_new_staff)
- [x] 12390:1a1a - Eimie smugly takes credit for Alef's success - The long, carefully phrased boast loses some of her clipped, streetwise delivery - "Yeah. Where'd you be today if we hadn't been nice enough to use your weapons?"
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12430:074b - Alef recalls how readily his father would have listened - "My late dad" sounds unusually formal for Alef talking about Dad - "Doesn't interest me. Dad would've been all ears if he were still around, though."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12440:0128 - Ford approaches the Elnia Mountains on his way to the Tower - "Where the Tower is said to be" places it in the mountains, while the glossary places it beyond them - "Past here lie the Elnia Mountains. Beyond them, they say, is the Tower..."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12450:095c - Eimie admits she had high hopes for the Tower - "Still, what a shame" sounds more like Ford than Eimie - "Still, what a letdown... I had high hopes for this place."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12450:1007 - Crave dismisses the legendary Tower as a huge stone structure - Lowercase "tower" breaks the glossary's capitalization rule - "No enemies worth fighting, no treasure worth taking. It's just a stupidly huge stone Tower, that's all..."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12450:11a4 - The Tower asks whether Crave sought it - "Is it you who seeks me?" sounds unnecessarily archaic and awkward for its formal modern voice - "Are you the one who seeks me? Speak your wish."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12510:0c07 - Alef wonders about Crave's range of appeal - "Cast a net" suggests Crave actively pursues these admirers, making the little girl's innocent crush sound more uncomfortable than the setup warrants - "Just how young do Crave's fans get...?"
  waived: the Japanese is about Crave's range, not his fans; an earlier review asked for this wording
- [x] 12510:1e0b - An adventurer is getting more requests for bloody work - The English shifts the warning from increasingly violent commissions to jobs ending in bloodshed, weakening the connection to his decision to quit - "I'm getting a lot more offers for bloody work these days. Is that another sign of trouble brewing?"
  fixed (06_06_town_talk)
- [x] 12530:0665, 12530:0955 - Grad pitches his new stock - Both follow a greeting already ending in "eh?" The immediate repetition makes his otherwise natural merchant patter sound mechanical - "Got some new goods in too, so take your time and have a look." / "I've brought in some new goods. Why not buy some and give 'em a try?"
  fixed (06_06_town_talk)
- [x] 12540:12fb - The tavern keeper admires the woman who defeated the bandit chief - "Good for her" sounds faintly patronizing after the earlier adventurer's worried assessment of Anita - "I hear an adventurer took down the chief of those bandits who were running riot all over Daland. A woman, they say. Now that's quite a feat."
  fixed (06_06_town_talk)
- [x] 12600:5723–573b - The sword and Halberd setup sounds like "Kent," recalling the American joke book - The English keeps the Draisen pun but loses the possible Kent callback - "What's Kent doing with that Halberd?" / "He's Draisen the roof!"
  waived: Kent is a name only the Japanese pun needs; the Halberd and Draisen joke stands by itself
- [x] 12600:57be–57e1 - It's already Tuesday and he still hasn't come home - The English drops the impatient complaint that gives the weekday pun its punch - "He said he'd be back in two days." / "Well, it's Two's-day! Where is he!?"
  waived: "two days" setting up "Tuesday" is the wording an earlier review asked for, and it is a joke by itself
- [x] 12600:58d1–58f6 - A beef-filled confection prompts a pun on Peacemaker - "Beefmaker" preserves the shop reference but loses the confectionery half of the wordplay - "Hey, this pastry's got beef!" / "Peacemaker? More like Beef Baker!"
  waived: "Beefmaker" has to sound like Peacemaker, the shop's name; "Beef Baker" loses that
- [x] 13010:028f - Anita explains the reported sighting of Radil - "Radil, the wanted man" sounds unusually stiff for Anita's casual explanation - "Yep. Word is somebody spotted Radil near Fin. There's a bounty on his head, so I'm gonna see if it's true."
  fixed (08_08_anita_in_the_shop_the_bandits)
- [x] 13020:09cd - Anita teasingly recognizes Alef's sales pitch - "You're a good salesman" sounds like straightforward praise and weakens the recurring tease at 13030:07dc - "You're quite the salesman..."
  fixed (08_08_anita_in_the_shop_the_bandits)
- [x] 13510:14a5 - Anita guesses that the ghost got driven out himself - The long construction slows the punchline before his embarrassed denial - "Hmm... You tried to chase them out and they chased you out instead, didn't they?"
  fixed (08_08_anita_in_the_shop_the_bandits)
- [x] 13520:05b1 - Leda promises her underlings generous rewards once she takes over - The neutral wording loses some of her dismissive superiority and the shift in register when addressing her men - "Yes, yes. Once I'm chief, you boys can name your price."
  fixed (08_08_anita_in_the_shop_the_bandits)
- [x] 13530:2654 - Anita wonders what kind of upbringing Katua had - "How on earth were you raised?" sounds like a reprimand about manners, weakening the hint of Katua's sheltered upbringing - "Just how pampered were you growing up?"
  fixed (09_09_anita_the_eloping_couple_and_the_dragon)
- [x] 13540:2092 - Anita dismisses the inevitability of war - "And it's not certain there'll be a war" sounds unusually detached for her confrontation with Leda - "That's got nothing to do with the job. Besides, who says there's gonna be a war?"
  fixed (09_09_anita_the_eloping_couple_and_the_dragon)
- [x] 13540:278b - Anita affectionately encourages the couple as she leaves - "Do your best" feels generic after her heartfelt request that they stay together - "Well, I'm off. Take care, you two. Hang in there, okay?"
  fixed (09_09_anita_the_eloping_couple_and_the_dragon)
- [x] 14030:078c - Alef asks about Ylis's goal. - "What is this goal?" sounds unusually stiff for Alef, even in his more courteous register with Ylis. - "What's your goal?"
  fixed (10_10_ylis)
- [x] 14520:17fc - Edge dismisses the importance of still being human. - "So what if I am?" immediately follows Ylis's hypothetical about his being a monster, momentarily muddying what he concedes. - "What difference does it make? There ain't a soul left who'd take me for human, not with a body like this. I can't go back to town, and I can't do my job, neither."
  fixed (10_10_ylis)
- [x] 14520:1fa5 - Jakob congratulates his supposed son on receiving life three times. - The cumbersome future perfect weakens his amused, sinister paternal delivery. - "My son, how fortunate you are. You get to receive the gift of life three times."
  fixed (10_10_ylis)
- [x] 14560:0e7c - The Tower assumes Ylis is satisfied because it fulfilled her wish. - "You must be satisfied" can sound like an order. A cold rhetorical question would make its literal understanding of the bargain clearer. - "It has been possessed by an evil spirit. Wandering souls are forever seeking an empty body. But your wish has been granted. Are you satisfied?"
  fixed (10_10_ylis)
- [x] 15020:0348 - Alef gives the conventional thanks for his prosperity. - "Thanks for asking" weakens the opening for Eimie to claim the credit herself at 15020:038d. - "Business is booming, thanks."
  fixed (11_11_eimie)
- [x] 15550:01c7 - The merchant provisionally accepts the tablet's account. - "We should take what's on the stone tablet as fact" sounds unusually categorical alongside his immediate reservation. - "I'd say we can trust what's on the stone tablet. I can't be sure until I see it for myself, but it's well worth looking into."
  fixed (11_11_eimie)
- [x] 15560:10ed - Alef dryly questions Eimie's way of asking a favor. - "That dangerous thing" sounds stilted and dulls his deadpan response to being held at gunpoint. - "With that thing pointed at me?"
  fixed (11_11_eimie)
- [x] 16530:1822 - Zeda acknowledges that his followers were no match for Crave - Restore the verbal echo of Crave's subsequent admission at 16530:1f81. - "You are quite skilled with a sword. No wonder they were no match for you."
  fixed (12_12_crave)
- [x] 16540:078f, 16540:0831 - Gaia explains what his special gear will accomplish and when he can make it - "Those" and "them" have no plural antecedent after "some gear." - "With it, at least you won't take another one-sided beating." / "I can't make it right away, though. I need all sorts of materials, and one of them is a real headache."
  fixed (12_12_crave)
- [x] 16540:0f2a, 16540:0f4b, 16560:1a9c, 16560:1abd - Crave falls silent before confronting the hydra and again before bidding Zelphis farewell - The nine- and six-dot strings depart from the prescribed ellipsis handling. Keep the separate messages for the pauses. - "..." for each.
  waived: lines of dots only are filled in by the build at the length of the Japanese: three beats, each shorter
- [x] 16560:19cf - Crave rejects the example of the man he once idolized - "I won't end up like you" conveys the meaning, but closer wording would sharpen the reversal of "I wanna be like Zelphis" at 16030:05ba and 16550:1070. - "I won't be like you."
  fixed (12_12_crave)
- [x] 17500:10e9 - Lasting dismisses the bodyguards' chatter and challenges them to attack - The lengthy final sentence blunts his contempt and makes him sound unusually talkative himself - "Enough babbling. Come at me. Violence is all you're good for. I've no use for your words!"
  fixed (13_13_lasting)
- [x] 17510:124e - Lasting offers to sell Jerid something useful, obliquely referring to himself - The English obscures Lasting's role as the seller, making the guard's immediate inference about mercenary work less natural - "I've something to sell him. Something he'll find useful in the days ahead."
  fixed (13_13_lasting)
- [x] 17510:23c8 - Lasting condemns Jerid for developing a will of his own - "A petty will of your own" sounds awkward at a pivotal statement of Lasting's creed. Preserve the wording that Bask later turns against him at 17540:0512 - "So you have a will of your own. A petty one at that. You are no longer a knight."
  fixed (13_13_lasting)
- [x] 17550:040d - Lasting insists he has nowhere left to go even as something draws him onward - "There should be nowhere left" sounds oddly analytical amid his despair - "I thought I had nowhere left to go. Nowhere..."
  fixed (13_13_lasting)
- [x] 18500:0c89 - Ford ruefully wonders why his jobs always go wrong - "It seems not to be" makes his private complaint unnecessarily stiff. - "I thought this would be an easy job. Apparently not. Do I just have bad luck with work...?"
  fixed (14_14_ford)
- [x] 18520:0be8 / 18520:0c74 - Duran admits he tried to accept sacrificing Lydia before acknowledging his feelings as a father - "So I tried to convince myself" and "that girl's father" make his transition from statesman to distressed parent sound distant. - "Some sacrifices are unavoidable if the talks are to succeed. There's no other way. Or so I tried to tell myself." / "But I'm not only this country's chancellor. I'm also her father."
  fixed (14_14_ford)
- [x] 18530:1b39 - Fia takes an appreciative look at Ford - "You're rather nice" sounds like a judgment of his manners, weakening the payoff to the earlier rumors about her taste in young men. - "Well, well. I like what I see, Ford-kun."
  fixed (14_14_ford)
- [x] 11300:00cd - World map destinations - "Crinia Forest" drops "Great" from the established name used in 19990:18f0. - "Great Crinia Forest"
  waived: the map menu holds 14 letters a row; the description at 19990:18f0 has the full name
- [x] 11310:0c47 - Keith is apparently seeking good weapons for his master - The English presents his motive as confirmed, losing the tentative nature of the customer notes. - "An adventurer hired by a noble. An expert judge of arms, apparently seeking fine weapons for his master."
  fixed (01_01_system_shop_and_town_menus)
- [x] 11330:0253 - Mash gives the remaining time on an existing order - "Another {D0}-day job" sounds like a fresh assignment and makes his progress report ambiguous. - "Don't rush me. {I0}? It'll be ready in {D0} days."
  fixed (01_01_system_shop_and_town_menus)
- [x] 11340:03e8 - Marcus estimates the remaining work - The same "another {D4}-day job" construction obscures the countdown and makes Marcus sound unnecessarily like Mash. - "Still working on {I4}, pal. Give me another {D4} days or so."
  fixed (01_01_system_shop_and_town_menus)
- [x] 19010:01b9 - Ortega asks the customer to return after the specified interval - "Another {D1}-day job" repeats Mash's phrasing instead of Ortega's relaxed, courteous invitation. - "{I1}? Come back in {D1} days, if you would."
  fixed (01_01_system_shop_and_town_menus)
- [x] 12010:2009 / 12100:19b9 - Aroa felt sorry for her brother - "I just thought it'd be so sad" makes her concern more abstract and weakens the surprise that she's worried about Alef despite her own predicament. - "Well, I felt sorry for you."
  waived: an Important of the batch review: naming Alef here gives the answer away before his "Huh?"
- [x] 12020:1b8e - Velda teases Alef for sounding unreliable - "You don't sound like somebody we can count on" is rather cumbersome for her brisk delivery. Keep the echo of Mash's earlier judgment. - "You don't sound too dependable... Come on, have a little confidence!"
  fixed (02_02_prologue_and_the_debt)
- [x] 12020:1fd7 - Alef acknowledges there's no backing out - The wording misses an opportunity to establish the glossary's recurring phrase for the same sentiment. - "Thanks. I'll give it a shot. There's no turning back now."
  fixed (02_02_prologue_and_the_debt)
- [x] 12030:07df - Anita throws the man's contempt for women back at him - The generic challenge loses a little of the personal sting of her earlier outburst - "I'll show you what this woman you're looking down on can do!"
  waived: the longer wording was the one an earlier pass called labored; this is the short, angry version
- [x] 12050:1238 - Eimie warns Grad that loose talk brings trouble - The awkward phrasing blunts her deadpan threat and Grad's immediate backpedaling - "Ever hear the saying 'Loose lips get you in trouble'?"
  waived: short and deadpan as it is; the saying itself is explained by Grad's answer
- [x] 12070:1514 - Ford reluctantly sells his father's treasured books out of necessity - "Sentiment doesn't pay the bills" sounds a little too dismissive of his attachment to them - "Well, yes... They're from the library my late father left me. I'd much rather keep them, but I'm afraid I have little choice."
  waived: the idiom weighs an attachment against need, and "I'd rather not sell them" keeps his reluctance
- [x] 12080:0f52 - Reuter tactfully persuades Lasting to postpone his purpose - The convoluted phrasing weakens the quiet authority that finally gets through to Lasting - "Surely what you have set your heart on can wait a little longer."
  fixed (03_03_around_town)
- [x] 12330:047e - Gaia has been made to do disreputable work and wants an honest job - "Doing no-good work" sounds awkward and weakens his dry delivery - "They've had me doing some pretty sorry work. About time I did something decent."
  fixed (04_04_opening_day_and_new_staff)
- [x] 12330:0cf5 - Crave quietly accepts Alef's refusal - "...I see." slips into Ford's register and loses a little of Crave's boyish disappointment - "...Oh. Okay."
  fixed (04_04_opening_day_and_new_staff)
- [x] 12340:0ad2 - Velda calls Alef out for passing the unwanted medicine off on her - "Making ME try it" loses the emphasis on his transparent attempt to dodge the test - "Then why are you trying to pawn it off on me?"
  fixed (04_04_opening_day_and_new_staff)
- [x] 12340:13ab - Alef concludes that Althea should be kept away from developing new medicines for a while - "I'd better" shifts the closing narration into present-tense deliberation - "I figured I'd better keep Althea away from developing new medicines for a while..."
  fixed (04_04_opening_day_and_new_staff)
- [x] 12390:33b0 / 12400:1c95 - Alef knows he has a home and someone waiting for him - The literal phrasing makes the emotional payoff of Aroa's farewell a little awkward. Suggested EN: "I didn't need to turn around. I had a home to come back to, and someone there waiting for me."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12420:04ca - Bezel gently asks his sister to stop looking so tearful - "You mustn't look like you're about to cry" sounds slightly admonishing during his final attempt to comfort her. Suggested EN: "Come on, Sis. Don't look so sad."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12440:0c9d - Lasting reluctantly acknowledges that he must defend himself - "If trouble comes to me, I have to fight it off" loses some of his terse, weary resolve. Suggested EN: "Still, I must defend myself."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12450:0dd9 - Eimie boasts that the fight was child's play - "Too easy for me. Now then" sounds less cocky and streetwise than her surrounding dialogue. Suggested EN: "Hee hee. Piece of cake. Now let's see what's back here."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12450:2235 - Anita urgently warns Eimie to get out - The repeated conditional slows the alarm. Suggested EN: "If it is, we'd better get out of here!"
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12450:2dca - Lasting accepts the disappointing truth behind the legend - "Well, that's reality for you" comes close to Crave's earlier colloquial delivery. Suggested EN: "The treasure was only a legend, after all. Such is reality."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12510:12ae / 12540:12fb - Both speakers recount the defeat of the gang terrorizing Daland - Switching from "thieves" to "bandits" weakens the connection between the girl's excitement and the tavern keeper's confirmation - "My daddy told me an adventurer beat those bandits who were running wild all over Daland, too!"
  waived: the girl now says "bandits", as the tavern keeper does
- [x] 12540:172a - The Heal Ring eliminates the need to carry medicine - "Take medicine on a job" can sound like swallowing it, obscuring the equipment tip - "With this, I can leave all my medicine at home."
  fixed (06_06_town_talk)
- [x] 12560:0d30 - A guard imagines having healing magic at his disposal - "There'd be no battle I'd need to fear" sounds unusually courtly for the guards' established blunt register - "If I could do that whenever I wanted, I wouldn't be afraid of any fight."
  fixed (06_06_town_talk)
- [x] 13010:04e9 - Alef reluctantly agrees - Missing final punctuation compared with the Japanese and the other choices in this set - "Yeah, I guess so."
  waived: choices carry no closing period; the others of this set are questions
- [x] 13040:072c / 13040:0765 - Velda questions Alef's dismissal of the rumor and he doubles down - "Is that how it goes?" / "That's how it goes" sounds oddly impersonal for their teasing exchange - "You really think so?" / "I do."
  waived: keeps the dry echo of the Japanese, question and answer in the same words
- [x] 13520:0cfd - Anita casually asks Leda to postpone their fight - "Make it some other time, if you can" is slightly stiff for Anita's deliberately blasé response to a death threat - "Can we do this some other time? I'm beat from work, and honestly, I don't feel like dealing with you people."
  fixed (08_08_anita_in_the_shop_the_bandits)
- [x] 13520:1095 - Anita sighs over wasting her energy fighting Leda - The comma after "Haah" rushes the exhausted beat before the hunger punchline - "Haah... What a waste of energy."
  fixed (08_08_anita_in_the_shop_the_bandits)
- [x] 13530:1699 - Anita bluntly repeats her demand for payment - "how much you'll give me as thanks" sounds unusually stiff immediately after her perfectly pitched opening demand - "I'm asking what you're gonna pay me if I save you."
  fixed (09_09_anita_the_eloping_couple_and_the_dragon)
- [x] 13530:2a98, 13550:1b7c, 13550:1b9d, 13560:0492, 13560:04b3 - Prolonged comic or apprehensive silences - Extended strings of periods depart from the single-ellipsis handling rule. The separate messages already preserve the pauses - "..." for each.
  waived: lines of dots only are filled in by the build at the length of the Japanese
- [x] 13560:0968 - Crave challenges Anita for the right to fight the dragon - "which one of us is fit to fight" sounds rather formal for his cocky, boyish delivery - "Fine by me. Let's see which of us deserves a shot at that dragon!"
  fixed (09_09_anita_the_eloping_couple_and_the_dragon)
- [x] 13570:0268 - Anita wishes another lucrative job would come her way - The meaning survives, but echoing 13530:0b07 more closely would sharpen the recurring joke about her wishes immediately coming true - "Can't some sweet job just fall into my lap for once? I figure I'm due a little luck like that."
  fixed (09_09_anita_the_eloping_couple_and_the_dragon)
- [x] 14560:0c00 - Ylis accepts the consequences for even a moment with Bezel - "I don't mind" sounds a little casual against the Tower's warning. - "It doesn't matter. If I can see him, even for just a moment..."
  fixed (10_10_ylis)
- [x] 14560:0e7c - The Tower assumes Ylis must be satisfied because it fulfilled her wish - "Are you satisfied?" leaves the question more open than the chilling presumption in 満足だろう. - "It has been possessed by an evil spirit. Wandering souls are forever seeking an empty body. But your wish has been granted. You must be satisfied."
  waived: an earlier pass found that "You must be satisfied" reads as an order
- [x] 14560:1954 - Ylis begs Bezel never to leave his sister behind again - "Your sister" weakens the final echo of Bezel's "Sis" and her plea to hear him say it again at 14560:0fd2. - "Let's stay together like this, always. Don't leave Sis behind again, all right...?"
  fixed (10_10_ylis)
- [x] 15520:0239 - The merchant bluntly answers what he's looking at - "You" weakens the punchline after his crack about Eimie's waist. - "Your middle."
  waived: "You." is the flat one-word answer the line before asks for
- [x] 15560:03bd - Eimie realizes the dragon's sacrifice was pointless - "Die for" carries the grief but loses the explicit callback to the cult's claimed need for a sacrifice at 15530:0c0c. - "Then what did they sacrifice that little guy for...?"
  fixed (11_11_eimie)
- [x] 16500:16a0 - Rigg recalls being locked in a dark place - "They locked us up" slightly anticipates the mention of everybody in the next message, weakening Crave's startled follow-up - "Ummm... They locked me up in a dark place."
  fixed (12_12_crave)
- [x] 16530:07ba - The impostor agrees that only one genuine Crave is needed - "One real one" makes the impostor's retort awkward and blunts the joke - "True. Only one of us gets to be the real Crave."
  fixed (12_12_crave)
- [x] 16550:1d8f - Crave repeats his stunned disbelief after Zelphis leaves - Adding "do that" gives his broken thought a more definite meaning and weakens the echo of 16550:19ca - "Why would Zelphis... It can't be..."
  fixed (12_12_crave)
- [x] 16560:1480 - Crave condemns Zelphis to regret his atrocities in the afterlife - The phrasing feels stiff at the climax of Crave's anger - "You can repent for all you've done in the next world."
  waived: "Go regret..." and its like were found comical by the batch review; this stays plain
- [x] 17030:0315 - Lasting clarifies his unexpected compliment - Repeating "a good trade" makes the praise sound more commercial than personal, slightly weakening his subsequent admission of envy. - "I said you do good work."
  waived: an Important of the batch review (b035): he admires the trade, not the workmanship
- [x] 17500:1623 - Lasting indignantly distinguishes himself from the guild's killers - "Murder-mad lunatics" sounds unusually theatrical for his clipped contempt. - "No. Don't lump me in with those bloodthirsty fools."
  fixed (13_13_lasting)
- [x] 17510:2306 - Lasting dismisses Jerid's eloquence - "A fine tongue" sounds anatomical and weakens the earlier smooth-tongue callback. - "A silver tongue, too. A knight has no need of one."
  fixed (13_13_lasting)
- [x] 17550:03cf - Lasting questions where he is wandering - "Where in the world" introduces a conversational exasperation into his otherwise bleak, exhausted monologue. - "Where... am I trying to go?"
  fixed (13_13_lasting)
- [x] 17570:0baf - Duran reveals the king's enduring regret - The awkward construction "it pains His Majesty how you were punished" distracts from the emotional reassurance. - "Too many misfortunes came together in that affair ten years ago. The way you were punished still weighs on His Majesty to this day."
  fixed (13_13_lasting)
- [x] 18520:119e - Ford asks Duran to ensure the talks succeed. - "Whatever it takes" introduces an uncomfortable echo of Duran's earlier willingness to sacrifice Lydia. The repeated 必ず links Ford's promise, his request and Duran's answer. - "Please see that the talks succeed, without fail. That would make my father happy too."
  fixed (14_14_ford)
- [x] 18530:115e - Ash signals the attack. - "Here I come!" sounds boyishly exuberant for Ash and weakens the impression of several men attacking one woman that prompts Ford's intervention. - "Enough idle chatter. Move in!"
  fixed (14_14_ford)
- [x] 18550:0b6a - Lasting declares that he will take Ford's life. - "Then I'll be taking your life" sounds almost conversational for Lasting's terse, grim declaration. - "Then your life is mine."
  fixed (14_14_ford)
- [x] 11300:00cd - Map names the Great Crinia Forest - "Crinia Forest" drops part of the established name used in 19990:18f0 - "Great Crinia Forest"
  waived: the map menu holds 14 letters a row; the description at 19990:18f0 has the full name
- [x] 11330:0253 / 11330:0533 / 19010:0099 - Mash and Gaia give completion estimates - Both smiths use the conspicuous phrase "day stretch," blurring their otherwise distinct voices. Keep it for Mash and simplify Gaia's estimate - "{I2}? About {D2} more days, I'd say."
  waived: Gaia's line was changed; Mash keeps "stretch" in both of his
- [x] 11340:028a / 11340:03e8 / 11340:0536 - Three crafters estimate the remaining work - Repeated "another {D}-day wait" makes their replies sound scripted alike. Give Marcus a more conversational estimate - "Still working on {I4}, pal. Give me another {D4} days, maybe?"
  waived: Althea is anxious, Marcus asks, Fia supposes: the frame around the number differs, which can't take a plural
- [x] 19990:0a38 - Soul Crush was made by someone with evil in their heart - "Made by an evil heart" obscures the connection to Dark Matter's dependence on its maker's heart at 19990:21c0 - "Forged by one with evil in their heart, this halberd is possessed by Dark Matter. Its power rends even the soul."
  waived: the description is at the length its box holds and names both the maker's heart and Dark Matter
- [x] 19990:1b38 - Java Scales come from the Jabberwock - The English names lose the Japanese's immediately recognizable connection between the material and the dragon - "Java Scales come from the shed skin of the Jabberwock, a demon dragon native to Rutania."
  waived: Java Scale is the name on the item card, the game's own English
- [x] 12010:0bc2 / 12100:09bd - Barth has heard the heir is home and wants a look at him - "I hear the heir" creates an unintended tongue twister that interrupts Barth's smooth delivery - "So the young master's come home, has he? Thought I'd just drop by and get a look at him."
  fixed (02_02_prologue_and_the_debt)
- [x] 12010:2009 / 12100:19b9 - Aroa felt sorry for Alef - "I just thought it'd be so sad" makes her concern impersonal and weakens the reversal that she's worried about him despite her own predicament - "Well, I just felt sorry for you."
  waived: an Important of the batch review: naming Alef here gives the answer away before his "Huh?"
- [x] 12020:1b8e - Velda finds Alef unreliable - "You don't sound too dependable" misses the opportunity to echo Mash's earlier assessment and contrast the confident branch at 12020:19d9 - "Doesn't sound like we can count on you... Come on, you can't be so timid!"
  fixed (02_02_prologue_and_the_debt)
- [x] 12030:07df - Anita promises to show him what the woman he's been belittling can do - The comeback loses some of its personal sting and the direct callback to 12030:026e - "I'll show you just what this woman you're looking down on can do!"
  fixed (03_03_around_town)
- [x] 12040:0b16 - Alef stares, captivated by Ylis - "In a daze" undersells his attraction and weakens the priest's subsequent teasing - "Lose myself admiring her"
  fixed (03_03_around_town)
- [x] 12060:09f3 - Alef insists he remembered Crave's name - "I got your name right" fits the guessing branch better than the branch where Crave supplies his name - "Don't sulk. I remembered your name, didn't I?"
  fixed (03_03_around_town)
- [x] 12071:0434 - A book covering weapons and armor - "Arms Book" sounds synonymous with "Weapon Book," obscuring the distinction between the three crafting books - "{#10}Weapons and Armor"
  waived: the shop's label for this book (11400, 12550), beside Weapon Book and Armor Book
- [x] 12090:09da - Big customers and adventurers receive special treatment - Repeating "customers" makes Reuter sound less polished than usual - "Our big customers and adventurers merit special attention."
  fixed (04_04_opening_day_and_new_staff)
- [x] 12340:073c - Give Velda the opportunity to try the medicine - "Let Velda have it" can suggest attacking or scolding her, obscuring Alef's mock generosity - "Let Velda do the honors"
  fixed (04_04_opening_day_and_new_staff)
- [x] 12370:065a - Velda is teasingly impressed by Alef's newfound pride in the shop - "So you can say things like that now" sounds stiff at a particularly warm moment - "Well, listen to you! Never thought I'd hear you say that."
  fixed (04_04_opening_day_and_new_staff)
- [x] 12390:207c / 12400:096d - Aroa insists she'll manage if her legs are what's keeping Alef worried - "My legs really are all right" makes a stronger claim about her physical condition and weakens the connection to his reason for leaving - "You know, Onii-chan, if it's my legs you're worried about, I'm really all right. See?" Keep the opening "U-um" in 12400.
  waived: "See?" and her steps show what she means; he left to heal them, so the plain claim lands harder
- [x] 12410:00c8 - Reuter expresses regret over their failure - "Most regrettable" sounds detached at the moment the family loses the shop - "I am sorry it came to this."
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12440:0c9d - Lasting reluctantly acknowledges that he must fend off trouble that comes his way - "Still, I must defend myself" flattens the weary resignation following his admission that he's tired of killing - "Still, if they come at me, what choice do I have?"
  fixed (05_05_the_end_of_may_and_the_tower)
- [x] 12560:0a4c - The guard wishes his armor were lighter - "Isn't there any such thing as light armor?" sounds odd when Light Armor is an established merchandise category at 12530:13ec. Keep the complaint about weight personal. - "Haah... Can't they make this armor any lighter?"
  fixed (06_06_town_talk)
- [x] 13040:072c / 13040:0765 - Velda doubts Alef's dismissal of the rumor, and Alef dryly doubles down - "Is that how it goes?" sounds detached from their conversation - "Really, you think so?" / "Yeah, I do."
  waived: question and answer in the same words keep the dry echo of the Japanese
- [x] 13500:23d7 - The village chief is relieved Anita returned safely - "You're safe, are you?" sounds more skeptical than relieved - "Ohh, you made it back safe and sound!"
  fixed (08_08_anita_in_the_shop_the_bandits)
- [x] 13510:2cdf - Leda relishes inheriting her father's position - "Thanks to you killing him" is slightly clumsy for her otherwise polished, haughty delivery - "Now that you've killed him, the title of chief falls right into my lap. Though I expect I'll have to take your head first."
  fixed (08_08_anita_in_the_shop_the_bandits)
- [x] 13540:1d26 - Leda curses as Anita defeats her - "D-Damn you..." slightly weakens the reversal of Anita's identical curse at 13530:2f93, especially with their matching "Give it up" lines. - "D-Damn it..."
  fixed (09_09_anita_the_eloping_couple_and_the_dragon)
- [x] 13550:03dc - Anita expects adventurers to be expendable in wartime - "Sacrificial pawns" sounds unusually formal for her angry, streetwise delivery. - "You've gotta be kidding. We're just cannon fodder to them, you can bet on it. And decent weapons are gonna be harder to get..."
  fixed (09_09_anita_the_eloping_couple_and_the_dragon)
- [x] 13530:2a98, 13550:1b7c, 13550:1b9d, 13560:0492, 13560:04b3 - Extended comic pauses - Multiple ellipses conflict with the punctuation ruling. Preserve the separate message beats. - "..." for each.
  waived: lines of dots only are filled in by the build at the length of the Japanese
- [x] 14060:0331 - Ylis politely promises to take care - The consecutive contractions here and at 14060:0478, 14060:054e and 14060:0841 make her departure noticeably more casual than her earlier shop visits. - "Yes, I will be careful."
  fixed (10_10_ylis)
- [x] 14500:0656 - Ylis confirms she really is alone - "Yes, quite certain" answers a question about her certainty rather than the merchant's repeated disbelief that she came alone. - "Yes, just me."
  fixed (10_10_ylis)
- [x] 14520:01d1 - The monster apparently got Edge and then Lidell - "They got Edge" suggests multiple attackers immediately before the villagers discuss a single monster. - "It got Edge the woodcutter, and then his wife Lidell, who went lookin' for him."
  fixed (10_10_ylis)
- [x] 14560:1803 - Alef cannot believe Ylis would disobey God's teachings - "Oh, come on" sounds dismissive toward the priest at a moment of genuine disbelief and unease. - "Surely not. Ylis-san would never do a thing like that."
  fixed (10_10_ylis)
- [x] 15520:0239 - The merchant answers Eimie's indignant question with a deadpan reference to her build - "You" loses the deliberately literal punchline to his remark about her middle. - "Your waist."
  waived: "You." is the flat one-word answer the line before asks for
- [x] 15570:022b - Eimie doubts the Tower exists - Calling it a fairy tale outright sits awkwardly with her confident explanation to Clay at 15510:0bed that it was built in the Old Age. Distinguishing its construction from its continued existence would reconcile the two without changing her skepticism. - "But come on, do you seriously think the Tower's still out there? The one from the fairy tale?"
  fixed (11_11_eimie)
- [x] 16000:0d71, 16000:0dd1 - Crave wishes Alef luck with the shop, and Alef casually returns the encouragement Crave had to coax out of him earlier - "Work hard" preserves the immediate echo but weakens the callback to Velda's "Good luck" and Alef's straight-answer branch - "Well, I'm off. Good luck with the shop, ya hear?" / "Yeah, good luck out there."
  fixed (12_12_crave)
- [x] 16030:0cfd - The dragon's rampage brings the fighting to a halt - "It even stopped the war" risks suggesting the war ended 15 years ago, although the armistice came five years later - "That dragon went on such a rampage, even the fighting ground to a halt."
  fixed (12_12_crave)
- [x] 16550:0747 - Zeda dismisses the young adventurer's name as beneath his notice - "I don't know his name" loses some of his contempt, particularly given Gaia's subsequent observation that he deliberately spared Crave - "I never bothered to learn his name."
  fixed (12_12_crave)
- [x] 16550:1a91 - Zeda confirms his identity and says he discarded that name ten years ago - "I am afraid I truly am Zelphis" sounds overly apologetic and cumbersome at the emotional climax - "It's true. I am Zelphis. But I cast that name aside ten years ago."
  fixed (12_12_crave)
- [x] 16540:0f2a, 16540:0f4b, 16560:1a9c, 16560:1abd - Three successive silent beats before the hydra fight and during Crave's final farewell - The nine- and six-dot strings depart from the prescribed ellipsis handling. Preserve the three separate beats and let the build handle their display - "..." for each entry.
  waived: lines of dots only are filled in by the build at the length of the Japanese
- [x] 17520:1215 - Lasting was held responsible for his men's actions and cast out - "Banished" suggests territorial exile, which sits awkwardly with his regular presence in Daland and his return there at 17530:1770. - "And so you were blamed for your men's misconduct and cast out. Even the Royal Guard itself was dissolved."
  fixed (13_13_lasting)
- [x] 17560:13fe - Lasting vows to reduce the world to dust, leaving absolutely nothing - "Leave nothing behind" reads as another command immediately after the Tower's orders, slightly blurring the moment Lasting embraces destruction himself. - "Yes. I'll turn this whole world to dust. I'll leave nothing behind. Nothing at all."
  fixed (13_13_lasting)
- [x] 18500:0db1 - Ford wishes the culprit would appear right in front of him. - "They'd" can refer back to the rival adventurers, muddying the setup for his immediate prayer of thanks. - "It would be such a help if the culprit would just pop out right in front of me..."
  fixed (14_14_ford)
- [x] 18520:0b6e - Duran hopes the talks will finally bring permanent peace. - "At long last bring lasting peace" makes his heartfelt declaration stumble over the repetition. - "Yes. If these talks succeed, we can finally bring lasting peace to the continent."
  fixed (14_14_ford)
- [x] 18560:0b64 - Ash bitterly recalls the comrades and families Daland took from him and his countrymen. - "Lost comrades and family" softens the accusation, and the passive ending distances Ash from the grief behind his refusal to accept peace. - "What you say is not wrong. But you men of Daland took our comrades from us. Our families. To those of us who suffered that loss, making peace with you is unforgivable."
  fixed (14_14_ford)
- [x] 11330:0533 - Gaia estimates the remaining work - "Another {D2}-day job" sounds like a new commission rather than progress on the existing one. - "{I2}? I'd say there's about a {D2}-day wait."
  waived: he is asked about work in progress, so "another" is the rest of it
- [x] 11340:028a, 11340:03e8, 11340:0536 - The three crafters report their remaining work - Repeating "another {D}-day wait" makes their otherwise distinct voices sound mechanical. - Althea: "I'm sorry! {I3} isn't ready yet. It'll take another {D3} days..." Marcus: "Still working on {I4}, pal. Give me another {D4} days or so." Fia: "{I5} isn't done yet. Hmm... Maybe another {D5} days." Account for singular day counts if supported.
  waived: the number can be 1, so "days" is out; the frame around it differs for each of the three
- [x] 19990:0a38 - Soul Crush was made by someone with evil in their heart - "Made by an evil heart" obscures the maker's role in the connection to Dark Matter's description at 19990:21c0. - "Forged by someone with evil in their heart, this halberd is possessed by Dark Matter. Its dark power rends even the soul."
  waived: naming "one with evil in their heart" makes the text a row too long for its window
- [x] 11310:0f31, 11310:0f59 - Save-slot monetary totals - Both omit the space before G used in Reuter's financial report and required by the glossary. - Use `{H2003} G{%00}` in both entries.
  waived: fixed columns of the save list; a space would push the G off its place
- [x] 12010:0bc2 / 12100:09bd - Barth has heard the heir is back - Calling Alef "young master" here loses Barth's pointed assumption that Alef will inherit the shop, ahead of Reuter spelling out the condition. Save "young master" for Barth's parting shot. - "So the heir's come home, has he? Thought I'd just drop by and get a look at him."
  waived: an earlier pass asked for this in place of "I hear the heir", a tongue twister
- [x] 12010:0f9d / 12100:0ce2 - Reuter says repayment arrangements have already been agreed upon - "The matter of repayment has already been settled" briefly suggests the debt itself has been paid, just before Alef learns how much is outstanding. - "I believe we have already agreed on the terms of repayment."
  waived: Reuter is cutting Barth off, and Barth takes it as meant: the terms, not the debt
- [x] 12020:1f5e - Velda encourages Alef to persevere - "Don't give up till the end" makes her reassurance sound oddly qualified and less natural than the preceding pep talk. - "As long as you keep at it and see it through, Alef, I'm sure we'll be fine."
  waived: plain encouragement in Velda's voice, and it names what the Japanese names: not giving up
- [x] 12030:07df - Anita challenges the man who belittled her - "This woman you look down on" sounds stiff amid her otherwise slangy outburst - "I'll show you what a woman can do, you bastard!"
  waived: keeps the woman he looks down on, which two earlier passes asked for
- [x] 12050:0e31 - Eimie points out Grad will triple the price - The wordy explanation blunts her deadpan finish to the bargaining routine - "Still a bargain. You'll slap triple that on the price tag anyway."
  waived: streetwise haggling; the punchline still comes last
- [x] 12050:1882 - Eimie dismisses 20,000 as pocket change - The repeated "like" makes her comeback stumble just before Alef echoes her - "Don't make me laugh. I'm not selling it for small change."
  waived: the doubled "like" is casual speech, and Alef echoes "small change"
- [x] 12080:0fc6 - Lasting reluctantly gives in after a silent pause - The added ellipsis duplicates the preceding silence and slows his clipped concession - "Very well. But make it short."
  waived: the short pause is his giving in
- [x] 12340:0e68 - Alef suddenly realizes Aroa is in danger - "Uh-oh!" is a little mild for the panic that sends him running to her room. - "Oh, hell!"
  waived: still the comic part of the scene; the fright comes in the lines after it
- [x] 12370:065a - Velda marvels at how much Alef has changed - "Never thought I'd hear you say that" leaves Alef's subsequent "I guess so" sounding disconnected. Give him something to agree with. - "Well, listen to you! You've come a long way, huh?"
  waived: "I guess so" answers her surprise well enough
- [x] 12390:1aab - Alef objects to being made to feel indebted - "Rub it in" suggests someone is reminding him of a failure, weakening his comeback to Eimie's boast. - "I'm grateful, but do you have to make it sound like I owe you everything?"
  fixed (reworded after the reviews: "rub it in" was an Important of the batch review)
- [x] 12390:31c7 / 12400:1aae - Alef fears that stopping will keep him from leaving - "Or so I was afraid" sounds awkwardly detached at a vulnerable moment in both farewell branches. - "I kept walking. I was afraid that if I stopped now, I'd never make it to Arkham."
  waived: the afterthought stands apart on purpose, as in the Japanese (an Important of the batch review)
- [x] 12450:1097 - Crave resigns himself to the disappointing reality behind the legend - "Guess that's the truth for ya" weakens the parallel with Eimie's earlier disappointment and Lasting's closing observation about reality. - "Aw, man. Guess that's reality for ya. And here I was hoping I'd get to fight a dragon or something..."
  waived: an earlier pass asked for "the truth", the word the Japanese has
- [x] 12510:1e8d - The adventurer considers getting out of the business as jobs turn bloodier. - "Might be about time I quit" loses the slightly disreputable undertone of 足を洗う. - "Might be time I got out of this racket."
  waived: a tired man's plain remark, in the voice of his line before it
- [x] 12540:1abb - The adventurer distrusts some man called Bask who governs Fin. - The straightforward introduction loses the dismissive edge of バスクとかいう男. - "Some fellow named Bask, the king's brother, runs the town of Fin. I don't trust him one bit."
  waived: the distrust is said outright in the next sentence
- [x] 12560:16ff - The guard marvels at the Music Player. - The English tag question ends with a period, weakening his wondering delivery. - "There are some strange things in this world, aren't there?"
  waived: a flat wonder suits the bored guard
- [x] 13010:028f - Anita is checking whether Radil was spotted near Fin - "See if it's true" could refer to the bounty rather than the sighting, briefly muddying her reason for going - "Yep. There's a bounty on Radil's head. Word is somebody spotted him near Fin, so I'm gonna go see if it's true."
  waived: the sighting is what was just reported, and Alef asks about Radil next
- [x] 13560:2541 - The dragon grudgingly agrees to stay just a little longer - "Very well" slightly softens his resignation at being saddled with Anita, weakening the payoff to the collar gag - "Hmm. I suppose I have little choice. I shall keep you company just a little longer."
  waived: "Very well" is his lofty way of giving in
- [x] 14010:0418 - Alef's body remembers the shop work he learned as a child - "In my bones" suggests innate talent, weakening the connection to Ylis's observation about childhood learning - "Sad to say, my hands still remember how to run a shop."
  waived: "in my bones" is what a habit learned young feels like; Ylis speaks of childhood in the same breath
- [x] 14510:021b - The woman hesitates before admitting that Ylis has arrived too late - Ending with "but..." immediately before "But it's too late now" makes the hesitation sound like an accidental repetition - "We kept asking for adventurers, but nobody would come. You're the only one who finally did..."
  waived: the repeated "but" is her stumbling over bad news
- [x] 14560:0d9b - Bezel's dying protest trails off in regret - Repeating the complete prohibition loses the unfinished, sorrowful nuance of his final words - "You mustn't... do this... You... you shouldn't... have..."
  waived: the Japanese repeats the prohibition too, broken off the same way
- [x] 15530:0887 - Eimie scolds the dragon for cheerfully answering her threat to sell him - "Don't squawk so happily about it" makes the comic retort a little stiff - "Hey, don't sound so happy about it!"
  waived: "squawk" is the dragon's own noise, and the line is a tease
- [x] 15540:0474 - Eimie wants to find somewhere suitable to say goodbye - "A good place for us to part" sounds unusually formal for her, especially beside her other farewell lines - "So I figured I'd find a good spot to say goodbye..."
  waived: she turns formal because she is putting off the goodbye
- [x] 15540:202a - The cult clearly means business, reinforcing Eimie's decision to leave the dragon - "They look serious, too" weakens the urgency after the chase - "Those guys mean business. I think you'll be safer on your own from now on."
  waived: understated on the run, as she always is
- [x] 15550:0366 - The mountains remain untouched because nobody can get at them - "Nobody could touch it if they tried" makes the merchant's response sound oddly literal - "It's untouched because nobody can get at it."
  waived: keeps the echo of "practically untouched" in the line before, as the Japanese does
- [x] 16550:1a91 - Zeda regretfully confirms he really is Zelphis - "It is true" loses the faint, cutting acknowledgment of Crave's disappointment. - "I'm afraid I really am Zelphis. But I cast that name aside ten years ago."
  waived: the last pass asked for this plain wording: "I'm afraid" sounded like an apology
- [x] 16550:1c47 - Zeda sees Crave has lost the will to fight and postpones their duel - "Your heart's gone out of it" sounds awkward, and the second sentence misses the echo of the impostor's retreat at 16530:0a3b. - "It seems your heart's no longer in it. We'll settle this another time."
  waived: short and cold as it stands; the echo is with an impostor he has nothing to do with
- [x] 16560:1480 - Crave orders Zelphis to repent in the afterlife - "You can regret every evil thing you've done" weakens the condemnation immediately before "Die!!" - "Repent in the next world for all the evil you've done."
  waived: "Go regret..." and its like were found comical by the batch review; this stays plain
- [x] 17510:2306 - Lasting repeats "fine" to turn his praise of Jerid's speech into contempt for his eloquence. - "Silver tongue" loses the pointed repetition from 17510:22cc. - "A fine tongue, too. A knight has no need of one."
  waived: an earlier pass found that "a fine tongue" sounds anatomical
- [x] 17520:0dae - Bask recalls the bloodshed at the ambassador's welcoming banquet. - The inverted phrasing sounds awkward amid Bask's otherwise controlled, cultured delivery. - "You stained the banquet held to welcome the Despinan ambassador to Daland with blood."
  waived: the formal, slow sentence suits Bask reciting a charge
- [x] 17540:14f1 - The knight incredulously demands whether Lasting understands what he has done. - "Don't give us that" sounds unusually casual for a knight and weakens the echo of the dying envoy at 17530:139a. - "Is this a joke... Do you realize what you have done!?"
  waived: the man has just seen a killing; he isn't choosing words
- [x] 17560:1267 - Lasting demands absolute destruction, leaving nothing intact. - The repeated "until" makes his climactic outburst wordier and less forceful than his surrounding commands. - "Let it all crumble. Leave nothing standing. Nothing at all."
  waived: the two "until" build up to the last word, as the Japanese does
- [x] 18520:0e89 - Rion would indignantly insist that helping a close friend goes without saying. - "A request?" sounds stiff even within Ford's imitation of his father, weakening the warmth of the exchange. - "Of course I'd help my best friend out of trouble! What do you mean, a favor? Since when do we stand on ceremony!?" That's what he would say.
  fixed (14_14_ford)
- [x] 18530:19ae - Fia playfully reappears when Ford wonders where she went. - "Would the one you're looking for happen to be me?" sounds overly formal for her languid, teasing voice. - "Looking for me, by any chance?"
  fixed (14_14_ford)
- [x] 18560:0b64 - Ash calls peace an unforgivable folly for those who lost their comrades and families. - The English preserves his grief but drops the echo of "folly" from 18560:0971, where he first condemns peace on political grounds. - "What you say is not wrong. But you men of Daland took our comrades from us. Our families. To those of us who suffered that loss, making peace with you is an unforgivable folly."
  fixed (14_14_ford)
- [x] 18520:2e97 - Ford remarks how easily he threw the rebels into confusion - "Well, that was easy" makes the success of his deception less explicit before the bluff is revealed - "It didn't take much to throw them into confusion. Just a rabble after all, I suppose..."
  fixed (14_14_ford)
- [x] 18530:100c - Fia complains that she made the mixture as a favor and is now being silenced - The generic "you" and "tying up loose ends" blur her personal involvement, weakening the clue to her identity - "Honestly... Customers these days have really gone downhill. I made that stuff for old times' sake, and look what they used it for. And now they want to shut me up..."
  waived: an Important of the review before asked for the opposite: she must not say outright that she made the poison
- [x] 18550:0168 - Ford again dismisses a heroic deed as simply doing what is right - The variation loses a small verbal callback to his refusal of thanks at 18520:1002 - "Not at all. I only did what was right."
  fixed (14_14_ford)
- [x] 18510:1435 / 18510:14ac - Ford discovers someone behind the masked man and demands surrender, only to have the demand thrown back at him. - "There was still a mastermind" sounds awkward, and the masked man's wordy retort loses some bite. - "I see. So you're the one pulling the strings. You'd best surrender as well." / "Hmph. You're the one who'd best surrender."
  waived: his polite, faintly bookish manner; the masked man throws his own words back at him, as in the Japanese
- [x] 18540:0b5d - Fia repeats her warning after Ford leaves, revealing genuine concern. - "Don't you go overdoing it" sounds slightly too casual given the danger. Repeating her earlier wording would strengthen the emotional beat. - "Don't push yourself too hard. I mean it."
  waived: blunter than her line before on purpose: 本当に is her slip into real worry, and "I mean that" carries it
- [x] 18550:0de2 - Ford hurries on in case the stranger's companions appear. - "More of them" could refer to the war party Ford has just ruled out. - "Never mind. I should hurry on. He may have allies nearby."
  waived: he has just said the man wasn't of the war party, so "more of them" is the stranger's side
- [x] 12390:18a0 - Reuter congratulates Alef on successfully clearing the debt - "How splendidly you have paid off the debt" sounds awkward even for Reuter's formal register - "To celebrate your splendid achievement in paying off the debt."
  waived: a matter of taste, kept: Reuter's ceremonious manner, and the chapter passed in this wording
- [x] 12390:219b / 12400:0a90 - Aroa struggles to demonstrate that she's fine and seeks her brother's agreement - The declarative ending loses a little of her pleading insistence - "See? I'm... perfectly... fine, aren't I?"
  waived: a matter of taste, kept: "See?" already asks for his agreement
- [x] 12390:2a21 / 12400:130a - Alef wants to finish what he started in Arkham - "See it through properly" sounds slightly stiff for Alef at this emotional turning point - "I want to finish what I started."
  waived: a matter of taste, kept: he is weighing his words with Aroa here
- [x] 12450:09b5 - Eimie keeps searching on the off chance there's something valuable left - "Find it instead" suggests a particular treasure has already been identified - "Maybe I'll look around a bit more. You never know. I'd hate for somebody else to find something I missed."
  waived: a matter of taste, kept: the sense is the same and the chapter passed in this wording
- [x] 16530:1928 - Crave identifies Zeda as the mastermind behind the previous attacks - "This whole string of incidents" sounds unusually bureaucratic for Crave confronting his enemy - "So you're the guy behind all this."
  waived: a matter of taste, kept: he is adding up everything that happened so far
- [x] 16550:1a91 - Zeda acknowledges Crave's disappointment as he confirms his identity - "It is true" loses the cold, almost sympathetic edge of 残念だが at the moment Crave's childhood ideal collapses - "I'm afraid I really am Zelphis. But I cast that name aside ten years ago."
  waived: two passes pull this line apart (an apology, or too plain); the plain wording stays
- [x] 16560:1480 - Crave condemns Zelphis to repent in the afterlife - "You can regret every evil thing you've done" sounds cumbersome and weakens the final condemnation - "You can repent for all you've done in the next world."
  waived: a matter of taste, kept: the batch review asked for "regret", without a comical ring
- [x] 11330:0253 / 19010:0099 - Mash gives the time until completion - Repeating "another {D0}-day stretch" sounds labored for his gruff, direct delivery - "Don't rush me. {I0} takes {D0} days." / "{I0}? A {D0}-day job...!"
  waived: "stretch" is Mash's own word in both of his lines; "{D0} days" breaks when one day is left, and "{I0} takes" when the item is Gauntlets
- [x] 11330:0533 - Gaia estimates the remaining production time - "Another {D2}-day job" suggests a separate commission instead of progress on the existing one - "{I2}? About {D2} days to go."
  waived: "{D2} days to go" breaks when one day is left; "another" says it goes on from the work already done
- [x] 11310:0f31 / 11310:0f59 - Save records display the shop's money - The missing space before G conflicts with Reuter's financial report and the glossary - Use `{H2003} G{%00}` in both entries.
  waived: fixed columns of the save list; a space would push the G off its place
- [x] 19990:0a38 - A wicked person made the halberd possessed by Dark Matter - "Made by an evil heart" sounds awkward and obscures the connection to the refiner's heart at 19990:21c0 - "Forged by one with evil in their heart, this halberd is possessed by Dark Matter. Its power rends even the soul."
  waived: naming "one with evil in their heart" makes the text a row too long for its window
- [x] 12060:09f3 - Alef says he remembered Crave's name - In the branch where Crave supplies his own name, Alef takes a little too much credit for remembering it. The Japanese shares this awkwardness. - "Don't sulk. At least I remember your name now."
  waived: the Japanese says the same in both branches; "remembered" was asked for by the review before
- [x] 12060:0d58 - Crave indignantly denies taking his current gear without paying - "I'd never do that!" sits oddly after the extended recollection of him doing exactly that as a child. - "I didn't swipe it! I bought it fair and square! Your dad picked it out for me, Alef..."
  waived: as in the Japanese (そんなことしねえよ): his flat denial right after the list of his pranks is the joke
- [x] 11330:0253, 19010:0099 - Mash gives the completion time - The repeated "day stretch" sounds awkward for a blunt smith, and "another" suggests work is already underway even when he has just accepted the tutorial order. - "Don't rush me. Give me another {D0} days for {I0}." / "{I0}'s a {D0}-day job...!" (Use singular agreement where supported.)
  waived: wording taste raised by a rerun over unchanged text: {D0} can be 1, so "{D0}-day" is the form that always agrees; left for a playtest to judge
- [x] 11310:0f31, 11310:0f59 - Save records show the date and money on hand - Both omit the space before G used consistently in Reuter's financial report and required by the glossary. - `{H2003} G{%00}` in both entries.
  waived: a fixed-column save-record row, figures then G as in the Japanese; the glossary's space is for prose
- [x] 11330:0533 - Gaia estimates the remaining work - "Another {D2}-day job" sounds like a fresh commission, making the progress check ambiguous. - "{I2}? Days left? About {D2}, I'd say."
  waived: fixed: the line now reads as proposed
- [x] 19010:0099 - Mash announces the completion time immediately after accepting the job - "Just another {D0}-day stretch" implies work has already been underway and weakens his confident delivery. - "{I0}? That's a {D0}-day job...!"
  waived: fixed: the line now reads as proposed
- [x] 19990:0a38 - A wicked person forged Soul Crush - "Made by an evil heart" obscures the maker's role in the connection to Dark Matter's dependence on its refiner's heart at 19990:21c0. - "Forged by one with evil in their heart, this halberd is possessed by Dark Matter. It rends even the soul."
  waived: fixed: "Forged by one with an evil heart", the miasma kept
- [x] 12090:14b2 - Alef doesn't recognize Anita - "Never seen her before" contradicts their meeting yesterday more categorically than the Japanese. The branch establishes that he's forgotten her. - "I don't remember her"
  waived: fixed: "I don't know her"
- [x] 12300:062f - Ortega's former shop is gone - "My shop went under" implies financial failure and possibly ownership, narrowing the deliberately vague account of what happened in Fin. - "One thing led to another... Well, the shop I worked at's gone, is what. Still, a man needs money to get by, so I came all the way out to Daland."
  waived: fixed: "my shop's gone, is what"
- [x] 12370:065a - Velda teases Alef about his newfound confidence - "Never thought I'd hear you say that" leaves his following "I guess so" without a natural conversational hook. - "Well, listen to you! Getting pretty confident in our weapons, aren't you?"
  waived: kept: the review before this one rejected "never thought I'd hear you say that", and "I guess so" needs the question
- [x] 12510:0fc1 - The adventurer's acquaintances could make their names hunting Radil - Switching to generic "yourself" weakens the connection to the previous line - "Manhunts aren't my line, so I sat this one out. But if they pull it off, they'll really make a name for themselves."
  waived: fixed: "they'll really make a name for themselves"
- [x] 12510:1932 - Monsters attacked a shipment as an organized group - "Attacked some goods" sounds awkward and distracts from the unsettling news that monsters are coordinating - "I hear monsters attacked a shipment recently. Apparently, several of them were working together as an organized group..."
  waived: fixed: "attacked a shipment"
- [x] 12540:06e8 - Crave was delighted to meet Alef - "That Crave sure looked happy to have met you" sounds stiff beside the speaker's casual, sympathetic follow-up - "Boy, did Crave look happy to see you."
  waived: fixed: the line now reads as proposed
- [x] 12540:0cbe - The tavern is thriving thanks to prosperous adventurers - "My place is doing quite well too" briefly softens the owner's otherwise conversational voice - "Adventurers have been flush lately. Guess that's why business is booming here too."
  waived: fixed: the line now reads as proposed
- [x] 11330:0253 - Mash brusquely tells Alef when the weapon will be ready - "Another {D0}-day stretch" sounds unusually roundabout for Mash - "Don't rush me. Days left on {I0}? {D0}."
  waived: kept: "{D0}-day" is right for one day as well, and "{D0}." alone is curt even for Mash
- [x] 11340:0536 - Fia casually estimates the remaining crafting time - "Another {D5}-day wait" repeats Ortega's, Althea's and Marcus's phrasing, making their otherwise distinctive voices sound scripted - "Still working on {I5}. How many more days? Hmm... Maybe {D5}."
  waived: kept: "{D5}-day" is right for one day as well; "Hmm... Maybe {D5}" isn't in the Japanese
- [x] 19010:01b9 - Ortega invites Alef to return when the armor is ready - "Another {D1}-day wait, I'm afraid" implies a regrettable delay during the initial tutorial order - "{I1}? Come on back for it in {D1} days."
  waived: kept: "in {D1} days" is wrong when the order takes one day
- [x] 12350:029e - Aroa insists that Fia keep looking at her - "Pay attention to Aroa" loses the direct echo of looking away that makes the enchanted plea funny - "Onee-samaaa... You mustn't look away. Please, please keep looking at Aroa."
  waived: kept: the joke reads without the echo
- [x] 12370:065a - Velda marvels at Alef's newfound confidence in the shop - "You've learned to talk big" makes her teasing sound slightly dismissive during an otherwise tender acknowledgment of how much he's changed - "Well, listen to you! I never thought I'd hear you say that."
  waived: kept: the review before this one rejected "never thought I'd hear you say that", and "I guess so" needs the question
- [x] 12540:15fa - Ford would have become a knight had his family escaped ruin - "He'd be a knight by now" could refer to his father, the preceding sentence's subject - "Seems his dad got caught up in a power struggle and the family was ruined. If not for that, Ford would be a knight by now."
  waived: kept: the sentence is about Ford, whom the two are talking about
- [x] 11310:0f31, 11310:0f59 - Save data displays the date and shop funds - Both formats omit the space before G used in Reuter's financial report and required by the glossary - `{%-2}{H2000}/{H2001}  {%-4}         {H2003} G{%00}` / `{%-2}{H2000}/{H2001}  {%-4} {H2002}{%Z4}{H2003} G{%00}`
  waived: kept: a figure in a row of the save list, written like the game's own drawn "5000G"; the space is for sentences
- [x] 11340:028a, 11340:03e8, 11340:0536 - The three crafters estimate their remaining production time - Repeating "another {D}-day wait" across all three makes their otherwise distinct voices briefly sound like the same clerk - Althea: "I'm sorry! {I3} isn't ready yet. How many more days? Um... {D3}." / Marcus: "Still working on {I4}, pal. Days to go? Maybe {D4}." / Fia: "Still working on {I5}. How many more days, I wonder... About {D5}, I suppose."
  waived: kept: ruled in two earlier rounds: the three ask in the same words in Japanese, and the lines around differ in voice
- [x] 11370:026c, 11370:02ab - God is always watching - "Watching over us" makes the priest's repeated remark purely reassuring, losing the possible teasing warning, especially alongside the Holy Water description at 19990:1d80 - "God is always watching."
  waived: kept: "always watching" stays as a hint; "over us" is what a priest says
- [x] 19010:01b9 - Ortega asks the player to return in the specified number of days - "Another" implies a previous wait, and "I'm afraid" adds an apology absent from his easygoing tutorial exchange - "{I1}? It'll be a {D1}-day wait. Come on back then."
  waived: kept: "another" counts from the day the player asks, on a visit after the order
- [x] 19995:800c4654 - No applicable product - "No sales" suggests a transaction history or sales result instead of an empty product selection - "No match"
  waived: kept: it stands on the week's sales figures when nothing was sold (menu_tour.py, week)
