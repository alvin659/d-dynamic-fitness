# Extra depth for the pages that were thin, so each service page clears the
# playbook's 1,000 word target and each area page clears 1,200.
# Same shape as content_extra.py: build.py appends these after those sections.

SERVICE_DEPTH = {
    # ------------------------------------------------------------ group fitness
    "group-fitness": {
        "sections": [
            ("Getting your group together", """
<p>Most groups start with two people and grow. A couple brings a neighbour, three colleagues become five, a family adds the teenagers. You do not need a full group to begin.</p>
<ul>
<li><strong>Pick people on a similar schedule.</strong> The hardest part of group training is not fitness, it is finding an hour everyone can protect.</li>
<li><strong>Agree the day and time first,</strong> then book. Groups that train at a fixed slot stick; groups that rearrange every week fade out.</li>
<li><strong>Split the cost evenly.</strong> One person paying and chasing the others is how groups end.</li>
<li><strong>Three to four people is the sweet spot.</strong> Big enough for energy, small enough that everyone still gets corrected.</li>
</ul>"""),
            ("One session, different fitness levels", """
<p>The question every group asks: what if one of us is much fitter than the others? It is the normal case, not the exception, and it is handled by scaling rather than splitting the group.</p>
<table>
<thead><tr><th>Exercise</th><th>Starting out</th><th>Already training</th></tr></thead>
<tbody>
<tr><td>Push-up</td><td>Hands on a bench</td><td>Feet raised, slow lowering</td></tr>
<tr><td>Squat</td><td>To a box, bodyweight</td><td>Goblet squat with a kettlebell</td></tr>
<tr><td>Row</td><td>Upright angle, light</td><td>Single arm, heavier</td></tr>
<tr><td>Conditioning</td><td>30 seconds on, 30 off</td><td>40 seconds on, 20 off</td></tr>
</tbody>
</table>
<p>Everyone does the same movement at the same time. The effort matches the person, so nobody is bored and nobody is drowning.</p>"""),
            ("What a 12 week group block looks like", """
<p>Groups progress best on a block rather than scattered sessions. A typical three month run:</p>
<ol>
<li><strong>Weeks 1 to 2:</strong> assessment and technique. Light loads, learning the movements, finding each person's starting point.</li>
<li><strong>Weeks 3 to 6:</strong> building. Loads and reps climb, the conditioning finishers get longer.</li>
<li><strong>Weeks 7 to 10:</strong> pushing. Harder variations, partner challenges, the sessions people talk about afterwards.</li>
<li><strong>Weeks 11 to 12:</strong> retest. Same tests as week one, so the group can see exactly what changed.</li>
</ol>
<p>Most groups re-sign for another block on the back of that retest, because the numbers make the progress obvious.</p>"""),
            ("Why groups stick when individuals quit", """
<p>Training alone depends entirely on your own motivation on a given morning. In a group, three other people are expecting you. That social pressure is mild, friendly and surprisingly effective.</p>
<p>It also makes hard work feel lighter. A conditioning finisher that feels brutal alone turns into a competition when someone is counting next to you. The partner challenges Coach Don films are a good example: nobody stops early when a friend is watching.</p>"""),
        ],
        "faqs": [
            ("Can we train at our own compound or estate gym?", "Often yes, if there is enough space. Send a photo of the space on WhatsApp and Coach Don will tell you what can be run there."),
            ("What if one person misses a week?", "The session runs as normal for everyone else. Groups usually agree up front how they handle absences and payment."),
            ("Can a complete beginner join a group of fitter friends?", "Yes. Every exercise has an easier and a harder version, so the whole group does the same workout at different intensities."),
        ],
    },
    # ------------------------------------------------------------ kids and teens
    "kids-teens-fitness": {
        "sections": [
            ("Why children in Nairobi need this now", """
<p>School, homework, screens and traffic add up to a lot of sitting. Children who used to spend afternoons outside now spend them indoors, and it shows in posture, coordination and confidence.</p>
<p>Structured movement is the fix, and it does not have to look like adult training. A good session for a ten year old looks like games with a purpose: running, jumping, balancing, climbing, striking a pad. The fitness is a side effect of having fun with good technique.</p>"""),
            ("A session week to week", """
<table>
<thead><tr><th>Part of the session</th><th>What it looks like</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Warm-up game</td><td>Tag, reaction drills, animal crawls</td><td>Gets them moving and switched on</td></tr>
<tr><td>Skill block</td><td>One technique, broken into small steps</td><td>Builds competence and focus</td></tr>
<tr><td>Pad work</td><td>Strikes and kicks on the coach's pads</td><td>Safe contact, real feedback</td></tr>
<tr><td>Strength and agility</td><td>Bodyweight work, ladders, jumps</td><td>Coordination and resilience</td></tr>
<tr><td>Cool-down and talk</td><td>Stretch, then one lesson to take home</td><td>Respect, effort, discipline</td></tr>
</tbody>
</table>"""),
            ("What parents can expect in the first month", """
<ol>
<li><strong>Week 1:</strong> your child learns the rules of the session, the basic stance and how to listen. Expect tiredness and enthusiasm.</li>
<li><strong>Week 2:</strong> the first proper technique. Most children can throw a clean jab by the end of it.</li>
<li><strong>Week 3:</strong> combinations and a bit of agility work. This is usually when confidence starts to show at home.</li>
<li><strong>Week 4:</strong> putting it together on the pads, and a quick chat with you about what to work on next.</li>
</ol>
<p>Progress at this age is not measured in kilos. It is measured in whether they stand straighter, listen better and want to come back.</p>"""),
            ("No belts, no pressure to compete", """
<p>There is no formal grading or belt system here. Jeet Kune Do was built around practical skill rather than ranks, and for children that removes a layer of pressure that often puts them off.</p>
<p>Competition is optional and never pushed. Most young students train for fitness, confidence and the ability to look after themselves. If a teenager later wants to test themselves properly, that conversation happens with the parents first.</p>"""),
            ("Strength training for growing bodies", """
<p>The old worry that lifting stunts growth has no evidence behind it. What does cause problems is poor technique under heavy load, so young students spend a long time on bodyweight movement before anything gets heavy.</p>
<ul>
<li>Bodyweight squats, push-ups, hangs and crawls first.</li>
<li>Light external load only once the movement is clean and consistent.</li>
<li>Jumping and landing taught properly, because that is where most youth sport injuries start.</li>
<li>No maximal lifting, no training to failure.</li>
</ul>"""),
        ],
        "faqs": [
            ("Is there a belt or grading system?", "No. Training focuses on practical skill and fitness rather than ranks, which takes the pressure off younger students."),
            ("Will my child be hit?", "No. Contact is on the coach's pads, supervised and controlled. Any partner work is introduced slowly and only with protective equipment."),
            ("How long is a session for children?", "Shorter than an adult session, because attention is the limiting factor. Ask on WhatsApp about the right format for your child's age."),
        ],
    },
    # ------------------------------------------------------------ aerobics
    "aerobics-cardio": {
        "sections": [
            ("Training cardio at Nairobi's altitude", """
<p>Nairobi sits about 1,795 metres above sea level. There is measurably less oxygen in each breath than at the coast, which is why visitors from Mombasa often feel unusually out of breath in their first week here.</p>
<p>Two practical consequences. First, if you have just arrived, expect your first fortnight of cardio to feel harder than it should, and do not read that as being unfit. Second, if you live here and train here, you are building an aerobic base that pays off the moment you race or play anywhere lower. Kenya's distance running reputation is not an accident of geography alone, but altitude is part of it.</p>"""),
            ("How much cardio you actually need", """
<p>Most people either do none or do far too much and burn out in a fortnight. The useful range sits in between.</p>
<table>
<thead><tr><th>Goal</th><th>Sessions a week</th><th>What kind</th></tr></thead>
<tbody>
<tr><td>General health</td><td>2 to 3</td><td>Moderate aerobic work, 30 to 40 minutes</td></tr>
<tr><td>Fat loss</td><td>3 to 4</td><td>A mix of moderate sessions and short intervals</td></tr>
<tr><td>Sport fitness</td><td>3 to 5</td><td>Intervals matched to the sport, plus an easy base session</td></tr>
<tr><td>Coming back from nothing</td><td>2</td><td>Low impact, build the habit before the intensity</td></tr>
</tbody>
</table>
<p>Hard intervals are the part people over-use. Two genuinely hard sessions a week is plenty for most people. The rest should be comfortable enough to hold a conversation.</p>"""),
            ("Reading your effort without a heart rate monitor", """
<p>You do not need a watch. The talk test is accurate enough for almost everyone:</p>
<ul>
<li><strong>Easy:</strong> you can hold a full conversation. This is where most of your cardio should live.</li>
<li><strong>Moderate:</strong> you can speak in short sentences. Good for steady aerobic sessions.</li>
<li><strong>Hard:</strong> a few words at a time. This is interval territory, and it should be uncomfortable.</li>
<li><strong>Maximum:</strong> you cannot speak. Short bursts only, and rarely.</li>
</ul>"""),
            ("Tracking progress when the scale will not move", """
<p>Cardio progress shows up long before body weight changes, as long as you know where to look.</p>
<ol>
<li><strong>Recovery:</strong> how quickly your breathing settles after a hard interval. This improves first, often within three weeks.</li>
<li><strong>Repeats:</strong> the same circuit at the same pace feeling easier, or getting through one more round.</li>
<li><strong>Daily life:</strong> stairs, carrying shopping, walking up a hill without stopping.</li>
<li><strong>Resting pulse:</strong> count it for a minute before getting out of bed. It usually drifts down as you get fitter.</li>
</ol>"""),
            ("Three cardio myths worth dropping", """
<p><strong>"Cardio burns muscle."</strong> Excessive cardio on very low food can, but two to four sessions a week alongside strength training and enough protein does not.</p>
<p><strong>"You have to sweat buckets for it to count."</strong> Sweat measures how hot you are, not how hard you worked. A humid room makes you drip without doing anything for your heart.</p>
<p><strong>"Fasted cardio burns more fat."</strong> It changes which fuel you use during the session, not how much fat you lose over a week. Train when it suits your day.</p>"""),
        ],
        "faqs": [
            ("Is cardio harder in Nairobi because of the altitude?", "A little, especially for your first two weeks here. It settles as you adapt, and the base you build pays off at lower altitudes."),
            ("Can I do cardio every day?", "You can move every day, but keep genuinely hard sessions to two or three a week. The rest should be easy enough to talk through."),
            ("Do I need a heart rate monitor?", "No. The talk test tells you most of what a monitor would, and your coach will set your effort level in each session."),
        ],
    },
    # ------------------------------------------------------------ fitness training
    "fitness-training": {
        "sections": [
            ("How long until you see results", """
<p>Honest timelines, assuming you train consistently and eat reasonably.</p>
<table>
<thead><tr><th>When</th><th>What changes</th></tr></thead>
<tbody>
<tr><td>Weeks 1 to 2</td><td>Technique and confidence. You stop feeling lost in the gym. Some soreness.</td></tr>
<tr><td>Weeks 3 to 6</td><td>Strength climbs fast. This is mostly your nervous system learning, not new muscle.</td></tr>
<tr><td>Weeks 6 to 12</td><td>Visible changes. Clothes fit differently, posture improves, people start commenting.</td></tr>
<tr><td>Months 3 to 6</td><td>Real muscle and a clear change in shape. Lifts are well beyond where you started.</td></tr>
<tr><td>Beyond 6 months</td><td>Slower, steadier gains. This is where the people who stayed consistent pull away.</td></tr>
</tbody>
</table>
<p>Anyone promising a transformation in 14 days is selling something. The first month is about building the habit; the results follow it.</p>"""),
            ("Free weights, machines or bodyweight", """
<p>All three work. They are good at different things, and most programmes use a mix.</p>
<table>
<thead><tr><th></th><th>Strengths</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Free weights</td><td>Build stabilising muscle, carry over to real life, cheap</td><td>Technique matters more, so get coached early</td></tr>
<tr><td>Machines</td><td>Easy to learn, safe to push close to failure</td><td>Fixed path, less transfer to everyday movement</td></tr>
<tr><td>Bodyweight</td><td>Train anywhere, excellent for relative strength</td><td>Harder to add small increments of load</td></tr>
</tbody>
</table>"""),
            ("Sets, reps and rest in plain language", """
<p>Three numbers decide most of what a session does to you.</p>
<ul>
<li><strong>Reps</strong> are how many times you repeat a movement. Low reps with heavy weight build strength. Moderate reps build muscle. High reps with light weight build endurance.</li>
<li><strong>Sets</strong> are how many rounds of those reps you do. Two to four working sets per exercise covers almost everybody.</li>
<li><strong>Rest</strong> is the part people rush. Heavy strength work needs two to three minutes between sets. Rushing it turns a strength session into a tiring one that builds less strength.</li>
</ul>
<p>A useful rule: finish most sets feeling like you had one or two more reps in you. Training to total failure every set builds fatigue faster than it builds muscle.</p>"""),
            ("Eating to support your training", """
<p>You cannot build much on too little food. The basics, without weighing anything:</p>
<ul>
<li><strong>Protein at every meal.</strong> Eggs, beans, ndengu, fish, chicken, beef, milk. A palm-sized portion each time.</li>
<li><strong>Carbohydrates around training.</strong> Ugali, rice, chapati and potatoes are fuel, not the enemy. Have them on the days you train hard.</li>
<li><strong>Vegetables at lunch and supper.</strong> Sukuma, cabbage, spinach, whatever is in season.</li>
<li><strong>Water through the day,</strong> not just during the session.</li>
</ul>
<p>If fat loss is the main goal rather than strength, the <a href="{root}services/weight-loss-training.html">weight loss programme</a> goes deeper on portions and the deficit.</p>"""),
            ("Training around a full-time job", """
<p>Most clients here work. The programme is built for the week you actually have, not an ideal one.</p>
<ol>
<li><strong>Two days a week:</strong> full body both days. This is enough to get genuinely strong.</li>
<li><strong>Three days:</strong> full body, or push, pull and legs. The most popular option.</li>
<li><strong>Four days:</strong> upper and lower split twice over. Good once you have a year or so behind you.</li>
</ol>
<p>Two well-run sessions a week beats five planned sessions you only manage twice. Be honest about your schedule at the assessment and the plan will survive contact with your diary.</p>"""),
        ],
        "faqs": [
            ("How many days a week should I train?", "Two to three full sessions a week is enough for most people to get noticeably stronger. Consistency matters more than volume."),
            ("Should I train if I am still sore?", "Mild soreness is fine and often eases once you warm up. Sharp pain, or soreness that stops you moving properly, means change the session."),
            ("Do I need supplements?", "No. Food, sleep and consistent training do nearly all of it. Protein powder is a convenience, not a requirement."),
        ],
    },
    # ------------------------------------------------------------ mma
    "mma-training": {
        "sections": [
            ("The tools, one by one", """
<table>
<thead><tr><th>Tool</th><th>What it does</th><th>When you learn it</th></tr></thead>
<tbody>
<tr><td>Jab</td><td>Measures distance, interrupts, sets everything up</td><td>Session one</td></tr>
<tr><td>Cross</td><td>Your main straight power punch, driven from the hips</td><td>Session one or two</td></tr>
<tr><td>Hooks and uppercuts</td><td>Close range power when the straight shots are covered</td><td>Weeks 2 to 4</td></tr>
<tr><td>Low kick</td><td>Attacks the legs, slows an opponent down</td><td>Weeks 2 to 4</td></tr>
<tr><td>Teep and body kick</td><td>Controls distance, punishes anyone pressing forward</td><td>Month 2</td></tr>
<tr><td>Knees and elbows</td><td>Short range tools for the clinch</td><td>Month 2 onwards</td></tr>
<tr><td>Clinch position</td><td>Head and arm control, staying upright</td><td>Month 3 onwards</td></tr>
</tbody>
</table>"""),
            ("Conditioning built for rounds", """
<p>MMA fitness is its own thing. You need to produce hard efforts, recover briefly, and do it again, while your arms are up and your brain is working. Steady jogging does not prepare you for that.</p>
<ul>
<li><strong>Round-based intervals:</strong> three minutes of work, one minute rest, repeated. The structure mirrors a fight.</li>
<li><strong>Grip and shoulder endurance:</strong> carries, hangs and pad holding, because tired arms drop first.</li>
<li><strong>Core under fatigue:</strong> the link between your legs and your hands. When it goes, your power goes.</li>
<li><strong>Explosive work:</strong> sprawls, jumps and medicine ball throws, trained fresh rather than exhausted.</li>
</ul>
<p>For the strength underneath all of it, pair MMA with <a href="{root}services/strength-conditioning.html">sport performance and strength training</a>.</p>"""),
            ("Your first month, honestly", """
<ol>
<li><strong>Week 1:</strong> you will be bad at this, and that is the point. Stance and footwork feel awkward. Everyone goes through it.</li>
<li><strong>Week 2:</strong> the jab and cross start to feel natural. Your shoulders ache in a new way.</li>
<li><strong>Week 3:</strong> first combinations. You begin to see why footwork came first.</li>
<li><strong>Week 4:</strong> pad rounds at pace. This is usually the session where people get hooked.</li>
</ol>
<p>Nobody is thrown in at the deep end. There is no sparring in your first month unless you specifically ask for it, and most people never do.</p>"""),
            ("What MMA is not", """
<p><strong>It is not street fighting.</strong> Training covers awareness and avoidance first. The best outcome of any confrontation is that it does not happen.</p>
<p><strong>It is not only for young men.</strong> Sessions are scaled by age and fitness. Plenty of people start in their thirties and forties, purely for the fitness and the skill.</p>
<p><strong>It is not about getting hurt.</strong> You train to come back next week. Controlled drilling, pads and bags do the work; nobody needs a black eye to improve.</p>"""),
            ("Gear, and when to buy it", """
<ul>
<li><strong>Week one:</strong> training clothes and water. That is all.</li>
<li><strong>Once you start pad work:</strong> hand wraps and gloves. Ask before buying so you get the right weight.</li>
<li><strong>If you progress to partner drills:</strong> a mouthguard and shin guards.</li>
<li><strong>Optional later:</strong> your own skipping rope and a bag for home work.</li>
</ul>
<p>Do not buy a full kit before your first session. Train a few weeks, then buy what you will actually use.</p>"""),
        ],
        "faqs": [
            ("Am I too old to start MMA?", "No. Sessions are scaled to your age and fitness, and most adults train for the fitness and skill rather than to compete."),
            ("How fit do I need to be before my first session?", "Not fit at all. The first sessions are technique-led and the conditioning is matched to what you can handle."),
            ("Do I need to buy gloves before I start?", "No. Come in training clothes for the first few weeks, then buy hand wraps and gloves once you know you are staying."),
        ],
    },
    # ------------------------------------------------------------ weight loss
    "weight-loss-training": {
        "sections": [
            ("Why the scale lies to you", """
<p>Body weight swings by one to two kilos in a day on water alone. Salt, carbohydrates, hormones, how much is in your gut and how well you slept all move the number without any change in body fat.</p>
<p>This is why people quit in week three. They did everything right, the scale went up, and they concluded it was not working. Better measures:</p>
<ul>
<li><strong>Waist measurement,</strong> taken at the navel, once a week, same time of day.</li>
<li><strong>Photos</strong> every two weeks, same spot, same light. You will not notice day to day changes in the mirror, but photos six weeks apart are undeniable.</li>
<li><strong>How clothes fit.</strong> The most honest measure most people have.</li>
<li><strong>A weekly average</strong> of your weight rather than any single morning.</li>
</ul>"""),
            ("A day of eating in Nairobi", """
<p>This is an example, not a prescription. Portions change with your size and goal, but the shape of the day works for most people.</p>
<table>
<thead><tr><th>Meal</th><th>Example</th></tr></thead>
<tbody>
<tr><td>Breakfast</td><td>Two or three eggs, a slice of bread or a small serving of uji, a fruit</td></tr>
<tr><td>Lunch</td><td>Beans or ndengu with a fist of rice, plenty of sukuma or cabbage</td></tr>
<tr><td>Snack</td><td>Yoghurt, a handful of groundnuts, or a fruit</td></tr>
<tr><td>Supper</td><td>Grilled chicken or fish, a fist of ugali, a big pile of vegetables and kachumbari</td></tr>
<tr><td>Drinks</td><td>Water through the day. Tea with little or no sugar.</td></tr>
</tbody>
</table>
<p>Nothing here is exotic or expensive. The common failures are sugary tea several times a day, large portions of starch at every meal, and soda.</p>"""),
            ("When progress stalls", """
<p>Every fat loss run stalls eventually. It is normal, and it is fixable. Work through this list in order before changing anything drastic:</p>
<ol>
<li><strong>Has it actually stalled?</strong> Two weeks of no movement is a stall. Five days is noise.</li>
<li><strong>Have portions crept up?</strong> They almost always do. Track honestly for three days and look.</li>
<li><strong>Have you stopped moving outside the gym?</strong> Daily steps quietly fall as people get busy.</li>
<li><strong>Are you sleeping?</strong> Short sleep raises appetite and lowers training quality.</li>
<li><strong>Only then,</strong> adjust food or add a session. Most people jump straight here and cut too hard.</li>
</ol>"""),
            ("Keeping it off", """
<p>Losing weight is the easy half. Most people who lose it put it back within two years, and the reason is usually that they did it with a method they could not continue.</p>
<p>That is the thinking behind every plan here. No foods are banned, nothing requires supplements you must keep buying, and the training is something you can still be doing in five years. When you reach your goal, the plan shifts from a small deficit to maintenance, the training carries on, and the habits stay the same.</p>
<p>If you want the strength side to carry on after the fat comes off, move into <a href="{root}services/fitness-training.html">fitness and weight training</a>.</p>"""),
            ("What a realistic 12 weeks looks like", """
<table>
<thead><tr><th>Weeks</th><th>Focus</th><th>Typical change</th></tr></thead>
<tbody>
<tr><td>1 to 2</td><td>Habits, step target, learning the lifts</td><td>A quick drop, mostly water</td></tr>
<tr><td>3 to 6</td><td>Consistent deficit, strength climbing</td><td>Steady loss, clothes loosening</td></tr>
<tr><td>7 to 9</td><td>Pushing through the first stall</td><td>Slower, visible shape change</td></tr>
<tr><td>10 to 12</td><td>Retest and plan the next block</td><td>Clear difference in photos and measurements</td></tr>
</tbody>
</table>"""),
        ],
        "faqs": [
            ("Why has my weight gone up even though I trained all week?", "Day to day weight swings on water, food volume and sleep. Judge progress on a weekly average, your waist measurement and photos instead."),
            ("Do I have to give up ugali and chapati?", "No. They are portioned rather than banned. A plan that cuts out the food you grew up on is a plan you will quit."),
            ("How much weight can I lose in a month?", "Two to four kilos is a realistic and sustainable month for most people. Faster than that is usually water and muscle."),
        ],
    },
    # ------------------------------------------------------------ boxing
    "boxing-kickboxing-fitness": {
        "sections": [
            ("Wrapping your hands properly", """
<p>Hand wraps are not decoration. The small bones in your hand and the tendons across your wrist take the shock of every punch, and wraps hold them together. Learning to wrap well is part of your first few sessions.</p>
<ol>
<li>Loop the thumb, then take the wrap around the wrist three or four times. The wrist is the priority.</li>
<li>Three turns around the knuckles, firm but not cutting off circulation.</li>
<li>Figure of eight between the fingers to spread the knuckles' load.</li>
<li>Back around the wrist and fasten. Make a fist: it should feel supported, not numb.</li>
</ol>
<p>If your fingers tingle, it is too tight. Unwrap and start again. It takes most people a fortnight to get it right without thinking.</p>"""),
            ("Defence, the half most people skip", """
<p>Everybody wants to learn to punch. The people who actually get good spend as long learning not to be hit, and defence is where the fitness hides too, because moving your whole body is harder than moving your arms.</p>
<ul>
<li><strong>Guard:</strong> hands up, elbows in. Boring, and it solves most problems.</li>
<li><strong>Slip:</strong> a small head movement off the centre line, so the punch misses by an inch rather than a foot.</li>
<li><strong>Roll:</strong> bending under a hook rather than leaning away from it.</li>
<li><strong>Parry:</strong> deflecting a straight shot with the rear hand.</li>
<li><strong>Footwork:</strong> the best defence of all. If you are not there, nothing lands.</li>
</ul>"""),
            ("Where the fitness actually comes from", """
<p>People are surprised by how tiring pad work is, because it does not look like exercise. Three things stack up:</p>
<ol>
<li><strong>Your arms are up the whole round.</strong> Holding a guard is a continuous shoulder contraction, and shoulders fatigue fast.</li>
<li><strong>Every punch is a whole body movement.</strong> Power comes from the ground through the legs and hips, so your legs work on every shot.</li>
<li><strong>The round structure is interval training.</strong> Hard work, short rest, repeated. That is the format with the best evidence behind it for conditioning.</li>
</ol>"""),
            ("Boxing for stress, not just fitness", """
<p>There is something specific about hitting pads after a bad day that running does not replicate. Part of it is simple physical output. Part of it is that you cannot think about work while someone is calling combinations at you, because getting it wrong means missing the pad.</p>
<p>That forced concentration is why clients who come in wound up leave calm. It is the most reliable stress relief on this list, and it is the reason a lot of professionals book the evening slot.</p>"""),
            ("Common beginner mistakes", """
<ul>
<li><strong>Punching with the arm only.</strong> Power comes from rotating your hips and turning your back foot.</li>
<li><strong>Dropping the hand after a punch.</strong> The hand comes straight back to the chin, every time.</li>
<li><strong>Holding your breath.</strong> Breathe out sharply on each shot. It protects your core and stops you gassing.</li>
<li><strong>Standing square.</strong> A bladed stance gives you balance and a smaller target.</li>
<li><strong>Going too hard in week one.</strong> Sore wrists and shoulders are what stop beginners, not lack of fitness.</li>
</ul>"""),
        ],
        "faqs": [
            ("Will boxing fitness hurt my hands or wrists?", "Not when your hands are wrapped properly and your technique is coached. Learning to wrap and to land the punch flat is part of the first sessions."),
            ("How many rounds will I do in my first session?", "Fewer than you expect, and that is deliberate. Round count builds over the first few weeks as your shoulders and wrists adapt."),
            ("Is kickboxing included?", "Yes. Kicks are introduced once your stance and hands are solid, usually within the first few weeks."),
        ],
    },
    # ------------------------------------------------------------ online training
    "online-training": {
        "sections": [
            ("A week of online training", """
<table>
<thead><tr><th>Day</th><th>What happens</th></tr></thead>
<tbody>
<tr><td>Monday</td><td>Your week lands on WhatsApp: sessions, loads and anything changed from last week</td></tr>
<tr><td>Training days</td><td>You follow the plan and log what you actually did</td></tr>
<tr><td>Any day</td><td>Film a set you are unsure about and send it for a form check</td></tr>
<tr><td>Sunday</td><td>Check-in: what went well, what hurt, what felt too easy or too hard</td></tr>
<tr><td>Sunday night</td><td>Don writes next week from your answers</td></tr>
</tbody>
</table>"""),
            ("Staying consistent with nobody watching", """
<p>This is the one real weakness of online training, and it is worth naming. In person, you show up because a session is booked and someone is waiting. Online, nothing stops you skipping Tuesday.</p>
<p>What works, from clients who have kept it going:</p>
<ul>
<li><strong>Fixed days, written down.</strong> Treat them like meetings rather than something you fit in.</li>
<li><strong>Train early</strong> if your evenings are unpredictable. Fewer things can move a 6am session.</li>
<li><strong>Log every session,</strong> even bad ones. A visible streak is motivating, and the log tells Don the truth.</li>
<li><strong>Answer the weekly check-in honestly.</strong> Saying a week went badly is useful information, not a confession.</li>
</ul>"""),
            ("What gets tracked", """
<p>Online coaching only works if someone can see what is happening. Four things get logged:</p>
<ol>
<li><strong>Sessions completed</strong> against sessions planned.</li>
<li><strong>Loads and reps</strong> for the main lifts, so progression is based on numbers rather than guesswork.</li>
<li><strong>How hard it felt,</strong> rated out of ten. This is the single most useful thing you can report.</li>
<li><strong>Body measurements and photos,</strong> as often as you are comfortable with.</li>
</ol>"""),
            ("Filming a useful form check", """
<ul>
<li><strong>Film from the side</strong> for squats, deadlifts and hinges. Front-on hides the things that matter.</li>
<li><strong>Get your whole body in frame,</strong> including your feet.</li>
<li><strong>Send a full working set,</strong> not one clean rep. The last two reps are where form breaks down and where the useful information is.</li>
<li><strong>Prop the phone up</strong> rather than having someone hold it. A steady angle is easier to read.</li>
</ul>"""),
            ("Time zones and getting hold of your coach", """
<p>Nairobi runs on East Africa Time, three hours ahead of UTC. That puts it two hours ahead of most of Europe in winter, and seven to ten hours ahead of North America. In practice this has never been a problem, because check-ins are written rather than live.</p>
<p>You send your week whenever suits you. Don replies during his working day. Nobody has to set an alarm for a video call, which is exactly why written coaching suits clients spread across time zones.</p>"""),
        ],
        "faqs": [
            ("What if I miss a week of online training?", "Tell your coach in the check-in. The next week is adjusted rather than simply repeated, so you pick up where your body actually is."),
            ("How do I film a form check?", "From the side, whole body in frame, a full working set rather than one rep. The last reps show the most."),
            ("Is online training cheaper than in person?", "It usually is, because it does not take up a session slot. Ask on WhatsApp for current rates."),
        ],
    },
}


AREA_DEPTH = {
    # ------------------------------------------------------------ westlands
    "westlands": {
        "sections": [
            ("Getting to a session in Westlands", """
<p>Westlands traffic is the single biggest reason people miss sessions here, so it is worth planning around rather than hoping.</p>
<ul>
<li><strong>Mornings:</strong> anything before 7am moves freely. By 7:30 the Waiyaki Way approach and the Westlands roundabout are slow in both directions.</li>
<li><strong>The Expressway</strong> has taken a lot of pressure off the Mombasa Road and Waiyaki Way run, and the Westlands terminus makes an early session realistic for clients coming from further out.</li>
<li><strong>Evenings:</strong> 5pm to 7pm is the worst window. Booking at 7:30pm often means a shorter journey than 6pm, and a calmer session.</li>
<li><strong>Walking:</strong> if you work around Woodvale Grove, Mpaka Road or Sarit, you are probably closer than you think. Several clients walk.</li>
</ul>"""),
            ("Where Westlands sessions happen", """
<table>
<thead><tr><th>Option</th><th>Works well for</th></tr></thead>
<tbody>
<tr><td>Your office building gym</td><td>Lunchtime and straight-after-work sessions</td></tr>
<tr><td>Apartment or serviced apartment gym</td><td>Early mornings with no commute at all</td></tr>
<tr><td>A commercial gym nearby</td><td>Barbell work and heavier strength training</td></tr>
<tr><td>Outdoor space or rooftop</td><td>Boxing rounds, conditioning, bodyweight circuits</td></tr>
</tbody>
</table>
<p>Send your location on WhatsApp and Coach Don will tell you which of these works for where you are.</p>"""),
            ("The 45 minute Westlands session", """
<p>Most Westlands clients have less time than they would like, so sessions are built to waste none of it. A typical 45 minutes:</p>
<ol>
<li><strong>5 minutes:</strong> warm-up, straight into it, no standing around.</li>
<li><strong>20 minutes:</strong> the strength work that actually changes your body.</li>
<li><strong>12 minutes:</strong> conditioning, usually pad rounds or a circuit.</li>
<li><strong>5 minutes:</strong> mobility for the hips and upper back, which is where desk work hits hardest.</li>
<li><strong>3 minutes:</strong> log the session and confirm the next one.</li>
</ol>
<p>Three of these a week is enough to get visibly stronger, even with a demanding job.</p>"""),
            ("When work travel gets in the way", """
<p>A lot of Westlands clients travel for work, sometimes at short notice. That used to mean losing two weeks of progress every trip.</p>
<p>Now the plan goes with you. <a href="{root}services/online-training.html">Online training</a> gives you a hotel room or hotel gym version of the same programme, with form checks over WhatsApp, and you pick the in-person sessions back up when you land. Clients who do this stop losing their base every quarter.</p>"""),
        ],
        "faqs": [
            ("What is the best time to train if I work in Westlands?", "Before 7am or after 7:30pm avoids the worst of the Waiyaki Way and roundabout traffic. Lunchtime sessions also work if your office is close."),
            ("Can I keep training when I travel for work?", "Yes. Online coaching keeps the same programme running while you are away, then you resume in person when you are back."),
        ],
    },
    # ------------------------------------------------------------ kilimani
    "kilimani": {
        "sections": [
            ("Getting to a session in Kilimani", """
<p>Kilimani is central, which cuts both ways. You are close to everything, and so is everybody else.</p>
<ul>
<li><strong>Argwings Kodhek and Lenana Road</strong> back up badly at school run times and again from 5pm. Early sessions avoid both.</li>
<li><strong>Ngong Road</strong> is the main artery and the main bottleneck. If your session is on the other side of it, add fifteen minutes.</li>
<li><strong>Walking</strong> genuinely works here. If you live between Yaya and Kirichwa Road you can probably reach your session on foot, which doubles as a warm-up.</li>
<li><strong>Parking</strong> is the usual Kilimani headache. Apartment gym sessions sidestep it completely.</li>
</ul>"""),
            ("Training in a Kilimani apartment block", """
<p>Most of our Kilimani clients train in their own building, and the gyms vary enormously. Here is what each kind supports.</p>
<table>
<thead><tr><th>Your building has</th><th>What we run there</th></tr></thead>
<tbody>
<tr><td>A treadmill and not much else</td><td>Bodyweight strength, mobility, boxing drills on pads</td></tr>
<tr><td>Dumbbells up to 20kg</td><td>A full strength programme. This is more than enough.</td></tr>
<tr><td>A cable machine and bench</td><td>Proper pushing and pulling work, plus accessories</td></tr>
<tr><td>A rooftop or podium deck</td><td>Conditioning, sprints, pad rounds and <a href="{root}services/aerobics-cardio.html">cardio sessions</a></td></tr>
</tbody>
</table>
<p>The limiting factor is almost never the equipment. It is whether anyone has written you a plan that uses what is there.</p>"""),
            ("Noise, neighbours and early sessions", """
<p>One genuinely Kilimani problem: apartment living means someone is below you. Dropping weights at 6am makes enemies.</p>
<p>Sessions in apartment gyms are planned around it. Controlled lowering instead of dropping, mats under anything that might land, jumping swapped for step-ups where the floor is thin, and the louder conditioning work saved for the rooftop or for later in the day. It is a small thing that keeps your building management on your side.</p>"""),
            ("Eating well in Kilimani", """
<p>Kilimani is full of good restaurants, which is a mixed blessing when you are trying to lose fat. A few habits that work here:</p>
<ul>
<li><strong>Order grilled rather than fried.</strong> Most Kilimani kitchens will do it without fuss.</li>
<li><strong>Ask for the starch portion to be halved</strong> and the vegetables doubled. This costs nothing and nobody minds.</li>
<li><strong>Shop at the markets</strong> rather than relying on deliveries. Fresh produce here is cheap and good.</li>
<li><strong>Plan the weekend.</strong> Five disciplined days undone by two heavy ones is the most common pattern we see.</li>
</ul>"""),
        ],
        "faqs": [
            ("My building gym is tiny. Is it enough?", "Almost certainly. A pair of dumbbells and some floor space supports a complete strength programme. Send a photo and Coach Don will confirm."),
            ("Can we train without disturbing the neighbours?", "Yes. Apartment sessions avoid dropped weights and heavy jumping, with mats used where the floor is thin."),
        ],
    },
    # ------------------------------------------------------------ kileleshwa
    "kileleshwa": {
        "sections": [
            ("Getting to a session in Kileleshwa", """
<p>Kileleshwa is one of the easier parts of Nairobi to train in, mostly because it is residential and the roads inside it stay quiet.</p>
<ul>
<li><strong>Inside the estate:</strong> Othaya Road, Gatundu Road and the smaller roads off them are calm almost all day.</li>
<li><strong>Getting in and out:</strong> the Ring Road junctions towards Kilimani and Westlands are where you will lose time at peak hours.</li>
<li><strong>Parking</strong> is rarely a problem, which is a real advantage over Kilimani and Westlands.</li>
<li><strong>Walking to a session</strong> is practical here in a way it is not in most of Nairobi.</li>
</ul>"""),
            ("Training as a family", """
<p>Kileleshwa has more family clients than anywhere else we work, and families train differently from individuals. What tends to work:</p>
<ol>
<li><strong>A shared slot.</strong> One booking, parents and teenagers in the same hour, scaled individually.</li>
<li><strong>Martial arts as the hook.</strong> Children who resist exercise rarely resist pad work. See <a href="{root}services/kids-teens-fitness.html">kids and teens training</a>.</li>
<li><strong>Weekend sessions.</strong> Saturday mornings are the easiest slot to protect once school is in the picture.</li>
<li><strong>Parents training too.</strong> Children copy what they see. A parent who trains has a much easier time getting a teenager to.</li>
</ol>"""),
            ("Running and walking the Kileleshwa roads", """
<p>The quiet streets here are genuinely good for easy aerobic work, which is the part of fitness most people skip. On non-training days, 30 to 40 minutes at a conversational pace does more for your health than another hard gym session.</p>
<p>Practical notes: go in daylight, run facing oncoming traffic, leave your phone and watch at home if you are out early, and remember that Nairobi's pavements are inconsistent. Watch your footing rather than your pace.</p>"""),
            ("Training through the rainy seasons", """
<p>Nairobi gets long rains around March to May and short rains around October to December. Outdoor plans fall apart in both, and that is when people lose momentum.</p>
<p>Every Kileleshwa programme has an indoor version of each session. If the rain comes, the session does not move, it just changes shape: the run becomes intervals indoors, the outdoor circuit becomes a bodyweight circuit under cover. The habit survives the weather, which is the whole point.</p>"""),
        ],
        "faqs": [
            ("Can parents and children train in the same session?", "Yes. Family sessions are popular in Kileleshwa, with each person working at their own level during the same hour."),
            ("What happens to outdoor sessions when it rains?", "They move indoors with an equivalent session. The booking does not change, so your routine survives the rainy season."),
        ],
    },
    # ------------------------------------------------------------ lavington
    "lavington": {
        "sections": [
            ("Getting to a session in Lavington", """
<p>Lavington's roads are calmer than the areas around it, but the edges get busy.</p>
<ul>
<li><strong>James Gichuru Road</strong> is the main route and slows significantly at peak hours, particularly towards Waiyaki Way.</li>
<li><strong>Gitanga Road</strong> carries a lot of traffic towards Kawangware and Dagoretti.</li>
<li><strong>Inside the estate,</strong> Muthangari Drive and the smaller roads stay quiet, which makes mid-morning sessions genuinely easy here.</li>
<li><strong>Home sessions</strong> remove the journey entirely, and most Lavington compounds have the space for one.</li>
</ul>"""),
            ("Training after 40, and after 50", """
<p>Lavington has our oldest client group, and the training looks different from a twenty year old's programme. Not easier, just better targeted.</p>
<table>
<thead><tr><th>What changes with age</th><th>What the programme does about it</th></tr></thead>
<tbody>
<tr><td>Muscle is lost gradually from your thirties</td><td>Strength training two or three times a week, progressively loaded</td></tr>
<tr><td>Bone density falls, especially after menopause</td><td>Weight-bearing work and controlled loading</td></tr>
<tr><td>Balance declines quietly</td><td>Single leg work in every session</td></tr>
<tr><td>Recovery takes longer</td><td>Fewer hard sessions, more attention to sleep and spacing</td></tr>
<tr><td>Old injuries accumulate</td><td><a href="{root}services/injury-prevention-rehab.html">Rehabilitation work</a> built into the warm-up</td></tr>
</tbody>
</table>
<p>The goal shifts too. It stops being about how you look in a photo and becomes about carrying your own shopping at 75, getting off the floor unaided, and not falling.</p>"""),
            ("Why privacy matters to some clients", """
<p>A fair number of Lavington clients do not want to train in a public gym. Sometimes that is about being recognised, sometimes about being the least fit person in the room, and sometimes about discussing a health condition without an audience.</p>
<p>One-on-one sessions solve all three. You can say that your knee hurts, that you have not exercised in fifteen years, or that your doctor has told you to lose weight, without anybody else hearing it. That honesty is what makes the programme accurate.</p>"""),
            ("Working alongside your doctor", """
<p>Several clients here train with a medical condition in the background: high blood pressure, type 2 diabetes, a cardiac history, a joint replacement. None of those rule out training, and most improve with it.</p>
<p>What they do require is clearance first. Bring whatever your doctor or physiotherapist has said, including any restrictions, and the programme is built inside those limits. Coach Don is a fitness coach, not a clinician, and he will tell you plainly when something belongs with your doctor instead.</p>"""),
        ],
        "faqs": [
            ("I am in my sixties and have not trained in years. Is it too late?", "No. Strength and balance improve at every age, and older beginners often see the fastest gains in day to day function."),
            ("Can you train me at home in Lavington?", "Often yes, if there is space. Send your location and what equipment you have on WhatsApp."),
        ],
    },
    # ------------------------------------------------------------ karen
    "karen": {
        "sections": [
            ("Getting to a session in Karen", """
<p>Karen is spread out, so journeys inside it are longer than people expect, but the roads move.</p>
<ul>
<li><strong>Langata Road</strong> is the pinch point, especially the stretch towards town in the morning and back out in the evening.</li>
<li><strong>Karen Road and Ngong Road</strong> stay reasonable outside peak hours.</li>
<li><strong>Parking is easy,</strong> which it is not anywhere else on this list.</li>
<li><strong>Distances within Karen</strong> mean a session near the Hub and one off Ngong Road are not interchangeable. Confirm the location when you book.</li>
</ul>"""),
            ("Making use of the space", """
<p>Karen has something no other Nairobi suburb offers in the same way: room. Grass, trails, quiet roads and proper distances. Training here can use that instead of fighting it.</p>
<ul>
<li><strong>Hill work</strong> on the inclines towards Ngong, which builds leg strength and aerobic fitness at once.</li>
<li><strong>Trail running</strong> near Ngong Road Forest, which is easier on the joints than tarmac and better for ankle strength.</li>
<li><strong>Sled and carry work</strong> on grass, where there is space to actually move.</li>
<li><strong>Sprint work</strong> on a flat stretch, which almost nobody in Nairobi has access to.</li>
</ul>"""),
            ("Strength work for weekend athletes", """
<p>Karen has a high concentration of runners, cyclists, golfers and riders. Most of them do their sport and nothing else, and that is where the injuries come from.</p>
<table>
<thead><tr><th>Your sport</th><th>What usually breaks</th><th>What to train</th></tr></thead>
<tbody>
<tr><td>Running</td><td>Knees, Achilles, hamstrings</td><td>Single leg strength, calf work, hip stability</td></tr>
<tr><td>Cycling</td><td>Lower back, tight hips, weak glutes</td><td>Hinge patterns, glute work, thoracic mobility</td></tr>
<tr><td>Golf</td><td>Lower back, loss of rotation</td><td>Rotational strength, hip mobility, core control</td></tr>
<tr><td>Riding</td><td>Core endurance, adductors, posture</td><td>Trunk control, inner thigh strength, upper back</td></tr>
</tbody>
</table>
<p>Two short strength sessions a week is usually all it takes to stop the recurring problem.</p>"""),
            ("Training through the Nairobi seasons", """
<p>Outdoor training in Karen is excellent for most of the year and difficult during the long rains in March to May. The ground near the forest turns heavy and the light goes early.</p>
<p>Plans account for it. Through the dry months the emphasis moves outdoors, with running, sprints and conditioning on grass. Through the rains it moves under cover and the focus shifts to strength, which is the right time to build it anyway. The year ends up better balanced than if you trained the same way throughout.</p>"""),
        ],
        "faqs": [
            ("Do you run outdoor sessions in Karen?", "Yes, and the space here suits them. During the long rains sessions move under cover with an equivalent plan."),
            ("I only run. Do I really need strength training?", "If you want to keep running, yes. Two short sessions a week is the most reliable way to stop recurring knee and Achilles problems."),
        ],
    },
    # ------------------------------------------------------------ parklands
    "parklands": {
        "sections": [
            ("Getting to a session in Parklands", """
<p>Parklands is compact and well connected, which makes it one of the easier areas to train in consistently.</p>
<ul>
<li><strong>Limuru Road</strong> is busy through the day and slow at peak, particularly near the Aga Khan hospital.</li>
<li><strong>The numbered avenues</strong> off Parklands Road are quiet and easy to move around on foot.</li>
<li><strong>Matatus</strong> run frequently along the main routes, so getting here without a car is straightforward.</li>
<li><strong>City Park</strong> gives you green space most central areas do not have.</li>
</ul>"""),
            ("Training on a student budget", """
<p>Parklands has a lot of students, and cost is the main reason young people stop training. Ways around it:</p>
<ol>
<li><strong>Train in a group of three or four.</strong> The per person cost drops sharply and the sessions are more fun.</li>
<li><strong>Book one coached session a week</strong> and follow a written plan for the other two days.</li>
<li><strong>Go bodyweight.</strong> <a href="{root}services/calisthenics-training.html">Calisthenics</a> needs no gym membership and builds genuinely impressive strength.</li>
<li><strong>Eat cheaply and well.</strong> Beans, ndengu, eggs, sukuma and bananas cover almost everything you need and cost very little.</li>
</ol>"""),
            ("Shift work and broken sleep", """
<p>Parklands has a large healthcare community around the hospitals, and shift work makes training genuinely hard. Night shifts, rotating rosters and broken sleep all work against you.</p>
<ul>
<li><strong>Train at the same point in your shift cycle</strong> rather than the same time of day. Consistency relative to your body matters more than the clock.</li>
<li><strong>Two sessions a week is a win</strong> on a rotating roster. Plan for two and treat a third as a bonus.</li>
<li><strong>Keep hard sessions away from the end of a night run,</strong> when you are already depleted.</li>
<li><strong>Protect sleep first.</strong> On a bad sleep week, a walk beats a heavy session.</li>
</ul>
<p>If a fixed weekly slot is impossible, <a href="{root}services/online-training.html">online coaching</a> lets you train whenever your roster allows and still be coached.</p>"""),
            ("Using City Park", """
<p>City Park is one of the better pieces of green space in this part of Nairobi, and it is underused for training. Walking and easy running there on non-gym days adds up quickly, and the hills inside it are useful for conditioning.</p>
<p>Standard sense applies: go in daylight, preferably with someone, and leave valuables at home. Used sensibly, it is a free addition to whatever you are doing in the gym.</p>"""),
        ],
        "faqs": [
            ("Do you offer student rates in Parklands?", "Ask on WhatsApp. Training in a small group is usually the most affordable option, and it works well for students."),
            ("I work rotating shifts. Can you still coach me?", "Yes. Sessions are booked around your roster, and online coaching covers the weeks when a fixed slot is impossible."),
        ],
    },
}


# Second pass, for the pages still short of the playbook target.
SERVICE_DEPTH2 = {
    "calisthenics-training": {"sections": [
        ("Knowing you are progressing", """
<p>Calisthenics has no weight on a bar to tell you how you are doing, so progress is tracked differently. Four markers, in the order they usually improve:</p>
<ol>
<li><strong>Range.</strong> Your push-up gets deeper, your squat gets lower. This moves first, often within two weeks.</li>
<li><strong>Control.</strong> You can lower slowly instead of dropping, and pause at the bottom without collapsing.</li>
<li><strong>Reps.</strong> The obvious one, and the slowest to shift once you are past the beginner stage.</li>
<li><strong>Harder variations.</strong> Incline to flat, flat to feet raised, two arms to archer. This is the real measure.</li>
</ol>
<p>A client who has gone from 15 sloppy push-ups to 10 slow, full range ones has improved, even though the number went down.</p>"""),
        ("Where to train calisthenics in Nairobi", """
<p>The whole point of bodyweight training is that it travels. Clients here train in all of these:</p>
<ul>
<li><strong>Apartment floors and balconies,</strong> which covers every push, core and leg movement.</li>
<li><strong>Building gyms,</strong> usually for the pull-up bar more than anything else.</li>
<li><strong>Public parks,</strong> where a bench covers dips, step-ups and incline work.</li>
<li><strong>Rooftops and compound yards,</strong> good for anything that needs a bit of space.</li>
<li><strong>Hotel rooms,</strong> which is where the travelling clients get their sessions in.</li>
</ul>
<p>The only equipment genuinely worth buying is a pull-up bar. Everything else can wait.</p>"""),
    ], "faqs": [
        ("How do I know I am getting stronger without weights?", "Range, control, reps and harder variations, in that order. Ten slow full range push-ups beats fifteen rushed ones."),
    ]},
    "group-fitness": {"sections": [
        ("Group or one to one", """
<table>
<thead><tr><th></th><th>Small group</th><th>One to one</th></tr></thead>
<tbody>
<tr><td>Cost per person</td><td>Lower, shared</td><td>Higher</td></tr>
<tr><td>Coaching attention</td><td>Shared across the group</td><td>Every rep</td></tr>
<tr><td>Motivation</td><td>Comes from the group</td><td>Comes from the coach</td></tr>
<tr><td>Best for</td><td>General fitness, fat loss, enjoying it</td><td>Technique, injuries, specific goals</td></tr>
<tr><td>Flexibility</td><td>Fixed slot the group agrees</td><td>Rearranged around you</td></tr>
</tbody>
</table>
<p>A common compromise: one private session a month to fix technique, group sessions for the rest.</p>"""),
        ("Partner drills that actually do something", """
<p>Partner work is not just for fun. Done properly it lets you train things you cannot do alone.</p>
<ul>
<li><strong>Partner-held pad rounds,</strong> which teach timing a bag never will.</li>
<li><strong>Resisted walks,</strong> where one person provides the load with a band.</li>
<li><strong>Wheelbarrow and carry drills,</strong> brutal for the core and shoulders.</li>
<li><strong>Count-down challenges,</strong> alternating reps until the set is finished between you.</li>
<li><strong>Spotting,</strong> which lets each person push a set further than they would alone.</li>
</ul>"""),
    ], "faqs": [
        ("Is a group session as effective as one to one?", "For general fitness and fat loss, close to it. For technique work, an injury or a specific goal, one to one is better.")
    ]},
    "injury-prevention-rehab": {"sections": [
        ("The warm-up is the prevention", """
<p>Most people either skip the warm-up or spend five minutes on a treadmill. Neither prepares the joint you are about to load. A warm-up that actually prevents injury has three parts and takes eight minutes.</p>
<ol>
<li><strong>Raise:</strong> two or three minutes of easy movement to get warm. Anything works.</li>
<li><strong>Mobilise:</strong> take the joints you are about to use through their full range. Hips and upper back for most sessions.</li>
<li><strong>Activate:</strong> wake up the muscles that switch off from sitting. Glutes and upper back, mainly.</li>
</ol>
<p>Then your first working set is a ramp, not a shock. This single change prevents more problems than any piece of equipment.</p>"""),
        ("The three complaints desk workers bring", """
<table>
<thead><tr><th>Complaint</th><th>What is usually going on</th><th>First thing we do</th></tr></thead>
<tbody>
<tr><td>Stiff, aching lower back</td><td>Hips that do not extend, a trunk that does not brace</td><td>Hip flexor mobility, glute strength, carries</td></tr>
<tr><td>Neck and shoulder tension</td><td>Rounded upper back, head forward, weak mid-back</td><td>Thoracic mobility and rowing</td></tr>
<tr><td>Knees that complain on stairs</td><td>Weak quads and glutes, poor single leg control</td><td>Split squats and step-ups, loaded slowly</td></tr>
</tbody>
</table>
<p>None of these need a clever exercise. They need the right ordinary exercise, done consistently for a couple of months.</p>"""),
    ], "faqs": [
        ("How long should I warm up for?", "About eight minutes, structured as raise, mobilise and activate. It does more to prevent injury than anything else in the session."),
    ]},
    "jeet-kune-do-martial-arts": {"sections": [
        ("The idea behind Jeet Kune Do", """
<p>Bruce Lee built Jeet Kune Do after concluding that fixed styles made fighters predictable. His argument was that a pre-set sequence of moves assumes an opponent who cooperates, and real opponents do not.</p>
<p>What replaced it was a short set of principles: be direct, waste no motion, intercept rather than wait, and keep only what works for your body. A tall student and a short one should not fight identically, and under this approach they do not have to.</p>
<p>In practice this means sessions look less like rehearsing forms and more like problem solving. You learn a tool, then drill it against someone who moves.</p>"""),
        ("How students usually progress", """
<table>
<thead><tr><th>Stage</th><th>What it feels like</th><th>What you can do</th></tr></thead>
<tbody>
<tr><td>Months 1 to 2</td><td>Awkward, lots to remember</td><td>Stance, footwork, straight punches, basic kicks</td></tr>
<tr><td>Months 3 to 5</td><td>Things start linking up</td><td>Combinations, defence, pad rounds at pace</td></tr>
<tr><td>Months 6 to 11</td><td>You stop thinking about each move</td><td>Timing, countering, controlled partner drills</td></tr>
<tr><td>Year 1 and beyond</td><td>It becomes yours</td><td>Adapting the tools to how you are built</td></tr>
</tbody>
</table>
<p>There are no belts to collect. Progress is measured by what you can actually do under pressure.</p>"""),
    ], "faqs": [
        ("Is Jeet Kune Do a traditional martial art?", "Not in the usual sense. It has no fixed forms or belt grading. It is a set of principles about being direct and efficient, adapted to each student."),
    ]},
    "kids-teens-fitness": {"sections": [
        ("Feeding an active child", """
<p>Children who start training get hungry, and parents often ask what to change. Usually very little.</p>
<ul>
<li><strong>Breakfast matters most.</strong> A child who trains after school on an empty stomach will fade halfway through.</li>
<li><strong>Protein at each meal</strong> supports growth and recovery. Eggs, milk, beans, meat and fish all count.</li>
<li><strong>Water, not soda.</strong> This is the single biggest easy win for most families.</li>
<li><strong>No supplements.</strong> Children do not need protein powder or anything marketed at young athletes.</li>
<li><strong>Do not put a child on a diet</strong> without medical advice. Add activity and improve the food rather than restricting it.</li>
</ul>"""),
    ], "faqs": [
        ("Should my child take protein supplements?", "No. Growing children get everything they need from ordinary food. Supplements are unnecessary and sometimes unhelpful."),
    ]},
    "mobility-flexibility": {"sections": [
        ("How long before stiffness changes", """
<p>Mobility improves faster than most people expect, then slows. A realistic picture:</p>
<table>
<thead><tr><th>Timeframe</th><th>What changes</th></tr></thead>
<tbody>
<tr><td>First session</td><td>A temporary increase in range. It will be gone tomorrow, and that is normal.</td></tr>
<tr><td>2 to 3 weeks</td><td>The morning stiffness eases. Daily movements feel less restricted.</td></tr>
<tr><td>6 to 8 weeks</td><td>Real, lasting change in range. Squat depth and overhead position improve.</td></tr>
<tr><td>3 months plus</td><td>The new range becomes your default, because you have built strength in it.</td></tr>
</tbody>
</table>
<p>The people who plateau are almost always stretching without strengthening. Range you cannot control is range your body will take back.</p>"""),
        ("Stretch before or after training", """
<p>A common question with a simple answer. Long static stretches before lifting temporarily reduce strength and are the wrong tool. Save them for afterwards or for their own session.</p>
<ul>
<li><strong>Before training:</strong> dynamic movement. Controlled swings, rotations and joint circles through the range you are about to use.</li>
<li><strong>After training:</strong> static stretching, when you are warm and nothing heavy is coming.</li>
<li><strong>Standalone sessions:</strong> the best time for serious flexibility work, because you are not tired from something else.</li>
</ul>"""),
        ("Mobility for what you actually do", """
<table>
<thead><tr><th>Your goal</th><th>Where to focus</th></tr></thead>
<tbody>
<tr><td>Deeper squat</td><td>Ankles, hips, thoracic spine</td></tr>
<tr><td>Pressing overhead without back arch</td><td>Thoracic spine, shoulders, lats</td></tr>
<tr><td>Higher kicks</td><td>Hip flexors, adductors, hamstrings, with active control</td></tr>
<tr><td>Sitting without aching</td><td>Hip flexors, glutes, upper back strength</td></tr>
<tr><td>Running comfortably</td><td>Ankles, hip extension, calves</td></tr>
</tbody>
</table>"""),
    ], "faqs": [
        ("Should I stretch before lifting?", "Do dynamic movement before, and save long static stretches for after your session or a separate slot."),
        ("How long before my flexibility actually improves?", "Expect easier movement within two to three weeks and lasting range change around six to eight weeks."),
    ]},
    "personal-training": {"sections": [
        ("What your coach needs to know", """
<p>The assessment is only as good as what you tell him. Things worth mentioning, even if they feel irrelevant:</p>
<ul>
<li>Every injury and operation, however old.</li>
<li>Any medical condition or medication, and anything a doctor has told you to avoid.</li>
<li>How you actually sleep, not how much you intend to.</li>
<li>What you have tried before and why it stopped.</li>
<li>What you genuinely enjoy. A programme you like is one you keep.</li>
</ul>"""),
    ], "faqs": []},
    "strength-conditioning": {"sections": [
        ("Periodisation without the jargon", """
<p>Periodisation just means not training the same way all year. Trying to be at your strongest and fittest every single week is how athletes stall and get injured.</p>
<ol>
<li><strong>Base:</strong> build work capacity and fix technique. Higher reps, moderate loads, nothing maximal.</li>
<li><strong>Build:</strong> heavier strength work as the main focus, with conditioning kept ticking over.</li>
<li><strong>Peak:</strong> less volume, more speed and power, so you arrive at your season fresh rather than fried.</li>
<li><strong>Recover:</strong> a lighter week or two. This is training, not a break from it.</li>
</ol>
<p>Each block is four to six weeks. The retest at the end tells you whether it worked before you commit to the next one.</p>"""),
        ("Strength numbers worth aiming for", """
<p>Rough targets for a healthy adult who has trained for a year or so. They are a guide, not a judgement.</p>
<table>
<thead><tr><th>Movement</th><th>A solid standard</th></tr></thead>
<tbody>
<tr><td>Goblet or back squat</td><td>Bodyweight on the bar for several clean reps</td></tr>
<tr><td>Deadlift</td><td>1.5 times bodyweight with a flat back</td></tr>
<tr><td>Push-up</td><td>20 strict reps, full range</td></tr>
<tr><td>Pull-up</td><td>5 strict reps from a dead hang</td></tr>
<tr><td>Farmer's carry</td><td>Half bodyweight per hand for 40 metres</td></tr>
</tbody>
</table>
<p>Hitting most of these puts you ahead of the majority of people in any gym, and well clear of the injury risk that comes with being weak.</p>"""),
    ], "faqs": [
        ("Why should my training change through the year?", "Trying to peak every week leads to stalling and injury. Blocks of four to six weeks let you build, then sharpen, then recover."),
    ]},
}

AREA_DEPTH2 = {
    "westlands": {"sections": [("A Westlands client's first 90 days", """
<p>What the first three months usually look like for someone working here.</p>
<table>
<thead><tr><th>Month</th><th>What happens</th></tr></thead>
<tbody>
<tr><td>One</td><td>Two sessions a week, learning the lifts. The main win is simply showing up twice every week.</td></tr>
<tr><td>Two</td><td>A third session added, or a short solo plan for a day between. Strength climbing noticeably.</td></tr>
<tr><td>Three</td><td>Retest. Clothes fit differently, energy through the working day is better, numbers are well up.</td></tr>
</tbody>
</table>
<p>The clients who stick are the ones who book the same slots every week and defend them like meetings. The ones who fit training around their diary train about half as often as they planned.</p>""")], "faqs": []},
    "kilimani": {"sections": [("Fitting training into a Kilimani week", """
<p>Kilimani clients tend to have flexible but fragmented days, particularly those working from home. That flexibility is a trap: without a fixed slot, training quietly moves to tomorrow.</p>
<ul>
<li><strong>Anchor sessions to something already fixed,</strong> like the start of your working day, rather than a free hour.</li>
<li><strong>Morning beats evening</strong> for anyone whose evenings involve Kilimani's social life.</li>
<li><strong>Use the short sessions.</strong> Thirty focused minutes on a busy day keeps the habit alive.</li>
<li><strong>Walk your errands.</strong> Yaya, Prestige and the local shops are close enough, and daily steps matter more than most people think.</li>
</ul>
<p>Clients who train in their own building average more sessions per month than those who drive anywhere, simply because nothing can get in the way.</p>""")], "faqs": []},
    "kileleshwa": {"sections": [("Making a family routine that survives term time", """
<p>Family training is easy to start in the holidays and hard to keep going once school, homework and weekend commitments return. What works for Kileleshwa families:</p>
<ol>
<li><strong>Pick one anchor session a week</strong> that everybody attends, usually Saturday morning, and treat it as fixed.</li>
<li><strong>Let the adults train separately midweek.</strong> Trying to keep everyone on the same schedule is what breaks these arrangements.</li>
<li><strong>Keep children's sessions short.</strong> Attention runs out before their energy does.</li>
<li><strong>Do not make it a chore.</strong> The moment training becomes a punishment or a condition, a child's interest is gone.</li>
<li><strong>Plan for exam terms.</strong> Drop to one session rather than stopping completely, then build back.</li>
</ol>""")], "faqs": []},
    "lavington": {"sections": [("Measuring progress when weight is not the goal", """
<p>Many Lavington clients are not training to lose weight. They want to stay capable, and that needs different measures.</p>
<table>
<thead><tr><th>What we test</th><th>Why it matters</th></tr></thead>
<tbody>
<tr><td>Sit to stand from a chair, no hands</td><td>Leg strength and independence as you age</td></tr>
<tr><td>Getting up off the floor</td><td>Strongly linked to staying mobile later in life</td></tr>
<tr><td>Single leg balance, eyes open</td><td>Predicts fall risk better than almost anything else</td></tr>
<tr><td>Grip strength</td><td>A reliable marker of general strength and health</td></tr>
<tr><td>Carrying shopping up stairs</td><td>The test that actually matters day to day</td></tr>
</tbody>
</table>
<p>These are retested every few months. Watching them improve is considerably more motivating than a number on a scale that was never the point.</p>""")], "faqs": []},
    "karen": {"sections": [("Training for an event", """
<p>Plenty of Karen clients have something in the diary: a half marathon, a charity ride, a golf tournament, a climb. Training backwards from a date works better than training in general and hoping.</p>
<ol>
<li><strong>12 weeks out:</strong> build the base. Strength twice a week, steady aerobic work, fix any niggles now rather than later.</li>
<li><strong>8 weeks out:</strong> make the training specific. More of whatever the event demands, strength maintained rather than pushed.</li>
<li><strong>4 weeks out:</strong> peak volume, then start easing. Nothing new is introduced from here.</li>
<li><strong>Final week:</strong> rest more than feels comfortable. Fitness is already banked; all you can do now is arrive tired or fresh.</li>
</ol>
<p>The most common mistake is training hardest in the last fortnight. It feels productive and it costs you on the day.</p>""")], "faqs": []},
    "parklands": {"sections": [("Finding people to train with in Parklands", """
<p>Parklands is dense and sociable, which makes it one of the easier places in Nairobi to find a training partner. That matters more than most people realise: clients who train with someone else stay consistent roughly twice as long as those training alone.</p>
<ul>
<li><strong>Ask a neighbour.</strong> In a block of flats there is almost always somebody who has been meaning to start.</li>
<li><strong>Ask at work.</strong> Healthcare teams around the hospitals often train together around shared shift patterns.</li>
<li><strong>Ask a sibling or cousin.</strong> Family partners cancel less than friends do.</li>
<li><strong>Start with two.</strong> You do not need a full group, and two people is the easiest schedule to agree.</li>
</ul>
<p>Once you have one other person, the cost per session drops and the hardest part of training, which is turning up, mostly takes care of itself.</p>""")], "faqs": []},
}
